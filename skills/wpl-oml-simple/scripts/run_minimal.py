#!/usr/bin/env python3
"""Validate one raw sample and one WPL/OML pair in a copied local WarpParse project."""
from __future__ import annotations
import argparse
from datetime import datetime, timedelta, timezone
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
ASSET = SKILL / 'assets/minimal-wparse'
SCHEMA = SKILL / 'references/schemas/sdm-event-behavior-kafka.schema.json'
COMPAT = {'attacker_entity', 'victim_entity', 'attacker_ip', 'victim_ip', 'occur_time'}
SYSTEM = {'wp_event_id', 'wp_event_md5', 'wp_src_ip', 'tenant_id', 'raw', 'log_type', 'log_desc'}
ENDPOINT_ROLES = {
    'subject': {
        'ip': {'sip', 'src_ip', 'srcip', 'source_ip', 'srcaddr', 'i_srcip', 'client_ip', 'remote_addr'},
        'port': {'sport', 'src_port', 'srcport', 'source_port', 'i_srcport'},
        'mac': {'smac', 'src_mac', 'srcmac', 's_srcmac'},
    },
    'object': {
        'ip': {'dip', 'dst_ip', 'dstip', 'dest_ip', 'destination_ip', 'dstaddr', 'i_dstip', 'server_ip'},
        'port': {'dport', 'dst_port', 'dstport', 'dest_port', 'destination_port', 'i_dstport'},
        'mac': {'dmac', 'dst_mac', 'dstmac', 's_dstmac'},
    },
}


