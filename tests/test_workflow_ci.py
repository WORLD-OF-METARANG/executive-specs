import pathlib
import re
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
WF_PATH = REPO_ROOT / ".github" / "workflows" / "metarang-core.yml"


class TestMetarangCoreWorkflowInvariants(unittest.TestCase):
    def test_workflow_secret_syntax_queue_and_arbitration(self):
        self.assertTrue(WF_PATH.is_file(), f"Missing {WF_PATH}")
        raw = WF_PATH.read_bytes()
        self.assertNotIn(b"\r\n", raw, "CRLF line endings forbidden in workflow YAML")
        text = raw.decode("utf-8")
        self.assertIsNone(re.search(r"(?<!\{)\$\{\s*secrets\.", text))
        self.assertNotIn("secrets: inherit", text)
        self.assertIn("needs: [governance, security-gate]", text)
        self.assertIn("reusable-arbitration-gate.yml@v2", text)
        self.assertIn("reusable-security-gate.yml@v2", text)
        self.assertIn("types: [opened, reopened]", text)
        self.assertEqual(text.count("${{ secrets.GEMINI_API_KEY }}"), 2)

    def test_refresh_constitution_digest_workflow_hardening(self):
        refresh_wf = REPO_ROOT / ".github" / "workflows" / "refresh-constitution-digest.yml"
        self.assertTrue(refresh_wf.is_file(), f"Missing {refresh_wf}")
        raw = refresh_wf.read_bytes()
        self.assertNotIn(b"\r\n", raw, "CRLF forbidden in refresh-constitution-digest.yml")
        text = raw.decode("utf-8")
        self.assertIn("group: executive-specs-refresh-digest", text)
        self.assertIn("cancel-in-progress: false", text)
        self.assertIn("client-id: ${{ secrets.GOVERNANCE_APP_ID }}", text)
        self.assertNotIn("app-id:", text)
        self.assertIn("git commit -s -m", text)
        self.assertIn("[skip ci]", text)
        self.assertIn("chore/auto-refresh-constitution-digest", text)
        self.assertIn("GH006", text)


if __name__ == "__main__":
    unittest.main()
