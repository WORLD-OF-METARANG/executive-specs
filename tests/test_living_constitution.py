import json
import pathlib
import re
import subprocess
import sys
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
CONST_JSON = REPO_ROOT / "constitution" / "governance-constitution.json"
CONST_SCHEMA = REPO_ROOT / "constitution" / "governance-constitution.schema.json"
CONST_MD = REPO_ROOT / "constitution" / "CONSTITUTION.md"
GEMINI_MD = REPO_ROOT / "GEMINI.md"

EXPECTED_LAW_IDS = [
    "GOV-ISSUE-01",
    "GOV-PR-TIMELINE-02",
    "GOV-REGTEST-03",
    "GOV-LEASE-04",
    "GOV-CONSUMER-05",
    "GOV-DOCS-06",
    "GOV-MODULAR-07",
    "GOV-EDGE-08",
    "GOV-LEDGER-09",
    "GOV-ALGO-10",
    "GOV-STAGE-11",
    "GOV-RCA-12",
]

REQUIRED_RULE_CODES = {
    "TH-01", "TH-02", "TH-03", "TH-04", "TH-04-LEASE", "TH-04-QUEUED", "TH-05", "TH-PASS",
    "CI-01", "CI-02", "CI-03", "CI-04", "CI-05", "CI-PASS",
    "TOPO-01", "TOPO-02", "CG-ALGO-01", "TOPO-PASS",
    "AUD-01", "AUD-02", "AUD-03", "AUD-04", "AUD-05", "AUD-PASS",
    "DOC-01", "DOC-02", "DOC-03", "DOC-PASS",
    "CONS-01", "LOCKSTEP_READY", "CONS-PASS",
    "RCA-INV-01", "RCA-INV-02", "RCA-INV-03", "RCA-INV-04", "RCA-INV-05",
}


class TestLivingGovernanceConstitution(unittest.TestCase):
    def test_files_exist_and_use_lf_line_endings(self):
        for fp in (CONST_JSON, CONST_SCHEMA, CONST_MD, GEMINI_MD):
            self.assertTrue(fp.is_file(), f"Missing required file: {fp}")
            self.assertNotIn(b"\r\n", fp.read_bytes(), f"CRLF forbidden in {fp}")

    def test_constitution_contains_all_twelve_laws_and_rule_codes(self):
        doc = json.loads(CONST_JSON.read_text(encoding="utf-8"))
        schema = json.loads(CONST_SCHEMA.read_text(encoding="utf-8"))

        self.assertEqual(doc["constitution_version"], "2.2.0")
        for req_key in schema["required"]:
            self.assertIn(req_key, doc, f"Missing required top-level key: {req_key}")

        law_ids = [law["law_id"] for law in doc["laws"]]
        self.assertEqual(law_ids, EXPECTED_LAW_IDS)

        rule_codes = {r["rule_code"] for r in doc["arbiter_rule_registry"]}
        missing = REQUIRED_RULE_CODES - rule_codes
        self.assertEqual(missing, set(), f"Missing arbiter rule codes: {missing}")

        for rule in doc["arbiter_rule_registry"]:
            self.assertIn(rule["law_id"], EXPECTED_LAW_IDS)

    def test_no_hardcoded_repository_counts_in_constitution(self):
        text = CONST_JSON.read_text(encoding="utf-8")
        self.assertIsNone(
            re.search(r"\b(35|39|40|41)\s+repositor", text, re.IGNORECASE),
            "Constitution JSON must never hardcode repository counts",
        )

    def test_digest_matches_canonical_json(self):
        proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "render_constitution_digest.py"), "--check"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    def test_gemini_md_contains_autonomous_preflight_bootloader(self):
        text = GEMINI_MD.read_text(encoding="utf-8")
        self.assertIn("Autonomous Preflight Bootloader", text)
        self.assertIn("metarang_preflight.py", text)
        self.assertIn("metarang_get_live_governance_context", text)


if __name__ == "__main__":
    unittest.main()
