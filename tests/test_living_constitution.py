import hashlib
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
PARAMS_JSON = REPO_ROOT / "constitution" / "ratified-domain-parameters.json"
PARAMS_SCHEMA = REPO_ROOT / "constitution" / "ratified-domain-parameters.schema.json"
GEMINI_MD = REPO_ROOT / "GEMINI.md"
REFACTOR_SCHEMA = REPO_ROOT / "playbooks" / "refactor-protocol.schema.json"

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
    "GOV-PRIV-13",
    "GOV-DATA-14",
    "GOV-AUTONOMY-15",
    "GOV-BUGFIRST-16",
    "GOV-TEAMS-17",
    "GOV-MILESTONE-18",
]

REQUIRED_RULE_CODES = {
    "TH-01", "TH-02", "TH-03", "TH-04", "TH-04-LEASE", "TH-04-QUEUED", "TH-05", "TH-PASS",
    "CI-01", "CI-02", "CI-03", "CI-04", "CI-05", "CI-PASS",
    "TOPO-01", "TOPO-02", "CG-ALGO-01", "TOPO-PASS",
    "AUD-01", "AUD-02", "AUD-03", "AUD-04", "AUD-05", "AUD-PASS",
    "DOC-01", "DOC-02", "DOC-03", "DOC-PASS",
    "CONS-01", "LOCKSTEP_READY", "CONS-PASS",
    "RCA-INV-01", "RCA-INV-02", "RCA-INV-03", "RCA-INV-04", "RCA-INV-05",
    "AE-MOD-01", "AE-HC-02", "AE-ISO-03", "AE-SIM-04",
    "PRIV-01", "PRIV-02", "PRIV-03", "PRIV-04",
    "DATA-01", "DATA-02", "DATA-03", "DATA-04",
    "AUTON-01", "AUTON-02", "AUTON-03", "AUTON-04", "AUTON-05", "AUTON-06",
    "BUG-01", "BUG-02", "BUG-03", "BUG-04",
    "TEAM-01", "TEAM-02", "TEAM-03", "TEAM-04",
    "MILE-01", "MILE-02", "MILE-03", "MILE-04",
}

DATA_RULE_CODES = ["DATA-01", "DATA-02", "DATA-03", "DATA-04"]
AUTON_RULE_CODES = ["AUTON-01", "AUTON-02", "AUTON-03", "AUTON-04", "AUTON-05", "AUTON-06"]

EXPECTED_BUCKET2_IDS = [f"B2-{i:02d}" for i in range(1, 13)]


