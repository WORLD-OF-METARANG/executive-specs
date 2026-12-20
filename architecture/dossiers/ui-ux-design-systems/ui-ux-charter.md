# Executive Architecture Charter — `WORLD-OF-METARANG/ui-ux` (`REPO-018`)

> **Governance Tier:** `Tier-2-Core-Domain` · **Science Branch:** `ui-ux-design-systems` · **Execution Plane:** `Web-Portal-SSR-SPA`  
> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Readiness Score:** `88%` · **Baseline SHA:** `83a0c9e74d475974c7270535ecc4d067c0ca9e25`  
> **Charter Authority:** `WORLD-OF-METARANG/executive-specs` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`)

---

## 1. Strategic Mandate & System Boundaries

`WORLD-OF-METARANG/ui-ux` (`REPO-018`, `AGPL-3.0-only`) is the canonical open-source **Design System, W3C DTCG Design Token Registry, Spatial 3D HUD Specification Archive, and DesignOps Governance Hub** serving MetaRang's 6 web frontends (`web-nextjs`, `app-reactjs`, `sso-web`, `admin-panel`, `shop-3d-web`, `faqhub-web`) and spatial clients (`world-3d-client`, VR). MetaRang's architectural UI baseline mandates **Dark Mode (`#090D16`, `colors-dark.json` `base_standard: true`) + RTL Persian (`fa-IR`, `Vazirmatn`/`IRANSansX`)** as the primary reference baseline, cleanly themed and localized to **Light Mode (`#F8FAFC`)** and **LTR locales (`en-US`, `ru-RU`, `zh-CN`, `tr-TR`, `ja-JP`)** plus **RTL Arabic (`ar-SA`)**.

