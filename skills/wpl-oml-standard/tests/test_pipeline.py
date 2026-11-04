import hashlib
import importlib.util
import json
import sys
import unittest
from pathlib import Path


SCRIPT = Path(__file__).parents[1] / "scripts" / "check_pipeline.py"
spec = importlib.util.spec_from_file_location("check_pipeline", SCRIPT)
pipeline = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = pipeline
assert spec.loader is not None
spec.loader.exec_module(pipeline)


def behavior_event():
    return {
        "meta": {
            "schema_version": "2.0",
            "tenant_id": "tenant-1",
            "event_id": "evt-1",
            "occur_time": 1788404400000,
            "ingest_time": 1788504862945,
            "parse_time": 1788504862945,
            "mapping_id": "vendor.product.log.behavior.v2",
            "data_source": {"vendor": "vendor", "product": "product", "category": "alert"},
            "source_record": {"log_type": "example", "record_kind": "finding"},
        },
        "event_kind": "behavior",
        "behavior": {"layer": "application", "type": "appear", "outcome": "denied"},
        "subject": {
            "entity_type": "process",
            "ref_id": "process::C:\\Windows\\System32\\cmd.exe",
            "process": {"name": "cmd.exe", "file": {"path": "C:\\Windows\\System32\\cmd.exe"}},
        },
        "object": None,
        "carriers": [{
            "ref_id": "process::C:\\Windows\\explorer.exe",
            "entity_type": "process",
            "carrier_role": "parent_process",
            "process": {"name": "explorer.exe"},
        }],
        "observation": {
            "observation_id": "evt-1",
            "observer": {"entity_type": "device", "ref_id": "device::sensor-1", "device": {"vendor": "vendor"}},
            "action": "detect",
            "assertion": {"conclusion": "block"},
            "evidence_refs": ["source_record:1"],
        },
        "extensions": {"source_private": {"vendor_code": "x"}},
        "attacker_entity": "",
        "victim_entity": "",
        "attacker_ip": "",
        "victim_ip": "",
        "occur_time": 1788404400000,
    }


COMPAT_OML = (
    "attacker_entity = chars(\"\");\n"
    "victim_entity = chars(\"\");\n"
    "attacker_ip = chars(\"\");\n"
    "victim_ip = chars(\"\");\n"
    "occur_time = read(__occur_time);\n"
    "__occur_time = read(time);\n"
)


