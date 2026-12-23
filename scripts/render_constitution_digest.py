#!/usr/bin/env python3
"""Render & validate WORLD-OF-METARANG Living Governance Constitution digest (constitution/CONSTITUTION.md)."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONSTITUTION_JSON = ROOT / "constitution" / "governance-constitution.json"
CONSTITUTION_SCHEMA = ROOT / "constitution" / "governance-constitution.schema.json"
CONSTITUTION_MD = ROOT / "constitution" / "CONSTITUTION.md"


def canonical_sha256(data: dict) -> str:
    payload = json.dumps(data, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def render_digest(doc: dict) -> str:
    digest_sha = canonical_sha256(doc)
    laws = doc.get("laws") or []
    rules = doc.get("arbiter_rule_registry") or []
    pf = doc.get("preflight_contract") or {}
    cp = ", ".join(f"`{r}`" for r in (doc.get("control_plane_repos") or []))

    first_law = laws[0]["law_id"] if laws else "GOV-ISSUE-01"
    last_law = laws[-1]["law_id"] if laws else "GOV-STAGE-11"
    lines: list[str] = [
        f"<!-- METARANG-CONSTITUTION-REV {doc['constitution_version']} sha256:{digest_sha[:16]} -->",
        "# WORLD-OF-METARANG — Living Governance Constitution (قانون اساسی زنده حاکمیتی)",
        "",
        f"> **Version:** `v{doc['constitution_version']}` · **Effective:** `{doc['effective_date_utc']}` · **Canonical JSON:** [`constitution/governance-constitution.json`](./governance-constitution.json) · **Digest SHA-256:** `{digest_sha}`",
        "> **Dynamic Repository Resolution:** Always resolve active repositories dynamically from [`WORLD-OF-METARANG/task-hub/schema/repo-registry.json`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/schema/repo-registry.json) — never hardcode repository counts.",
        "",
        "---",
        "",
        "## 1. Autonomous Agent Preflight Bootloader (دستورالعمل خودکاشف پیش‌پرواز)",
        "",
        "Before designing, editing, or opening Pull Requests in any `WORLD-OF-METARANG` repository, AI agents and engineers MUST load live governance context directly from the repositories:",
        "",
        "```bash",
        pf.get("cli_command", "python3 task-hub/scripts/metarang_preflight.py --repos <slug1,slug2>"),
        "```",
        "",
        f"- **Edge MCP Tool:** `{pf.get('mcp_tool', 'metarang_get_live_governance_context')}` on `{pf.get('mcp_endpoint', 'https://mcp.metarang.com/mcp/dev')}`",
        f"- **Control-Plane Repositories:** {cp}",
        "",
        "<div dir=\"rtl\">",
        "",
        "پیش از هرگونه طراحی، ویرایش کد یا ثبت Pull Request در هر مخزن سازمان `WORLD-OF-METARANG`، اجرای دستور پیش‌پرواز `metarang_preflight.py` یا فراخوانی ابزار MCP زنده `metarang_get_live_governance_context` الزامی است تا تمامی قوانین فعال، قراردادهای بالادستی/پایین‌دستی، وضعیت صف `TH-04`، پرونده‌های باز جرم‌شناسی و الگوریتم‌های ثبت‌شده در `core-algorithms` به‌صورت زنده استخراج شوند.",
        "",
        "</div>",
        "",
        "---",
        "",
        f"## 2. Constitutional Laws (`{first_law}` .. `{last_law}`)",
        "",
        "| Law ID | Severity | Plane | Arbiters | Rule Codes | Summary (EN / FA) |",
        "| :--- | :---: | :--- | :--- | :--- | :--- |",
    ]

    for law in laws:
        arbiters = ", ".join(f"`{a}`" for a in law["enforcing_arbiters"])
        rcodes = ", ".join(f"`{c}`" for c in law["enforced_rule_codes"])
        lines.append(
            f"| **`{law['law_id']}`** | `{law['severity']}` | `{law['enforcement_plane']}` | {arbiters} | {rcodes} | **{law['title_en']}** — {law['title_fa']} |"
        )

    lines.append("")
    for law in laws:
        lines.extend([
            f"### `{law['law_id']}` — {law['title_en']}",
            f"<div dir=\"rtl\"><strong>{law['title_fa']}</strong> — {law['summary_fa']}</div>",
            "",
            f"- **English:** {law['summary_en']}",
            f"- **Enforcing Arbiters:** {', '.join(f'`{a}`' for a in law['enforcing_arbiters'])}",
            f"- **Rule Codes:** {', '.join(f'`{c}`' for c in law['enforced_rule_codes'])}",
            "- **Invariants:**",
        ])
        for inv in law["invariants"]:
            lines.append(f"  - {inv}")
        lines.append("")

    lines.extend([
        "---",
        "",
        "## 3. Authoritative Arbiter Rule Registry (جدول قطعی کدهای داوری)",
        "",
        "| Rule Code | Law ID | Arbiter | Outcome | Description (EN) | شرح (فارسی) |",
        "| :--- | :--- | :--- | :---: | :--- | :--- |",
    ])
    for rule in rules:
        lines.append(
            f"| `{rule['rule_code']}` | `{rule['law_id']}` | `{rule['arbiter']}` | `{rule['outcome_type']}` | {rule['description_en']} | {rule['description_fa']} |"
        )
    lines.append("")
    reserved = doc.get("reserved_laws") or []
    if reserved:
        lines.extend([
            "---",
            "",
            "## 4. Reserved Law Slots — NOT Ratified (جایگاه‌های رزروشده قانون — تصویب‌نشده)",
            "",
            "| Law ID | Status | Target Wave | Reserved By | Note (EN) | توضیح (فارسی) |",
            "| :--- | :---: | :--- | :--- | :--- | :--- |",
        ])
        for slot in reserved:
            lines.append(
                f"| `{slot['law_id']}` | `{slot['status']}` | {slot['target_wave']} | `{slot['reserved_by_task_uid']}` | {slot['note_en']} | {slot['note_fa']} |"
            )
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Render or check constitution/CONSTITUTION.md from governance-constitution.json")
    parser.add_argument("--check", action="store_true", help="Fail if CONSTITUTION.md is out of sync with governance-constitution.json")
    args = parser.parse_args()

    doc = json.loads(CONSTITUTION_JSON.read_text(encoding="utf-8"))
    rendered = render_digest(doc)

    if args.check:
        if not CONSTITUTION_MD.is_file():
            print("::error::constitution/CONSTITUTION.md is missing.", file=sys.stderr)
            return 1
        current = CONSTITUTION_MD.read_text(encoding="utf-8")
        if current != rendered:
            print("::error::constitution/CONSTITUTION.md is out of sync with governance-constitution.json. Run scripts/render_constitution_digest.py.", file=sys.stderr)
            return 1
        print(f"[CONSTITUTION-OK] CONSTITUTION.md matches governance-constitution.json ({len(doc['laws'])} laws, {len(doc['arbiter_rule_registry'])} arbiter rules).")
        return 0

    CONSTITUTION_MD.write_text(rendered, encoding="utf-8", newline="\n")
    print(f"[CONSTITUTION-RENDERED] Wrote {CONSTITUTION_MD} ({len(doc['laws'])} laws, {len(doc['arbiter_rule_registry'])} arbiter rules).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
