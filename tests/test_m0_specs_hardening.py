"""M0.3 Regression Suite for executive-specs (Q-198 v2.9.0 + SEC-ES-02..05)."""
from __future__ import annotations

import json
import pathlib
import re
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestM0ExecutiveSpecsHardening(unittest.TestCase):
    def test_q198_v290_laws_16_17_18_and_rule_codes(self):
        doc = json.loads((REPO_ROOT / "constitution/governance-constitution.json").read_text(encoding="utf-8"))
        self.assertEqual(doc["constitution_version"], "2.9.0")
        laws_by_id = {lw["law_id"]: lw for lw in doc["laws"]}
        self.assertEqual(len(laws_by_id), 18)

        for lid, expected_codes in (
            ("GOV-BUGFIRST-16", ["BUG-01", "BUG-02", "BUG-03", "BUG-04"]),
            ("GOV-TEAMS-17", ["TEAM-01", "TEAM-02", "TEAM-03", "TEAM-04"]),
            ("GOV-MILESTONE-18", ["MILE-01", "MILE-02", "MILE-03", "MILE-04"]),
        ):
            self.assertIn(lid, laws_by_id)
            self.assertEqual(laws_by_id[lid]["severity"], "CONSTITUTIONAL")
            self.assertEqual(laws_by_id[lid]["enforced_rule_codes"], expected_codes)

        rules_by_code = {r["rule_code"]: r for r in doc["arbiter_rule_registry"]}
        self.assertIn("72", rules_by_code["BUG-01"]["description_en"])
        self.assertIn("First-Merged-Wins", rules_by_code["BUG-02"]["description_en"])
        self.assertIn("14", rules_by_code["BUG-03"]["description_en"])
        self.assertIn("100%", rules_by_code["TEAM-01"]["description_en"])
        self.assertIn("42161", rules_by_code["TEAM-03"]["description_en"])
        for m_code, m_tag in (("MILE-01", "M0"), ("MILE-02", "M1"), ("MILE-03", "M3"), ("MILE-04", "M4")):
            self.assertIn(m_tag, rules_by_code[m_code]["description_en"])

    def test_sec_es_02_refactor_protocol_schema_hardened(self):
        schema = json.loads((REPO_ROOT / "playbooks/refactor-protocol.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(schema["type"], "object")
        self.assertIs(schema.get("additionalProperties"), False)
        self.assertIn("ordered_waves", schema["required"])
        props = schema["properties"]
        self.assertRegex("HM-2000001", props["citizen_id"]["pattern"])
        self.assertIsNone(re.search(props["citizen_id"]["pattern"], "BAD-ID"))
        for ep in ("EP-README-SYNC-00", "EP-ORG-AUDIT-00", "EP-ALN-00", "EP-ENTRY-00", "EP-NEXT-QA-00"):
            self.assertRegex(ep, props["epic_uid"]["pattern"])
        waves_cfg = props["ordered_waves"]
        self.assertEqual(waves_cfg.get("minItems"), 1)
        item_cfg = waves_cfg["items"]
        self.assertIs(item_cfg.get("additionalProperties"), False)
        self.assertEqual(item_cfg["properties"]["verification_commands"].get("minItems"), 1)

    def test_sec_es_03_and_05_specs_and_adr_alignment(self):
        adr = (REPO_ROOT / "adr/ADR-0001-dao-governance-rfc-lifecycle.md").read_text(encoding="utf-8")
        self.assertNotIn("v2.1.0", adr)
        self.assertIn("v2.3.0", adr)
        self.assertIn("reusable-security-gate.yml", adr)
        self.assertIsNone(re.search(r"\b39\b[-\s]+repositor", adr, re.IGNORECASE))

        pb = (REPO_ROOT / "playbooks/MULTI_REPO_AI_REFACTOR_PLAYBOOK.md").read_text(encoding="utf-8")
        self.assertNotIn("3 `metarang-core.yml` CI gates", pb)
        self.assertIn("`4` Zero-Override `ci-actions@v2` hard gates", pb)
        self.assertIsNone(re.search(r"\b(?:39|40|41)\b", pb))

        mcp = (REPO_ROOT / "specs/MCP_V2_EXECUTIVE_SPEC.md").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"\b(?:39|40|41)\s+Active Public Repositories", mcp, re.IGNORECASE))

    def test_sec_es_04_root_agents_dna_gitignore_and_alias(self):
        for fn in ("AGENTS.md", "GEMINI.md", "metarang.dna.json", ".gitignore"):
            fp = REPO_ROOT / fn
            self.assertTrue(fp.is_file(), f"Missing {fn}")
            self.assertNotIn(b"\r\n", fp.read_bytes(), f"CRLF in {fn}")
        agents_txt = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("Autonomous Preflight Bootloader", agents_txt)
        dna = json.loads((REPO_ROOT / "metarang.dna.json").read_text(encoding="utf-8"))
        self.assertEqual(dna["repo_id"], "REPO-008")
        self.assertEqual(dna["operational_alias_id"], "REPO-035")
        self.assertIn("dna_schema_version", dna)


if __name__ == "__main__":
    unittest.main()
