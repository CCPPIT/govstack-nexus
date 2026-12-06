# معمارية CI Pipeline — CI Pipeline Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية CI (D-111408 — §11 و§20) |
| **معرف الوثيقة** | MVB-PH11.1.14-D-111408 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## الغرض

توثيق معمارية مسار CI للاختبارات (§11) وحوكمة الحماية (§20) — **والحرفية الحاكمة: "لا يُعتبر GitHub Actions معتمداً حتى مراجعة منصة الاستضافة الفعلية وقرار المشروع"** — بجرد فعلي.

## النطاق

تقييم المنصة · المراحل الأربع عشرة · مسار PR الثماني · الحوكمة.

## التفاصيل التقنية

### 1) تقييم المنصة (§11.1 — العشرة)

GitHub Actions **مرشحة حصراً** وفق: Repository Hosting Compatibility · Workflow Capabilities · Windows Compatibility · Linux Runner Support · Secrets Management · Artifact Management · Caching · Concurrency · Security Permissions · Cost and Usage Limits — **والجسد الحي: ci.yml هو الوحيد بالجرد** (GitHub Actions فعلياً بالبنية — بلا اعتماد جديد بقرار ADR-111407 — و§26: إنشاء Workflows محظور).

### 2) مراحل الـPipeline (§11.3 — الربع عشر بأولوياتها)

01 Checkout & Environment (Must) · 02 Dependency & Lockfile Validation (Must) · 03 Formatting (Must) · 04 Linting (Must) · 05 Type Checking (Must) · 06 Frontend Unit Tests (Must) · 07 Backend Unit Tests (Must) · 08 API Contract Tests (Must) · 09 Integration Tests (Must) · **10 E2E Critical Journeys (Should)** · 11 Security Scanning (Must) · 12 Coverage Reporting (Must) · 13 Quality Gate Evaluation (Must) · **14 Artifact Publishing (Conditional)** — **والجسد الحي**: 01..07 نمطاً منفذة جزئياً فعلاً (checkout · install frozen · format:check · lint · typecheck · pytest tests/unit · pnpm test — ci.yml الحي) والبقية (08..14) بأدواتها المعتمدة مستقبلاً (§26).

### 3) مسار PR (§11.4 — الثماني) والحرفية الحاكمة

صحة التغييرات · لا Linting مانع · نجاح Type Checking · نجاح الاختبارات المطلوبة · توافق Contracts · اجتياز أمن المستودع · **"عدم وجود أسرار مكشوفة"** · استيفاء Quality Gates — **والحرفية الحاكمة: "لا يجوز دمج التغيير إذا فشل أحد الشروط الإلزامية، باستثناء استثناء رسمي موثق ومصرح به وفق Governance Policy"**.

### 4) حوكمة الحماية (§20) والسياسة المقترحة

Required Status Checks · Required PR Reviews · Protected Main Branch · Merge Restrictions · Test Failure Handling · Security Gate Exceptions · Release Validation · Audit Trail — وسياسة الدمج المقترحة (PR → Required CI Checks → Quality Gate → Failure→Block / Review → Merge Eligibility → Authorized Merge) — **والحرفية: "هذه السياسة مقترحة، ويجب اعتمادها من مسؤول المشروع قبل تطبيقها على المستودع"** — وBranch Protection تفعيلها محظور (§26: تفعيل Branch Protection وتعديل Settings محظوران).

## الاعتماديات

[ci-testing-pipeline-specification.md](../ci-testing-pipeline-specification.md) — D-111212 السلفي · [quality-gates-policy.md](quality-gates-policy.md) — D-111409 · [../../../../../.github/workflows/ci.yml](../../../../../.github/workflows/ci.yml) — الحي · قرار ADR-111407/111408.

## معايير القبول

AC-09 (توثيق CI Pipeline Architecture) — العشرة والأربع عشرة والثماني بالحرفية.

## المراجع

- [ci-security.md](ci-security.md) — D-111414 · [acceptance-report.md](acceptance-report.md) — §27 · قرار ADR-111407/111408.
