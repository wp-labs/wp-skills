import json
import sys
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL))

from scripts.run_minimal import static_errors

FIXTURE = SKILL / 'tests/fixtures'
WPL = '''package demo {
    #[tag(log_desc: "demo", log_type: "demo_event"), copy_event_parse(rule: "raw_log/raw_log")]
    rule demo_event {
        (kvarr(time@time, chars@i_srcip, chars@i_dstip, chars@i_srcport, chars@i_dstport, chars@s_srcmac, chars@s_dstmac, chars@vendor)\\s)
    }
}
'''
SAMPLE = 'vendor="Topsec" time="2022-06-23 17:27:00" i_srcip="10.0.0.1" i_dstip="10.0.0.2" i_srcport="1" i_dstport="2" s_srcmac="aa" s_dstmac="bb"'
GOOD = '''name : demo_event
rule : demo/demo_event
---
__now = Now::time();
__occur_time = pipe read(time) | Time::to_ts_zone(8, ms);
__sip: ip = read(i_srcip);
__dip: ip = read(i_dstip);
__log_id = read(wp_event_id);
__subject_ref_id = fmt("endpoint::{__sip}", @__sip);
__object_ref_id = fmt("endpoint::{__dip}", @__dip);
__evidence_ref = fmt("source_record:{__log_id}", @__log_id);
meta = object {
    schema_version = chars("2.0");
    tenant_id = chars("local-test-tenant");
    event_id = read(wp_event_id);
    occur_time = read(__occur_time);
    ingest_time = pipe @__now | Time::to_ts_ms;
    parse_time = pipe @__now | Time::to_ts_ms;
    mapping_id = chars("demo_event_v1");
    source_record = object { log_id = read(__log_id); log_type = read(log_type); log_name = read(log_desc); };
};
event_kind = chars(behavior);
behavior = object { layer = chars(network); type = chars(flow); outcome = chars(unknown); };
subject = object {
    ref_id = read(__subject_ref_id);
    entity_type = chars(endpoint);
    endpoint = object { ip = read(__sip); port = read(i_srcport); mac = read(s_srcmac); };
};
object = object {
    ref_id = read(__object_ref_id);
    entity_type = chars(endpoint);
    endpoint = object { ip = read(__dip); port = read(i_dstport); mac = read(s_dstmac); };
};
extensions = object { source_private = object { vendor = read(vendor); }; };
'''


class StaticTests(unittest.TestCase):
    def test_proctitle_fixture_has_no_static_errors(self):
        sample = json.loads((FIXTURE / 'proctitle.dat').read_text())
        errors = static_errors(sample, (FIXTURE / 'proctitle.wpl').read_text(), (FIXTURE / 'proctitle.oml').read_text())
        self.assertEqual(errors, [])

    def test_direct_endpoint_reads_pass(self):
        self.assertEqual(static_errors(SAMPLE, WPL, GOOD), [])

    def test_private_port_and_alias_fail(self):
        private = GOOD.replace('port = read(i_srcport);', '').replace(
            'vendor = read(vendor);', 'vendor = read(vendor); i_srcport = read(i_srcport);'
        )
        errors = static_errors(SAMPLE, WPL, private)
        self.assertTrue(any('i_srcport must be subject.endpoint.port' in item for item in errors))
        self.assertTrue(any('source_private' in item for item in errors))
        aliased = '__sport = read(i_srcport);\n' + GOOD.replace('port = read(i_srcport);', 'port = read(__sport);')
        alias_problems = static_errors(SAMPLE, WPL, aliased)
        self.assertTrue(any('unnecessary temporary __sport' in item for item in alias_problems))

    def test_fmt_placeholder_is_not_json_syntax(self):
        errors = static_errors(SAMPLE, WPL, GOOD)
        self.assertFalse(any('JSON-style' in item for item in errors))

    def test_geo_and_asset_enrichment_fail(self):
        enriched = GOOD.replace(
            'endpoint = object { ip = read(__sip); port = read(i_srcport); mac = read(s_srcmac); };',
            'endpoint = object { ip = read(__sip); port = read(i_srcport); mac = read(s_srcmac); geo = object { country = read(__sip_country); }; asset_id = read(__sip_asset_id); };',
        )
        enriched += '\n__sip_num = pipe @__sip | intranet_replace("202.106.0.0") | ip_to_biguint;\n'
        errors = static_errors(SAMPLE, WPL, enriched)
        self.assertTrue(any('geo object' in item for item in errors))
        self.assertTrue(any('asset field' in item for item in errors))
        self.assertTrue(any('intranet_replace' in item for item in errors))
        self.assertTrue(any('ip_to_biguint' in item for item in errors))

    def test_compat_roots_and_digit_time_fail(self):
        compat = GOOD + 'attacker_entity = match read(i_srcip) { is_empty() => chars(""); _ => read(i_srcip); };\noccur_time = read(__occur_time);\n'
        errors = static_errors(SAMPLE, WPL, compat)
        self.assertTrue(any('omits top-level' in item and 'attacker_entity' in item for item in errors))
        self.assertTrue(any('occur_time' in item for item in errors))
        digit_wpl = WPL.replace('time@time', 'digit@time')
        digit_errors = static_errors(SAMPLE, digit_wpl, GOOD)
        self.assertTrue(any('time must be captured with a WPL time type' in item for item in digit_errors))

    def test_access_fixture_and_bad_text_rules(self):
        sample = (FIXTURE / 'access.dat').read_text().strip()
        wpl, oml = (FIXTURE / 'access.wpl').read_text(), (FIXTURE / 'access.oml').read_text()
        self.assertEqual(static_errors(sample, wpl, oml), [])
        chars_replace = wpl.replace('|unquote/unescape|', '').replace(
            'chars:remote_user,', 'chars:remote_user | chars_replace("\\\"", "\""),')
        self.assertTrue(any('unquote/unescape' in item for item in static_errors(sample, chars_replace, oml)))
        symbol = wpl.replace('time/clf:access_time<[,]>', 'symbol([), time:access_time, symbol(])')
        errors = static_errors(sample, symbol, oml)
        self.assertTrue(any('symbol()' in item for item in errors))

    def test_wpl_pitfalls_fail(self):
        base = (FIXTURE / 'access.oml').read_text()
        sample = (FIXTURE / 'access.dat').read_text().strip()
        wpl = (FIXTURE / 'access.wpl').read_text()
        self.assertTrue(any('unsupported' in e for e in static_errors(sample, wpl.replace('chars:ident', 'domain:ident'), base)))
        kv = WPL.replace('\\s)', ')')
        self.assertTrue(any('kvarr defaults' in e for e in static_errors(SAMPLE, kv, GOOD)))
        placeholder_json = {'a': '', 'b': '-', 'c': 'x'}
        pw = 'package p { #[tag(log_desc: "d", log_type: "t"), copy_event_parse(rule: "raw_log/raw_log")] rule r { (json(ip@a, digit@b, chars@c)) } }'
        errors = static_errors(placeholder_json, pw, GOOD)
        self.assertTrue(any('a is ip' in e for e in errors) and any('b is digit' in e for e in errors))

    def test_text_coverage_detects_truncated_message(self):
        from scripts.run_minimal import text_coverage_problems
        log = 'Failed password for root from 1.2.3.4 port 22'
        self.assertTrue(text_coverage_problems(log, '{"message":"Failed"}'))
        self.assertEqual(text_coverage_problems(log, '{"message":"Failed password for root from 1.2.3.4 port 22"}'), [])


if __name__ == '__main__':
    unittest.main()