def records(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def object_block(text: str, name: str) -> str:
    match = re.search(rf'\b{name}\s*=\s*object\s*\{{', text)
    if not match:
        return ''
    start = match.end() - 1
    depth = 0
    for index, char in enumerate(text[start:], start):
        if char == '{':
            depth += 1
        elif char == '}':
            depth -= 1
            if depth == 0:
                return text[start:index + 1]
    return ''


def code_only(text: str) -> str:
    return re.sub(r'"(?:\\.|[^"\\])*"', '""', text)


def temps_reading(oml: str, field: str) -> set[str]:
    pattern = rf'^(__\w+)\s*(?::\s*[A-Za-z_]\w*)?\s*=\s*read\(\s*{re.escape(field)}\s*\)\s*;'
    return set(re.findall(pattern, oml, re.M))


def slot_reads(block: str, slot: str, field: str, oml: str) -> bool:
    if re.search(rf'\b{slot}\s*=\s*read\(\s*{re.escape(field)}\s*\)', block):
        return True
    return any(re.search(rf'\b{slot}\s*=\s*read\(\s*{re.escape(temp)}\s*\)', block) for temp in temps_reading(oml, field))


def endpoint_errors(fields: set[str], oml: str) -> list[str]:
    errors = []
    private = object_block(oml, 'source_private')
    for role, slots in ENDPOINT_ROLES.items():
        block = object_block(oml, role)
        for slot, names in slots.items():
            for field in sorted(names & fields):
                if not slot_reads(block, slot, field, oml):
                    errors.append(f'{field} must be {role}.endpoint.{slot}')
                if re.search(rf'\b{re.escape(field)}\s*=\s*read\(\s*{re.escape(field)}\s*\)', private):
                    errors.append(f'{field} is already mapped and must not be repeated in source_private')
    return errors


PROTOCOL_SLOTS = (
    ('protocol', ('i_ipproto', 'ip_proto', 'proto', 'protocol')),
    ('application_protocol', ('s_protocol', 's_application', 'application', 'app', 'app_pro')),
)
ENRICHMENT = (
    (r'\bfrom\s+geo\.', 'geo query'),
    (r'\bfrom\s+asset\.', 'asset query'),
    (r'\bintranet_replace\s*\(', 'intranet_replace'),
    (r'\bip_to_biguint\b', 'ip_to_biguint'),
    (r'\baccess_direct\s*\(', 'access_direct'),
    (r'\bgeo\s*=\s*object\b', 'geo object'),
    (r'\basset_(?:id|name|type)\s*=', 'asset field'),
    (r'\b(?:system|organization)\s*=\s*object\b', 'asset ownership object'),
)


def protocol_errors(fields: set[str], oml: str) -> list[str]:
    errors = []
    network = object_block(oml, 'network')
    private = object_block(oml, 'source_private')
    for slot, names in PROTOCOL_SLOTS:
        chosen = next((name for name in names if name in fields), None)
        if not chosen:
            continue
        if not slot_reads(network, slot, chosen, oml):
            errors.append(f'{chosen} must be facets.network.{slot}')
        if re.search(rf'\b{re.escape(chosen)}\s*=\s*read\(\s*{re.escape(chosen)}\s*\)', private):
            errors.append(f'{chosen} is already mapped and must not be repeated in source_private')
    return errors


def enrichment_errors(oml: str) -> list[str]:
    return [f'simple profile excludes {label}' for pattern, label in ENRICHMENT if re.search(pattern, oml)]


def alias_errors(oml: str) -> list[str]:
    errors = []
    for name, source in re.findall(r'^(__\w+)\s*=\s*read\(\s*([A-Za-z_]\w*)\s*\)\s*;', oml, re.M):
        if source.startswith('__') or re.search(rf'@{re.escape(name)}\b', oml):
            continue
        errors.append(f'unnecessary temporary {name}; read({source}) at the use site')
    for name in re.findall(r'^(__\w+)\s*=\s*chars\s*\(', oml, re.M):
        if re.search(rf'@{re.escape(name)}\b', oml) and not re.search(rf'\bread\(\s*{re.escape(name)}\s*\)', oml):
            errors.append(f'inline chars temporary {name} into fmt')
    return errors


TYPES = (
    r'(?:time/clf|time_timestamp|time_3339|time_2822|time_iso|time|http/request|http/status|http/agent|http/method|'
    r'ip_net|chars|digit|float|ip|port|bool|sn|hex|base64|domain|email|url|array(?:/\w+)?|json|kvarr)'
)
TIME_TYPES = {'time', 'time_timestamp', 'time/clf', 'time_3339', 'time_2822', 'time_iso'}
JSON_CAPTURE = rf'\b({TYPES})@([A-Za-z_][\w-]*)(?:/([A-Za-z_][\w-]*))?(?::([A-Za-z_]\w*))?'
TEXT_CAPTURE = rf'(?<![@\w/])({TYPES})(?:\([^()]*\))?:([A-Za-z_]\w*)'


def text_coverage_problems(log: str, encoded: str) -> list[str]:
    """Plain-text logs: long words in the raw line must survive into the output (catches truncated messages)."""
    months = {'jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'}
    words = {w for w in re.findall(r'[A-Za-z][A-Za-z0-9_.-]{3,}', log) if w.lower() not in {'http', 'https'}}
    return [f'log text {w!r} missing from business output (truncated field? use chars:x\\0 for trailing text)'
            for w in sorted(words) if w not in encoded and w[:3].lower() not in months]


def container_names(wpl: str) -> set[str]:
    names = set(re.findall(r'(?<![@\w/])' + TYPES + r':([A-Za-z_]\w*)\s*\|\s*\(', wpl))
    names.update(re.findall(r'\btake\(\s*([A-Za-z_]\w*)\s*\)', wpl))
    return names


def capture_types(wpl: str) -> dict[str, str]:
    types = {}
    for kind, parent, child, alias in re.findall(JSON_CAPTURE, wpl):
        types[alias or child or parent] = kind
    for kind, name in re.findall(TEXT_CAPTURE, wpl):
        types[name] = kind
    return types


def time_type_errors(wpl: str, oml: str) -> list[str]:
    types = capture_types(wpl)
    errors = []
    for field in re.findall(r'pipe\s+read\(\s*([A-Za-z_]\w*)\s*\)\s*\|\s*Time::to_ts_zone\s*\(', oml):
        if types.get(field) not in TIME_TYPES:
            errors.append(f'{field} must be captured with a WPL time type (time, time/clf, time_timestamp...) before Time::to_ts_zone')
    return errors


UNSUPPORTED_TYPES = ('domain', 'email', 'url', 'obj')
STRICT_TYPES = {'ip', 'digit', 'float', 'port', 'time', 'time/clf', 'time_timestamp', 'time_3339', 'time_2822', 'time_iso', 'ip_net', 'bool'}


def wpl_errors(wpl: str, sample: dict | str = '') -> list[str]:
    errors = []
    for kind in UNSUPPORTED_TYPES:
        if re.search(rf'(?<![\w@/]){kind}(?::|@)', wpl):
            errors.append(f'WPL type {kind} is unsupported by wparse 0.30.0; capture it as chars')
    if re.search(r'\balt\(\s*\(', wpl):
        errors.append('alt((...),(...)) is invalid; write one rule per format')
    if re.search(r'\bsome_of\(', wpl):
        errors.append('some_of() is unreliable; write explicit fields')
    for match in re.finditer(r'\bkvarr\b', wpl):
        pos = match.end()
        if pos < len(wpl) and wpl[pos] == '(':
            depth = 0
            while pos < len(wpl):
                depth += (wpl[pos] == '(') - (wpl[pos] == ')')
                pos += 1
                if depth == 0:
                    break
        comma_pairs = isinstance(sample, str) and re.search(r'\w=[^,]*,\s*[\w-]+=', sample)
        if not re.match(r'\s*[\\{]', wpl[pos:]) and not comma_pairs:
            errors.append('kvarr defaults to comma-separated pairs; add \\s, \\; or {pattern} for other separators, otherwise the first value swallows the rest')
            break
    if re.search(r'\^\d+', wpl):
        errors.append('^N fixed-width format is not valid WPL syntax here')
    return errors


def placeholder_errors(sample: dict | str, wpl: str) -> list[str]:
    """ip/digit/time captures fail the whole rule when the sample value is empty or '-'."""
    errors = []
    if isinstance(sample, dict):
        for kind, parent, child, alias in re.findall(JSON_CAPTURE, wpl):
            if kind not in STRICT_TYPES:
                continue
            value = sample.get(parent)
            if child and isinstance(value, dict):
                value = value.get(child)
            if isinstance(value, str) and value.strip() in {'', '-', '--', 'null', 'N/A'}:
                errors.append(f'{alias or child or parent} is {kind} but the sample value is {value!r}; use chars')
    else:
        for key, quoted, bare in re.findall(r'\b([A-Za-z_][A-Za-z_0-9]*)=(?:"([^"]*)"|([^\s]+))', sample):
            value = quoted or bare
            if value.strip() in {'', '-', '--'}:
                kind = re.search(rf'\b({TYPES})@{re.escape(key)}\b', wpl)
                if kind and kind.group(1) in STRICT_TYPES:
                    errors.append(f'{key} is {kind.group(1)} but the sample value is {value!r}; use chars')
    return errors


def text_errors(sample: str, wpl: str) -> list[str]:
    errors = []
    if '\\"' in sample and 'unquote/unescape' not in wpl:
        errors.append('raw text contains \\" so the rule body must start with |unquote/unescape|')
    if 'unquote/unescape' in wpl and re.search(r'\bjson_unescape\s*\(|\bchars_replace\s*\(', wpl):
        errors.append('do not combine unquote/unescape with json_unescape/chars_replace for plain text logs')
    if re.search(r'symbol\(\s*["\[\]\\\']\s*\)', wpl):
        errors.append('symbol() is for stable log markers; use <[,]> or a trailing " format to take delimiters')
    if re.search(r'<\s*"\s*,\s*"\s*>', wpl):
        errors.append('quoted fields use the field-name suffix ", never <",">')
    if re.search(r'\bchars:\w+\\0\s*\|\s*(?:take\(\w+\)\s*\|\s*)?chars_replace', wpl) and re.search(r'\d+\.\d+\.\d+\.\d+ \S+ \S+ \[', sample):
        errors.append('CLF access logs do not need chars_replace; use time/clf, <[,]> and quoted fields')
    return errors


def static_errors(sample: dict | str, wpl: str, oml: str) -> list[str]:
    errors = []
    if isinstance(sample, dict):
        fields = set(sample)
        typed = re.findall(JSON_CAPTURE, wpl)
        json_keys = {parent for _kind, parent, _child, _alias in typed}
        captured = set()
        for _kind, parent, child, alias in typed:
            captured.add(alias or child or parent)
        captured.update(name for _kind, name in re.findall(TEXT_CAPTURE, wpl))
        missing = fields - json_keys
        if missing: errors.append(f'WPL missing JSON fields: {sorted(missing)}')
    elif 'kvarr' in wpl:
        fields = set(re.findall(r'\b([A-Za-z_]\w*)=', sample))
        captured = set(re.findall(r'@([A-Za-z_]\w*)', wpl))
        missing = fields - captured
        if missing: errors.append(f'WPL missing KV fields: {sorted(missing)}')
    else:
        fields = set()
        captured = {name for _kind, name in re.findall(TEXT_CAPTURE, wpl)}
        captured.update(re.findall(r'@([A-Za-z_]\w*)', wpl))
        errors.extend(text_errors(sample, wpl))
    if not re.search(r'#\[tag\([^\n]+\),\s*copy_event_parse\(rule:\s*"raw_log/raw_log"\)\]\s*rule\s+', wpl):
        errors.append('rule-level tag/raw annotation missing')
    if re.search(r'f_chars_has\(\s*(?:audit_log|log|message)\s*,', wpl):
        errors.append('f_chars_has cannot test a substring inside embedded text')
    roots = set(re.findall(r'^([a-z][a-z_0-9]*)\s*(?::\s*array)?\s*=', oml, re.M))
    needed = {'meta','event_kind','behavior'}
    if needed - roots: errors.append(f'OML missing roots: {sorted(needed-roots)}')
    omitted = COMPAT & roots
    if omitted: errors.append(f'simple profile omits top-level {sorted(omitted)}')
    if 'event_id' in roots or 'event' in roots: errors.append('forbidden OML root event/event_id')
    if 'subject = null' in oml or 'object = null' in oml or 'carriers = ()' in oml:
        errors.append('invalid OML null/array syntax')
    if re.search(r'\b\w+\s*:\s*\{', code_only(oml)): errors.append('JSON-style object syntax')
    if re.search(r'\b\w+\s*=\s*__\w+\s*;', oml): errors.append('bare temporary value')
    if not re.search(r'\btype\s*=\s*chars\(', oml): errors.append('behavior.type missing')
    reads = set(re.findall(r'\bread\(\s*([A-Za-z_]\w*)\s*\)', oml))
    reads.update(re.findall(r'@([A-Za-z_]\w*)', oml))
    for group in re.findall(r'\bread\(\s*option:\s*\[([^\]]*)\]', oml):
        reads.update(re.findall(r'[A-Za-z_]\w*', group))
    unknown = {x for x in reads if not x.startswith('__') and x not in captured and x not in SYSTEM}
    if unknown: errors.append(f'OML reads uncaptured fields: {sorted(unknown)}')
    unused = captured - reads - container_names(wpl)
    if unused: errors.append(f'captured fields have no OML destination: {sorted(unused)}')
    errors.extend(endpoint_errors(fields, oml))
    errors.extend(protocol_errors(fields, oml))
    errors.extend(enrichment_errors(oml))
    errors.extend(alias_errors(oml))
    errors.extend(time_type_errors(wpl, oml))
    errors.extend(wpl_errors(wpl, sample))
    errors.extend(placeholder_errors(sample, wpl))
    return errors


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('sample','wpl','oml'): p.add_argument('--'+name, required=True, type=Path)
    p.add_argument('--keep-work', type=Path, help='optional explicit location to keep isolated evidence')
    args = p.parse_args()
    lines = [line for line in args.sample.read_text().splitlines() if line.strip()]
    if not lines: p.error('sample is empty')
    samples = []
    for line in lines:
        try: parsed = json.loads(line)
        except json.JSONDecodeError: parsed = line
        if not isinstance(parsed,(dict,str)): p.error('sample line must be a JSON object or raw text')
        samples.append(parsed)
    wpl, oml = args.wpl.read_text(), args.oml.read_text()
    errors = [e for x in samples for e in static_errors(x,wpl,oml)]
    try:
        import jsonschema
    except ImportError:
        jsonschema = None
        print('Schema: NOT_RUN (jsonschema dependency unavailable)')
    if errors:
        print('FAIL static: ' + '; '.join(sorted(set(errors))))
        return 1
    with tempfile.TemporaryDirectory(prefix='wpl-oml-simple-') as temp:
        root = Path(temp) / 'project'
        shutil.copytree(ASSET,root)
        (root/'data/in_dat/sample.dat').write_text('\n'.join(lines)+'\n')
        pkg = re.search(r'\bpackage\s+([A-Za-z_]\w*)',wpl)
        rule = re.search(r'\brule\s+([A-Za-z_]\w*)\s*\{',wpl)
        if not pkg or not rule:
            print('FAIL: package/rule missing');return 1
        route = re.search(r'^rule\s*:\s*(\S+)',oml,re.M)
        if not route or route.group(1)!=f'{pkg.group(1)}/{rule.group(1)}':
            print('FAIL: OML rule target mismatch');return 1
        out = root/'models/wpl'/pkg.group(1);out.mkdir(parents=True,exist_ok=True)
        (out/'parse.wpl').write_text(wpl)
        out = root/'models/oml'/pkg.group(1)/rule.group(1);out.mkdir(parents=True,exist_ok=True)
        (out/'adm.oml').write_text(oml)
        name = re.search(r'^name\s*:\s*(\S+)',oml,re.M)
        if not name: print('FAIL: OML name missing');return 1
        sink = root/'topology/sinks/business.d/all.toml'
        sink.write_text(sink.read_text().replace('sample_event',name.group(1)))
        if args.keep_work:
            args.keep_work.mkdir(parents=True,exist_ok=True)
        if not shutil.which('wparse'):
            if shutil.which('wpadm'):
                r=subprocess.run(['wpadm','check','--work-root',str(root),'--what','all'],capture_output=True,text=True)
                if r.returncode: print('FAIL wpadm: '+(r.stdout+r.stderr)[-1500:]);return 1
            print('NOT_RUN: static checks passed; batch 未运行 (wparse unavailable)')
            return 2
        r=subprocess.run(['wparse','batch','--work-root',str(root),'--max-line',str(len(lines))],capture_output=True,text=True,timeout=120)
        outputs={key:root/'data/out_dat'/file for key,file in [('business','all.json'),('raw','raw_log.json'),('miss','miss.dat'),('error','error.dat')]}
        if args.keep_work: shutil.copytree(root,args.keep_work/'project',dirs_exist_ok=True)
        if r.returncode:
            print('FAIL batch: '+(r.stdout+r.stderr)[-3000:]);return 1
        try: business=records(outputs['business']);raw=records(outputs['raw'])
        except (ValueError,TypeError) as exc: print(f'FAIL output JSON: {exc}');return 1
        counts={k:(len(business) if k=='business' else len(raw) if k=='raw' else len([x for x in path.read_text().splitlines() if x.strip()]) if path.exists() else 0) for k,path in outputs.items()}
        if counts!={'business':len(lines),'raw':len(lines),'miss':0,'error':0}:
            print(f'FAIL output counts: {counts}; log: '+(r.stdout+r.stderr)[-1200:]);return 1
        if jsonschema is None:
            print(f'NOT_RUN Schema: batch counts {counts}; jsonschema dependency unavailable');return 2
        schema=json.loads(SCHEMA.read_text())
        validator=jsonschema.Draft202012Validator(schema)
        for i,event in enumerate(business):
            problems=[e.message for e in validator.iter_errors(event)]
            business_time=event.get('meta',{}).get('occur_time')
            if COMPAT & set(event):problems.append(f'simple profile omits top-level {sorted(COMPAT & set(event))}')
            if 'event_id' in event:problems.append('top-level event_id forbidden')
            source=samples[i]
            if isinstance(source,dict) and 'date' in source and re.search(r'pipe\s+read\(\s*date\s*\)',oml) and business_time!=int(float(source['date'])*1000):problems.append('business time differs from sample date')
            encoded=json.dumps(event,ensure_ascii=False)
            if isinstance(source,dict):
                for field,value in source.items():
                    if field in {'date','log'} or value is None: continue
                    if field=='action' and value=='ACCEPT' and event.get('behavior',{}).get('outcome')=='allowed': continue
                    if field=='action' and value=='REJECT' and event.get('behavior',{}).get('outcome')=='denied': continue
                    if isinstance(value,(str,int,float)) and str(value) not in encoded:
                        problems.append(f'{field} value missing from business output')
            log=source.get('log') if isinstance(source,dict) else source
            if isinstance(log,str):
                clf=re.search(r'\[(\d\d/[A-Za-z]{3}/\d{4}:\d\d:\d\d:\d\d) ([+-])(\d\d)(\d\d)\]',log)
                if clf:
                    offset=timedelta(hours=int(clf.group(3)),minutes=int(clf.group(4)))*(1 if clf.group(2)=='+' else -1)
                    expected=int(datetime.strptime(clf.group(1),'%d/%b/%Y:%H:%M:%S').replace(tzinfo=timezone(offset)).timestamp()*1000)
                    if business_time!=expected: problems.append('CLF time differs from meta.occur_time')
                if 'kvarr' not in wpl and not re.search(r'\b[A-Za-z_]\w*=', log):
                    problems.extend(text_coverage_problems(log, encoded))
                for ip in re.findall(r'(?<![\d.])\d{1,3}(?:\.\d{1,3}){3}(?![\d.])',log):
                    if ip not in encoded: problems.append(f'log IP {ip} missing from business output')
                for key,quoted,bare in re.findall(r'\b([A-Za-z_][A-Za-z_0-9]*)=(?:"([^"]*)"|([^\s]+))',log):
                    value=quoted or bare
                    if key in {'time','date','timestamp'} and re.fullmatch(r'\d{4}-\d\d-\d\d \d\d:\d\d:\d\d', value):
                        zone = re.search(r'Time::to_ts_zone\(([-+]?\d+),\s*ms\)', oml)
                        if zone:
                            expected=int(datetime.strptime(value,'%Y-%m-%d %H:%M:%S').replace(tzinfo=timezone(timedelta(hours=int(zone.group(1))))).timestamp()*1000)
                            if business_time!=expected: problems.append(f'log {key} business time mismatch')
                            continue
                    if key=='msg':
                        value=value.removeprefix('audit')
                    if value and value not in encoded:
                        problems.append(f'log {key} value missing from business output')
            if i>=len(raw): problems.append('raw output missing')
            elif isinstance(source,dict):
                try: preserved=json.loads(raw[i].get('raw_msg','null'))==source
                except json.JSONDecodeError: preserved=False
                if not preserved: problems.append('raw output does not preserve the source JSON')
            elif raw[i].get('raw_msg')!=source:
                problems.append('raw output does not preserve source text')
            if problems: print(f'FAIL business[{i}]: '+ '; '.join(problems));return 1
        print(f'OK batch: business={counts["business"]} raw={counts["raw"]} miss=0 error=0; Schema and time checked')
    return 0

if __name__=='__main__': sys.exit(main())
