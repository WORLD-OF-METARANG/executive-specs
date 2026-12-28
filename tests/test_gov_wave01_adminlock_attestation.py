import json
import pathlib
import re
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
ATTEST_PATH = REPO_ROOT / "governance" / "adminlock-branch-protection-attestation.json"
CORE_WF_PATH = REPO_ROOT / ".github" / "workflows" / "metarang-core.yml"
REFRESH_WF_PATH = REPO_ROOT / ".github" / "workflows" / "refresh-constitution-digest.yml"
DNA_PATH = REPO_ROOT / "metarang.dna.json"
AGENTS_PATH = REPO_ROOT / "AGENTS.md"

CANONICAL_CHECKS = [
    "ai-spec-gate / gemini-spec-hard-gate",
    "arbitration-gate / governance-arbitration-quorum",
    "auto-ci / ci-summary-gate",
    "governance / Validate Conventional Title, Citizen-ID, DCO & Hub Metadata",
    "security-gate / security-summary-gate",
]


class TestGovWave01AdminlockAttestation(unittest.TestCase):
    def test_adminlock_attestation_and_5_gate_invariants(self):
        self.assertTrue(ATTEST_PATH.is_file(), "Missing adminlock branch-protection attestation")
        raw = ATTEST_PATH.read_bytes()
        self.assertNotIn(b"\r\n", raw, "CRLF forbidden in attestation JSON")
        doc = json.loads(raw.decode("utf-8"))
        self.assertEqual(doc["task_uid"], "MR-BUG-GOV-ADMINLOCK-EXECUTIVES")
        self.assertEqual(doc["finding_id"], "GOV-PLANE-ADMINLOCK-EXECUTIVES")
        self.assertEqual(doc["repository"], "WORLD-OF-METARANG/executive-specs")
        bp = doc["branch_protection_state"]
        self.assertTrue(bp["enforce_admins"])
        self.assertTrue(bp["strict_status_checks"])
        self.assertEqual(sorted(bp["required_status_checks"]), CANONICAL_CHECKS)
        self.assertEqual(bp["required_approving_review_count"], 1)
        self.assertTrue(bp["require_code_owner_reviews"])
        self.assertTrue(bp["dismiss_stale_reviews"])
        self.assertTrue(bp["required_linear_history"])
        self.assertFalse(bp["allow_force_pushes"])
        self.assertFalse(bp["allow_deletions"])

    def test_bot_continuity_and_control_plane_standardization(self):
        core_txt = CORE_WF_PATH.read_text(encoding="utf-8")
        self.assertRegex(core_txt, re.compile(r"^permissions:\s*\{\s*\}", re.MULTILINE))
        refresh_txt = REFRESH_WF_PATH.read_text(encoding="utf-8")
        self.assertIn("GH006", refresh_txt)
        self.assertIn("chore/auto-refresh-constitution-digest", refresh_txt)
        dna = json.loads(DNA_PATH.read_text(encoding="utf-8"))
        self.assertEqual(dna.get("dna_schema_version") or dna.get("schema_version"), "2.1.0")
        self.assertIn("Autonomous Preflight Bootloader", AGENTS_PATH.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