class PipelineValidationTests(unittest.TestCase):
    def test_behavior_accepts_kafka_unix_ms_and_complete_carrier(self):
        event = behavior_event()
        self.assertEqual(pipeline.validate_behavior(event), [])
        self.assertEqual(pipeline.jsonschema_errors(event), [])

    def test_carriers_may_be_omitted_but_not_empty(self):
        event = behavior_event()
        event.pop("carriers")
        event["behavior"].pop("message", None)
        self.assertEqual(pipeline.validate_behavior(event), [])
        self.assertEqual(pipeline.jsonschema_errors(event), [])
        # carriers/facets/behavior_message are nullable VARIANT/VARCHAR columns in Doris.
        self.assertEqual(pipeline.doris_projection_errors(event), [])
        event["carriers"] = []
        self.assertTrue(any("non-empty array or omitted" in e for e in pipeline.validate_behavior(event)))

    def test_retained_top_level_projections_are_required(self):
        event = behavior_event()
        event.pop("victim_ip")
        event["occur_time"] = 1
        errors = pipeline.validate_behavior(event)
        self.assertTrue(any("victim_ip must be a string" in e for e in errors))
        self.assertTrue(any("occur_time must equal meta.occur_time" in e for e in errors))
        self.assertTrue(pipeline.jsonschema_errors(event))

    def test_event_id_top_level_projection_is_rejected(self):
        event = behavior_event()
        event["event_id"] = "evt-1"
        self.assertTrue(any("retired top-level" in error for error in pipeline.validate_behavior(event)))

    def test_legacy_roots_and_other_category_are_rejected(self):
        event = behavior_event()
        event["roles_obj"] = {}
        event["meta"]["data_source"]["category"] = "other"
        errors = pipeline.validate_behavior(event)
        self.assertTrue(any("legacy envelope root" in e for e in errors))
        self.assertTrue(any("category invalid" in e for e in errors))

    def test_control_outcome_requires_assertion(self):
        event = behavior_event()
        event.pop("observation")
        errors = pipeline.validate_behavior(event)
        self.assertTrue(any("requires observation.assertion.conclusion" in e for e in errors))

    def test_raw_digest_and_unix_ms(self):
        raw_msg = '{"id":"1"}'
        raw = {
            "tenant_id": "tenant-1",
            "occur_time": 1788404400000,
            "event_id": "evt-1",
            "raw_msg": raw_msg,
            "raw_msg_digest": hashlib.md5(raw_msg.encode()).hexdigest(),
            "digest_algo": "md5",
        }
        self.assertEqual(pipeline.validate_raw(raw), [])

    def test_doris_contract_and_output_projection(self):
        event = behavior_event()
        self.assertEqual(pipeline.doris_contract_errors(), [])
        self.assertEqual(pipeline.doris_projection_errors(event), [])
        event["meta"]["occur_time"] = 1788404400
        self.assertEqual(pipeline.doris_projection_errors(event), [])

    def test_doris_projection_rejects_required_and_varchar_errors(self):
        event = behavior_event()
        event["meta"]["tenant_id"] = " "
        event["behavior"]["message"] = "x" * 4097
        errors = pipeline.doris_projection_errors(event)
        self.assertTrue(any("tenant_id must be a non-empty string" in e for e in errors))
        self.assertTrue(any("behavior_message exceeds VARCHAR(4096)" in e for e in errors))
        event["meta"]["tenant_id"] = "tenant"
        event["behavior"]["message"] = "ok"
        event["meta"]["occur_time"] = "2026-09-07T00:00:00Z"
        self.assertEqual(pipeline.doris_projection_errors(event), [])

    def test_static_oml_requires_behavior_envelope(self):
        path = Path(self.id().replace("/", "_") + ".oml")
        try:
            path.write_text(
                "name : example\nrule : pkg/example\n---\n" +
                COMPAT_OML +
                "__device_ip: ip = read(wp_src_ip);\n"
                "meta = object {\n"
                "  schema_version = chars(\\\"2.0\\\");\n"
                "  data_source = object { instance_id = read(__device_ip); };\n"
                "};\n"
                "event_kind = chars(behavior);\n"
                "behavior = (layer = chars(application));\n"
                "subject = ();\n"
                "object = ();\n"
                "carriers = ();\n",
                encoding="utf-8",
            )
            self.assertEqual(pipeline.static_oml(path), [])
        finally:
            path.unlink(missing_ok=True)

    def test_static_oml_rejects_unprojected_knowledge_results(self):
        path = Path(self.id().replace("/", "_") + ".oml")
        try:
            path.write_text(
                "__country, __city = select country, city from geo.ip_geo;\n"
                "meta = (schema_version = chars(\"2.0\"));\n"
                "event_kind = chars(behavior);\n"
                "behavior = (layer = chars(application));\n"
                "carriers = ();\n"
                "extensions = (country = read(__country));\n",
                encoding="utf-8",
            )
            errors = pipeline.static_oml(path)
            self.assertTrue(any("__city" in error and "not projected" in error for error in errors))
        finally:
            path.unlink(missing_ok=True)

    def test_static_oml_requires_both_enrichments_for_normalized_ip_role(self):
        path = Path(self.id().replace("/", "_") + ".oml")
        try:
            path.write_text(
                "__sip: ip = read(sip);\n"
                "meta = (schema_version = chars(\"2.0\"));\n"
                "event_kind = chars(behavior);\n"
                "behavior = (layer = chars(network));\n"
                "carriers = ();\n",
                encoding="utf-8",
            )
            errors = pipeline.static_oml(path)
            self.assertTrue(any("sip is missing GeoIP" in error for error in errors))
        finally:
            path.unlink(missing_ok=True)

    def test_static_oml_requires_intranet_mask_before_ip_number(self):
        path = Path(self.id().replace("/", "_") + ".oml")
        try:
            path.write_text(
                "__sip: ip = read(sip);\n"
                "__sip_num = pipe @__sip | ip_to_biguint;\n"
                "meta = (schema_version = chars(\"2.0\"));\n"
                "event_kind = chars(behavior);\n"
                "behavior = (layer = chars(network));\n",
                encoding="utf-8",
            )
            errors = pipeline.static_oml(path)
            self.assertTrue(any("GeoIP ip_to_biguint must be preceded" in error for error in errors))
        finally:
            path.unlink(missing_ok=True)

    def test_asset_lookup_must_not_use_intranet_mask_and_ignore_is_exempt(self):
        path = Path(self.id().replace("/", "_") + ".oml")
        try:
            path.write_text(
                "name : x\nrule : p/x\n---\n"
                "__sip_asset_num = pipe @__sip | intranet_replace(\"202.106.0.0\") | ip_to_biguint;\n",
                encoding="utf-8",
            )
            errors = pipeline.static_oml(path)
            self.assertTrue(any("asset lookup ip_to_biguint must not" in e for e in errors))
            path.write_text("name : ignore\nrule : p/ignore\n---\n* = read();\n", encoding="utf-8")
            self.assertEqual(pipeline.static_oml(path), [])
            path.write_text("name : raw_log\nrule : raw_log/raw_log\n---\n* = read();\n", encoding="utf-8")
            self.assertEqual(pipeline.static_oml(path), [])
        finally:
            path.unlink(missing_ok=True)

    def test_record_kind_ref_placeholder_empty_object_and_record_conclusion(self):
        event = behavior_event()
        event["meta"]["source_record"]["record_kind"] = "security_log"
        event["subject"]["ref_id"] = "process::----"
        event["facets"] = {"network": {}}
        errors = pipeline.validate_behavior(event)
        self.assertTrue(any("record_kind invalid" in e for e in errors))
        self.assertTrue(any("placeholder identity" in e for e in errors))
        self.assertTrue(any("empty objects are forbidden" in e for e in errors))
        event = behavior_event()
        event["behavior"]["outcome"] = "denied"
        event["observation"]["action"] = "record"
        event["observation"]["assertion"] = {"conclusion": "deny"}
        self.assertEqual(pipeline.validate_behavior(event), [])
        event["observation"]["assertion"] = {"conclusion": "deny", "title": "x"}
        self.assertTrue(any("may only carry assertion.conclusion" in e for e in pipeline.validate_behavior(event)))

    def test_static_oml_header_mapping_id_and_timezone(self):
        path = Path(self.id().replace("/", "_") + ".oml")
        try:
            path.write_text(
                "name : wrong_name\nrule : pkg/example\n---\n"
                "__t = pipe read(time) | Time::to_ts_zone(5, ms);\n"
                "meta = object { mapping_id = chars(pkg_example_v2); t = read(__t); };\n"
                "event_kind = chars(behavior);\n"
                "behavior = (layer = chars(network));\n",
                encoding="utf-8",
            )
            errors = pipeline.static_oml(path)
            self.assertTrue(any("mapping_id must look like" in e for e in errors))
            self.assertTrue(any("OML name must equal the rule name" in e for e in errors))
            self.assertTrue(any("to_ts_zone zone must be 8" in e for e in errors))
        finally:
            path.unlink(missing_ok=True)

    def test_mapping_id_accepts_dotted_patch_version(self):
        self.assertTrue(pipeline.MAPPING_ID_RE.fullmatch("suricata.suricata_http.behavior.v2"))
        self.assertTrue(pipeline.MAPPING_ID_RE.fullmatch("suricata.suricata_http.behavior.v2.01"))
        self.assertTrue(pipeline.MAPPING_ID_RE.fullmatch("sxf_probe.sxf_probe_http_session.behavior.v2.01"))
        self.assertFalse(pipeline.MAPPING_ID_RE.fullmatch("suricata.suricata_http.behavior.v2."))
        self.assertFalse(pipeline.MAPPING_ID_RE.fullmatch("pkg_example_v2"))
        self.assertFalse(pipeline.MAPPING_ID_RE.fullmatch("suricata.suricata_http.behavior.v2.0a"))


    def test_static_oml_rejects_empty_carriers_and_null_literal(self):
        path = Path(self.id().replace("/", "_") + ".oml")
        try:
            path.write_text(
                COMPAT_OML +
                "meta = (schema_version = chars(\"2.0\"));\n"
                "event_kind = chars(behavior);\n"
                "behavior = (layer = chars(network));\n"
                "subject = null;\n"
                "carriers = array {};\n",
                encoding="utf-8",
            )
            errors = pipeline.static_oml(path)
            self.assertTrue(any("empty carriers array" in e for e in errors))
            self.assertTrue(any("no null literal" in e for e in errors))
        finally:
            path.unlink(missing_ok=True)

    def test_static_oml_rejects_mapping_temp_and_event_id_top_level_projection(self):
        path = Path(self.id().replace("/", "_") + ".oml")
        try:
            path.write_text(
                "__mapping_id = chars(example.mapping.v2);\n"
                "attacker_entity = chars(\"\");\n"
                "victim_entity = chars(\"\");\n"
                "attacker_ip = chars(\"\");\n"
                "victim_ip = chars(\"\");\n"
                "event_id = chars(\"\");\n"
                "extensions = object {\n"
                "};\n"
                "meta = (schema_version = chars(\"2.0\"));\n"
                "event_kind = chars(behavior);\n"
                "behavior = (layer = chars(network));\n"
                "carriers = ();\n",
                encoding="utf-8",
            )
            errors = pipeline.static_oml(path)
            self.assertTrue(any("__mapping_id temporary is forbidden" in error for error in errors))
            self.assertTrue(any("unexpected top-level outputs" in error for error in errors))
        finally:
            path.unlink(missing_ok=True)

    def test_static_oml_accepts_retained_top_level_projection_block(self):
        path = Path(self.id().replace("/", "_") + ".oml")
        try:
            path.write_text(
                "__empty_chars = chars(\"\");\n"
                "extensions = object {\n"
                "};\n"
                "attacker_entity = read(option:[__empty_chars]);\n"
                "victim_entity = read(option:[__empty_chars]);\n"
                "attacker_ip = read(option:[__empty_chars]);\n"
                "victim_ip = read(option:[__empty_chars]);\n"
                "meta = (schema_version = chars(\"2.0\"));\n"
                "event_kind = chars(behavior);\n"
                "behavior = (layer = chars(network));\n"
                "carriers = ();\n",
                encoding="utf-8",
            )
            errors = pipeline.static_oml(path)
            self.assertFalse(any("unexpected top-level outputs" in error for error in errors))
        finally:
            path.unlink(missing_ok=True)

    def test_static_oml_rejects_source_private_duplicates(self):
        path = Path(self.id().replace("/", "_") + ".oml")
        try:
            path.write_text(
                "__time = read(time);\n"
                "meta = (schema_version = chars(\"2.0\"));\n"
                "event_kind = chars(behavior);\n"
                "behavior = (layer = chars(application));\n"
                "carriers = ();\n"
                "extensions = object { source_private = object { time = read(time); raw = read(raw); }; };\n",
                encoding="utf-8",
            )
            errors = pipeline.static_oml(path)
            self.assertTrue(any("source_private repeats standard-consumed" in error for error in errors))
        finally:
            path.unlink(missing_ok=True)


    def test_static_wpl_flags_pitfalls(self):
        bad = ['rule r { (domain:d) }', 'rule r { alt((chars:a),(chars:b)) }', 'rule r { (chars:a<",">) }',
               'rule r { (symbol("), chars:a) }', 'rule r { |unquote/unescape| (json(chars@a) | chars_replace("a","b")) }']
        for text in bad:
            self.assertTrue(pipeline.static_wpl(text), text)
        good = 'rule r { |unquote/unescape| (ip:a, time/clf:t<[,]>, chars:u", chars:x) }'
        self.assertEqual(pipeline.static_wpl(good), [])


if __name__ == "__main__":
    unittest.main()
