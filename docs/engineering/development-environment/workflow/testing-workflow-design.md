# تصميم سير عمل الاختبار — Testing Workflow Design

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سير الاختبار (LDW-007 — الخرج LDW-D07 · §10 و§11) |
| **معرف الوثيقة** | MVB-PH11.1.8-LDW-007 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## الغرض

توثيق دورة التطوير اليومية (§10) وتكامل الاختبارات (§11) — بالحرفية: **"يجب أن تكون الاختبارات جزءاً من Development Workflow، وليس نشاطاً منفصلاً"** و**"يجب عدم تشغيل جميع الاختبارات الثقيلة في كل تعديل صغير دون مراعاة سرعة دورة التطوير"** — بجسد اختبار قائم.

## النطاق

الدورة اليومية · المسؤوليات · فئات الاختبار الثمانية · التسلسل.

## التفاصيل التقنية

### 1) دورة التطوير اليومية (§10.1 — الإحدى عشرة حرفياً)

Start Work → Pull Latest Changes → Validate Environment → Start Required Services → Verify Health → Develop Feature → Run Tests → Run Quality Checks → Review Changes → Commit Changes → Stop or Keep Environment Running.

### 2) المسؤوليات (§10.2 — الثمانية)

Feature Development (Developer) · Code Formatting (**Automated Tooling** — prettier/ruff format القائمان) · Type Checking (Quality Pipeline — tsc) · Unit Testing (Developer / CI — pytest tests/unit) · Integration Testing (Developer / CI) · Security Validation (Security Controls) · Code Review (Reviewer) · Merge Approval (Authorized Reviewer).

### 3) فئات الاختبار (§11.1 — الثمانية) مقابل الجسد

| Test Type | Scope | الجسد |
|---|---|---|
| Frontend Unit Tests | React Components and Utilities | vitest (7/9/6) — وtests/{contract,integration,functional} declared-empty |
| Backend Unit Tests | Domain and Application Logic | **22 حية** (:memory: — العزل الحاسم) |
| API Tests | REST Endpoints | ضمن الوحدة — التوسع بقرار |
| Integration Tests | Database and Service Integration | **بلا حاويات** (الفصل الحاسم — :memory:+EAGER) — أي حاويات بقرار مستقل |
| Contract Tests | API Compatibility | api-v1.yaml + packages/api-contracts |
| End-to-End Tests | Complete User Journeys | مستقبلية — بقرار |
| Smoke Tests | Basic Application Availability | /api/health/ + turbo build |

### 4) تسلسل الاختبار (§11.2 — الثماني)

Code Changes → Formatting → Linting → Type Checking → Unit Tests → Integration Tests → API Contract Tests → E2E Tests → Test Report — والحرفية الحاكمة (السرعة قبل الشمول) — والجسد: Makefile (lint → typecheck → test) + format:check (بوابة CI — AC-08 حرفياً) — وCI (Quality → Unit) يطبق أول المراحل — والبقية بقرارات.

## الاعتماديات

[developer-command-architecture.md](developer-command-architecture.md) · [../backend/testing-specification.md](../backend/testing-specification.md) — BE-014 · [../database/testing-specification.md](../database/testing-specification.md) — DBE-014 · قرار ADR-11191.

## معايير القبول

AC-07 (تحديد Testing Workflow) — الدورة والفئات والتسلسل بالحرفيتين.

## المراجع

- [../../../../Makefile](../../../../Makefile) — الجسد · [environment-separation.md](../containers/environment-separation.md) — CON-011.