### Architectural Non-Negotiables
1. **Dark Mode + RTL Persian (`fa-IR`) First-Class Baseline:** Every screen, token set, and component specification must ship Dark+RTL (`fa-IR`) as the verified reference baseline before or alongside Light Mode and LTR variants.
2. **WCAG 2.1 AA Accessibility Compliance:** All text/foreground tokens must pass `>= 4.5:1` contrast (normal text) and `>= 3.0:1` (large text/UI chrome) on both Dark (`#090D16`) and Light (`#F8FAFC`) surfaces, paired with focus-ring, reduced-motion, and ARIA specifications.
3. **Machine-Consumable Cross-Repo Token Contract:** Design tokens must compile deterministically into CSS Custom Properties (`--mr-*`), Tailwind CSS v4 `@theme` presets, and TypeScript definitions consumable by all 6 web frontends without manual copy-paste drift.
4. **Enforced DesignOps Automation & Zero-Override CI:** `pr-guard.yml` and `issue-scaffold.yml` must actually exist and run in `.github/workflows/` with 40-char SHA pinned actions and sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`).

---

## 2. Ground-Truth Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Baseline Measurement | Target Enterprise SLA | Status |
| :--- | :--- | :--- | :---: |
| **Dark + RTL (`fa-IR`) Baseline** | **`0/119` (`0%`)** visual assets in `dark/rtl/fa` (`119/119` in `light/ltr/en`) | `100%` Dark+RTL primary baseline parity across all products | **Critical Inversion** |
| **DesignOps Gatekeepers** | `pr-guard.yml` & `issue-scaffold.yml` **MISSING** from `.github/workflows/` | Active SHA-40 pinned DesignOps workflows protecting `main` | **Critical Gap** |
| **WCAG 2.1 AA Contrast** | `dark.deep_purple` `1.77:1`; `light.sky` `2.65:1`; 3 light brand colors `< 4.5:1` | `100%` WCAG 2.1 AA pass verified by automated CI test | **Remediation Required** |
| **Cross-Repo Token Package** | `0` `package.json`, `0` CSS/Tailwind exports, `0` automated tests | Published `@world-of-metarang/ui-tokens` consumed by all 6 web repos | **Build Pipeline Needed** |
| **Audit Readiness Score** | **`88%`** (`AUDIT-v2026.12.19-R3`) | `>= 95%` Enterprise Tier Target | Remediation Required |

---

## 3. Executive Remediation Directives

1. **Directive P0 (`MR-UI-01`):** Implement SHA-40 pinned `.github/workflows/pr-guard.yml` and `issue-scaffold.yml`, delete orphaned `scaffold_result.json`, fix `metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`), and fix `.github/CODEOWNERS:11`.
2. **Directive P0 (`MR-UI-02`):** Ship `@world-of-metarang/ui-tokens` (Style Dictionary -> CSS Custom Properties with Dark+RTL default, Tailwind v4 `@theme` preset, TS types) for `web-nextjs`, `app-reactjs`, `sso-web`, `admin-panel`, `shop-3d-web`, and `faqhub-web`.
3. **Directive P1 (`MR-UI-03`):** Fix all WCAG 2.1 AA contrast failures in `colors-dark.json` and `colors-light.json`, add semantic status/focus/spacing/radius/elevation tokens, add `ja-JP` (`Noto Sans JP`) typography, and add automated contrast & DTCG tests.
4. **Directive P1 (`MR-UI-04`):** Deliver missing Dark+RTL (`fa-IR`) baseline assets for 3D HUD screens, populate `01-external-index/` and `02-internal-index/`, fill empty spec sections in the `48` scaffolded READMEs, and replace all legacy `@iranpsc` references.
5. **Directive P2 (`MR-UI-05`):** Stand up Storybook 8 + Playwright RTL/Dark/axe-core visual regression testing, configure `.gitattributes` (`* text=auto eol=lf` + raster LFS / WebP pipeline), add `SECURITY.md` & `metarang.dna.json`, and fix `7` misspelled filenames via `-v2` versioning.

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/ui-ux` (`REPO-018`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/ui-ux`** (`REPO-018`) مرجع رسمی **سیستم دیزاین، توکن‌های W3C DTCG و حاکمیت DesignOps** در **متاورس رنگ (متارنگ)** برای ۶ وب‌اپلیکیشن اصلی (`web-nextjs`, `app-reactjs`, `sso-web`, `admin-panel`, `shop-3d-web`, `faqhub-web`) و محیط‌های سه‌بعدی است. خط مبنای رسمی این مخزن **حالت تاریک (`Dark Mode`) + راست‌به‌چپ فارسی (`fa-IR`)** و سپس تعمیم تمیز به حالت روشن و زبان‌های LTR است؛ اما در ممیزی فعلی `0/119` دارایی در `dark/rtl/fa` ثبت شده و هر دو ورک‌فلو `pr-guard.yml` و `issue-scaffold.yml` غایب هستند.

### فرامین اولویت‌دار معماری سازمانی
- **فرمان P0 (`MR-UI-01`):** پیاده‌سازی امن `pr-guard.yml` و `issue-scaffold.yml`، حذف `scaffold_result.json` و اصلاح `metarang-core.yml` و `.github/CODEOWNERS:11`.
- **فرمان P0 (`MR-UI-02`):** انتشار بسته `@world-of-metarang/ui-tokens` (متغیرهای CSS، پریست Tailwind v4 و تایپ‌های TS) برای مصرف یکپارچه ۶ مخزن وب.
- **فرمان P1 (`MR-UI-03`):** رفع نقض‌های کنتراست WCAG 2.1 AA، تکمیل توکن‌های دسترسی‌پذیری و افزودن فونت `ja-JP` با تست خودکار.
- **فرمان P1 (`MR-UI-04`):** تحویل دارایی‌های خط مبنای `Dark + RTL (fa-IR)`، تکمیل ایندکس خارجی/داخلی و جایگزینی ارجاعات `@iranpsc`.
- **فرمان P2 (`MR-UI-05`):** راه‌اندازی Storybook 8 + Playwright RTL/axe-core و بهینه‌سازی `13.07 MB` تصاویر خام با WebP/Git LFS.

</div>
