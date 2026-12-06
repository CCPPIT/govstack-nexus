# مواصفة CI للاختبارات — CI Testing Pipeline Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | CI للاختبارات (D-111212 — §17) |
| **معرف الوثيقة** | MVB-PH11.1.12-D-111212 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## الغرض

توثيق معمارية CI للاختبارات (§17) — باستراتيجية التنفيذ الثلاثية — بالحرفية: **"هذه سياسة مقترحة قابلة للتعديل حسب زمن التنفيذ وتكلفة CI"** — بجرد فعلي للخط الحي.

## النطاق

مسار PR · الاستراتيجية الثلاثية · التوازي · الجسد.

## التفاصيل التقنية

### 1) مسار PR للاختبارات (§17.1 — العشري)

Pull Request → Code Quality Checks → Unit Tests → Component Tests → Backend Integration Tests → API Contract Tests → Security Checks → Build Validation → Selected E2E Tests → Required Checks Passed? → (Yes) Ready for Review / (No) Block Merge — والجسد الحي المنفذ: Code Quality (ruff · ruff format --check · lint) + Unit Tests (**"python -m pytest tests/unit -q" حرفياً** + **"pnpm test" عبر turbo — vitest**) + Block on Failure (نمط ci.yml الحي) — والبقية (Component · Integration · Contract · Security · Build · E2E) بقرارات أدواتها — وQG-04 حي (سلف CQ-008).

### 2) استراتيجية التنفيذ (§17.2 — الثلاثية بالحرفية)

| Test Type | Local | Pull Request CI | Scheduled CI |
|---|---|---|---|
| Unit | Yes | Yes | Yes |
| Component | Yes | Yes | Yes |
| Integration | Yes | Selected | Yes |
| API Contract | Yes | Yes | Yes |
| E2E | Selected | Critical journeys | Broader suite |
| Security | Selected | Yes | Full scheduled checks |
| Performance | Optional | Smoke tests if justified | Dedicated runs |
| Mutation | Optional | Usually not every PR | Scheduled/targeted |

— والحرفية: **"هذه سياسة مقترحة قابلة للتعديل حسب زمن التنفيذ وتكلفة CI"** — والجسد الحي: Unit منفذ Local+PR فعلاً (pytest + vitest) — وScheduled CI غير موجود (بقرار ADR-111212 — §27: تشغيل CI Pipelines محظور — وCON-014 سلفاً لا خطوط جديدة).

### 3) التوازي (§17.3)

Test Sharding · Parallel Workers · Database Isolation per Worker · CI Resource Limits · Shared Service Contention — والحرفية: **"لا يجوز تشغيل اختبارات متوازية على قاعدة بيانات مشتركة دون ضمان عزل البيانات والمعاملات"** — والجسد: تسلسلي حي (:memory: — عزل مطلق) — والتوازي بقرار ADR-111210/111212 (توزيع docs + tests مستقبلياً نمط Turbo).

### 4) الحدود الحية

ci.yml كما هو بلا تعديل (§27) — والامتداد (Scheduled · Integration بالCI · Contract tests) بقرار معتمد بعد البوابة — والقفل frozen يضمن إعادة الإنتاج (سلف DEP-006) — وبلا أسرار بالLogs (CQ-008 سلفاً).

## الاعتماديات

[ci-quality-gates../quality/ci-quality-gates-specification.md](../quality/ci-quality-gates-specification.md) — CQ-008 السلفي · [../dependencies/ci-dependency-quality-gates.md](../dependencies/ci-dependency-quality-gates.md) — DEP-015 · [../containers/ci-integration-proposal.md](../containers/ci-integration-proposal.md) — CON-014 · قرار ADR-111212.

## معايير القبول

AC-16 (تحديد CI Test Execution Strategy) — الثلاثية والجسد الحي والحرفية.

## المراجع

- [../../../../.github/workflows/ci.yml](../../../../.github/workflows/ci.yml) — الخط الحي · [phase-readiness-report.md](phase-readiness-report.md) — Long CI Execution (§26) · قرار ADR-111212.