class TestLivingGovernanceConstitution(unittest.TestCase):
    def test_files_exist_and_use_lf_line_endings(self):
        for fp in (CONST_JSON, CONST_SCHEMA, CONST_MD, PARAMS_JSON, PARAMS_SCHEMA, GEMINI_MD, REFACTOR_SCHEMA):
            self.assertTrue(fp.is_file(), f"Missing required file: {fp}")
            self.assertNotIn(b"\r\n", fp.read_bytes(), f"CRLF forbidden in {fp}")

    def test_constitution_contains_all_fifteen_laws_and_fifty_four_rule_codes(self):
        doc = json.loads(CONST_JSON.read_text(encoding="utf-8"))
        schema = json.loads(CONST_SCHEMA.read_text(encoding="utf-8"))

        self.assertEqual(doc["constitution_version"], "2.9.0")
        self.assertEqual(doc["task_uid"], "MR-AUTO-UNIFY-CONSTITUTION-V290")
        self.assertEqual(set(doc) - set(schema["properties"]), set(), "Unknown top-level keys")
        for req_key in schema["required"]:
            self.assertIn(req_key, doc, f"Missing required top-level key: {req_key}")

        law_ids = [law["law_id"] for law in doc["laws"]]
        self.assertEqual(law_ids, EXPECTED_LAW_IDS)
        self.assertEqual(len(law_ids), 18)

        rule_codes = {r["rule_code"] for r in doc["arbiter_rule_registry"]}
        self.assertEqual(len(doc["arbiter_rule_registry"]), 66)
        self.assertEqual(len(rule_codes), 66, "Arbiter rule codes must be distinct")
        missing = REQUIRED_RULE_CODES - rule_codes
        self.assertEqual(missing, set(), f"Missing arbiter rule codes: {missing}")

        for rule in doc["arbiter_rule_registry"]:
            self.assertIn(rule["law_id"], EXPECTED_LAW_IDS)

        self.assertIn(
            "executive-specs/constitution/ratified-domain-parameters.json",
            doc["preflight_contract"]["required_sources"],
        )

    def test_gov_priv_13_anti_escalation_invariants(self):
        doc = json.loads(CONST_JSON.read_text(encoding="utf-8"))
        laws_by_id = {law["law_id"]: law for law in doc["laws"]}
        priv_law = laws_by_id["GOV-PRIV-13"]
        self.assertEqual(priv_law["severity"], "CONSTITUTIONAL")
        self.assertEqual(priv_law["enforced_rule_codes"], ["PRIV-01", "PRIV-02", "PRIV-03", "PRIV-04"])
        self.assertIn("arbiter:ci-actions", priv_law["enforcing_arbiters"])
        self.assertIn("arbiter:task-hub", priv_law["enforcing_arbiters"])

        rules_by_code = {r["rule_code"]: r for r in doc["arbiter_rule_registry"]}
        for code in ("PRIV-01", "PRIV-02", "PRIV-03", "PRIV-04"):
            self.assertEqual(rules_by_code[code]["law_id"], "GOV-PRIV-13")
            self.assertEqual(rules_by_code[code]["outcome_type"], "veto")
        self.assertIn("5598386950", rules_by_code["PRIV-04"]["description_en"])
        self.assertIn("1296860573", rules_by_code["PRIV-04"]["description_en"])
        self.assertIn("ZERO_OVERRIDE", rules_by_code["PRIV-04"]["description_en"])

    def test_gov_data_14_data_sovereignty_invariants(self):
        doc = json.loads(CONST_JSON.read_text(encoding="utf-8"))
        laws_by_id = {law["law_id"]: law for law in doc["laws"]}
        data_law = laws_by_id["GOV-DATA-14"]
        self.assertEqual(
            data_law["title_en"],
            "Sovereign Citizen Level, Digital Asset, Valuation, Content & Central Database Evolution Governance",
        )
        self.assertEqual(data_law["severity"], "CONSTITUTIONAL")
        self.assertEqual(data_law["enforced_rule_codes"], DATA_RULE_CODES)
        self.assertEqual(sorted(data_law["enforcing_arbiters"]), ["arbiter:ci-actions", "arbiter:task-hub"])
        self.assertEqual(len(data_law["invariants"]), 4)

        rules_by_code = {r["rule_code"]: r for r in doc["arbiter_rule_registry"]}
        for code in DATA_RULE_CODES:
            rule = rules_by_code[code]
            self.assertEqual(rule["law_id"], "GOV-DATA-14")
            self.assertEqual(rule["outcome_type"], "veto")
            self.assertIn(rule["arbiter"], ("arbiter:ci-actions", "arbiter:task-hub"))
            self.assertIn("arbiter:ci-actions", rule["description_en"])
            self.assertIn("arbiter:task-hub", rule["description_en"])

        data03 = rules_by_code["DATA-03"]["description_en"]
        for token in (
            "HOLD: ARCHITECT_DATA_ARBITRATION_REQUIRED",
            "arbitration:architect-data-review",
            "[ARCHITECT-DATA-APPROVED: HM-2000001]",
            "hosseinqadiri",
            "head_sha",
            "APPROVED",
            "ADD COLUMN",
            "CREATE INDEX",
        ):
            self.assertIn(token, data03)

        data04 = rules_by_code["DATA-04"]["description_en"]
        self.assertIn("<!-- METARANG-DATA-IMPACT-MANIFEST -->", data04)
        for field in (
            "tables_added",
            "tables_removed_or_renamed",
            "columns_added_additive",
            "columns_dropped_or_altered",
            "central_rows_inserted_updated_deleted",
            "rollback_reversibility",
            "data_impact_digest",
        ):
            self.assertIn(field, data04)
        self.assertIn("1296860573", data04)

    def test_gov_autonomy_15_ratified_invariants(self):
        doc = json.loads(CONST_JSON.read_text(encoding="utf-8"))
        self.assertEqual(doc.get("reserved_laws", []), [])
        laws_by_id = {law["law_id"]: law for law in doc["laws"]}
        auton_law = laws_by_id["GOV-AUTONOMY-15"]
        self.assertEqual(auton_law["severity"], "CONSTITUTIONAL")
        self.assertEqual(auton_law["enforced_rule_codes"], AUTON_RULE_CODES)
        self.assertEqual(sorted(auton_law["enforcing_arbiters"]), ["arbiter:ci-actions", "arbiter:task-hub"])
        self.assertEqual(len(auton_law["invariants"]), 6)

        rules_by_code = {r["rule_code"]: r for r in doc["arbiter_rule_registry"]}
        for code in AUTON_RULE_CODES:
            rule = rules_by_code[code]
            self.assertEqual(rule["law_id"], "GOV-AUTONOMY-15")
            self.assertEqual(rule["outcome_type"], "veto")
        self.assertIn("6357994", rules_by_code["AUTON-01"]["description_en"])
        self.assertIn("64%", rules_by_code["AUTON-04"]["description_en"])
        self.assertIn("36%", rules_by_code["AUTON-04"]["description_en"])
        self.assertIn("UNANSWERED_HUMAN_REVIEW_COMMENT", rules_by_code["AUTON-06"]["description_en"])
        self.assertIn("[ARCHITECT-INFRA-COMPLETED: HM-2000001]", rules_by_code["AUTON-06"]["description_en"])

    def test_constitution_md_digest_matches_canonical_sha256(self):
        doc = json.loads(CONST_JSON.read_text(encoding="utf-8"))
        payload = json.dumps(doc, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        digest = hashlib.sha256(payload).hexdigest()
        md = CONST_MD.read_text(encoding="utf-8")
        self.assertTrue(md.startswith(f"<!-- METARANG-CONSTITUTION-REV 2.9.0 sha256:{digest[:16]} -->"))
        self.assertIn(f"**Digest SHA-256:** `{digest}`", md)
        self.assertIn("GOV-DATA-14", md)
        self.assertIn("GOV-AUTONOMY-15", md)

    def test_refactor_protocol_schema_uid_patterns_follow_b2_07(self):
        schema = json.loads(REFACTOR_SCHEMA.read_text(encoding="utf-8"))
        params = json.loads(PARAMS_JSON.read_text(encoding="utf-8"))
        b2_07 = next(p for p in params["parameters"] if p["param_id"] == "B2-07")["values"]["regex"]
        epic_pat = schema["properties"]["epic_uid"]["pattern"]
        task_pat = schema["properties"]["ordered_waves"]["items"]["properties"]["task_uid"]["pattern"]
        self.assertEqual(epic_pat, task_pat)

        valid = ("MR-AUTON-W2-GOV-DATA-14-AND-SECURITY-HARDENING", "EP-INFRA-00", "EP-README-SYNC-00", "EP-02")
        invalid = ("", "EP-", "garbage", "ep-infra-00", "MR-lowercase", "XX-INFRA-00", "EP-INFRA-00\nX", " MR-A1")
        for uid in valid:
            self.assertRegex(uid, epic_pat)
        for uid in invalid:
            self.assertIsNone(re.search(epic_pat, uid), f"{uid!r} must be rejected")
        for uid in ("EP-INFRA-00", "EP-README-SYNC-00", "EP-02"):
            self.assertRegex(uid, b2_07, "Every B2-07-conformant epic must remain valid")

    def test_ratified_domain_parameters_b2_01_to_b2_12(self):
        doc = json.loads(PARAMS_JSON.read_text(encoding="utf-8"))
        schema = json.loads(PARAMS_SCHEMA.read_text(encoding="utf-8"))
        for req_key in schema["required"]:
            self.assertIn(req_key, doc, f"Missing top-level key in ratified params: {req_key}")
        self.assertEqual(doc["organization"], "WORLD-OF-METARANG")
        self.assertEqual(doc["ratified_by"]["citizen_id"], "HM-2000001")

        params = doc["parameters"]
        ids = [p["param_id"] for p in params]
        self.assertEqual(ids, EXPECTED_BUCKET2_IDS)

        by_id = {p["param_id"]: p for p in params}
        self.assertEqual(by_id["B2-01"]["values"]["max_supply"], "2000000000")
        self.assertEqual(by_id["B2-02"]["values"]["max_supply"], "200000000")
        self.assertEqual(by_id["B2-02"]["values"]["slippage_bps_default"], 50)
        self.assertEqual(by_id["B2-03"]["values"]["had_e_tasar_tier_13_intrinsic_capacity"], 16896)
        self.assertGreaterEqual(by_id["B2-03"]["values"]["base_quorum_min_bps"], 400)
        self.assertEqual(by_id["B2-04"]["values"]["rental_days_max"], 365)
        self.assertEqual(by_id["B2-05"]["values"]["canonical_contract_count"], 11)
        self.assertEqual(by_id["B2-06"]["values"]["wad_notation"], "1e18")
        self.assertEqual(by_id["B2-07"]["values"]["regex"], "^EP-[A-Z0-9-]{2,}$")
        self.assertEqual(by_id["B2-08"]["values"]["normal_text_min_contrast_ratio"], "4.5:1")
        self.assertEqual(by_id["B2-09"]["values"]["missing_persian_keys_to_complete"], 30)
        self.assertEqual(by_id["B2-10"]["values"]["canonical_storage_crs"], "EPSG:4326")
        self.assertEqual(by_id["B2-11"]["values"]["texture_lod_tiers"], 7)
        self.assertEqual(by_id["B2-12"]["values"]["chain_id"], 42161)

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

    def test_doc_rules_aligned_to_executive_specs_docs(self):
        doc = json.loads(CONST_JSON.read_text(encoding="utf-8"))
        by_code = {r["rule_code"]: r for r in doc["arbiter_rule_registry"]}
        for code in ("DOC-01", "DOC-02", "DOC-03", "DOC-PASS"):
            self.assertEqual(
                by_code[code]["arbiter"],
                "arbiter:executive-specs-docs",
                f"{code} must align to arbiter:executive-specs-docs",
            )


if __name__ == "__main__":
    unittest.main()
