# سجل قرارات جودة الكود — Code Quality ADR Register

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل القرارات (CQ-013 — الخرج D-111113 · §16) |
| **معرف الوثيقة** | MVB-PH11.1.11-CQ-013 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## الغرض

تسجيل قرارات جودة الكود (§16) — الأربعة عشر بحالة §16 الحرفية (PROPOSED) — و**"لا يعتبر أي ADR معتمداً قبل مراجعته والموافقة عليه"** — بنقطة فارقة: **سلسلة §16 الستّية ADR-111101..111114 حرة تماماً بلا إزاحة** — أول سلسلة معرفات § لا تتصادم مع المسجل.

## النطاق

القرارات الأربعة عشر · التمايز عن الخماسية السلفية · الخريطة.

## التفاصيل التقنية

### 1) سلسلة القرارات (§16 — كما أُعلنت حرفياً — بلا إزاحة)

| §16 المعلن | المسجل | القرار | الوثيقة |
|---|---|---|---|
| ADR-111101 | **ADR-111101** | Unified Code Quality Architecture | CQ-001 |
| ADR-111102 | **ADR-111102** | ESLint Configuration Strategy | CQ-004 |
| ADR-111103 | **ADR-111103** | Prettier Formatting Policy | CQ-004 |
| ADR-111104 | **ADR-111104** | TypeScript Strictness Policy | CQ-005 |
| ADR-111105 | **ADR-111105** | Ruff Configuration Strategy | CQ-004 |
| ADR-111106 | **ADR-111106** | Python Type Checker Selection | CQ-005 |
| ADR-111107 | **ADR-111107** | SAST Tool Selection | CQ-006 |
| ADR-111108 | **ADR-111108** | Secret Scanning Strategy | CQ-006 |
| ADR-111109 | **ADR-111109** | Complexity Analysis Policy | CQ-007 |
| ADR-111110 | **ADR-111110** | Pre-commit Strategy | CQ-011 |
| ADR-111111 | **ADR-111111** | CI Quality Gates | CQ-008 |
| ADR-111112 | **ADR-111112** | Code Review Governance | CQ-009 |
| ADR-111113 | **ADR-111113** | Test Coverage Policy | CQ-010 |
| ADR-111114 | **ADR-111114** | Quality Reporting Strategy | CQ-012 |

### 2) التمايز الرقمي الموثق (الدرس المستفاد)

السلسلة الستّية (111101..111114 — ستة أرقام) **لا تتعارض** مع أي سلسلة مسجلة — ولا مع سلسلة الأقدمية **الخماسية ADR-11110..11115** (المراحل السلفية القديمة — خمسة أرقام: local-service-dependencies · api-development-strategy · environment-isolation-strategy · development-security-baseline · developer-workflow · development-documentation — وسلف ADR-1111-testing-environment) — فالتمايز فعلي بالطول الرقمي والقيمة (11110 ≠ 111101) — والخماسية السلفية لم تتمس — وسلاسل السلف الأربع (11181..11185 · 11186..11197 · 11198..11210 · 11211..11225) سليمة.

### 3) القالب الموحد (§16 — بالقائمة)

Context · Problem · Options · Decision · Consequences · Security Impact · Operational Impact · Approval Status — والسلسلة تمد القالب بالطبقات المعمولة (Decision Drivers · Risks · Testing Impact — الأحد عشر) — و**"جميع القرارات في هذه المرحلة PROPOSED"** — حالة §16 الحرفية: **PROPOSED ×14**.

### 4) الملفات المسجلة

docs/decisions/: ADR-111101-unified-code-quality-architecture · ADR-111102-eslint-configuration-strategy · ADR-111103-prettier-formatting-policy · ADR-111104-typescript-strictness-policy · ADR-111105-ruff-configuration-strategy · ADR-111106-python-type-checker-selection · ADR-111107-sast-tool-selection · ADR-111108-secret-scanning-strategy · ADR-111109-complexity-analysis-policy · ADR-111110-pre-commit-strategy · ADR-111111-ci-quality-gates · ADR-111112-code-review-governance · ADR-111113-test-coverage-policy · ADR-111114-quality-reporting-strategy.

## الاعتماديات

[phase-readiness-report.md](phase-readiness-report.md) — CQ-014 · [../architecture/repository/repository-decisions.md](../../../architecture/repository/repository-decisions.md) — C-42/D-55.

## معايير القبول

AC-18 (توثيق ADRs) — السلسلة الأربعة عشر بلا إزاحة والتمايز الموثق.

## المراجع

- [../dependencies/dependency-governance-adr-register.md](../dependencies/dependency-governance-adr-register.md) — سجل 11.1.10 (السلف) · [../configuration/configuration-readiness-report.md](../configuration/configuration-readiness-report.md) — سجل 11.1.9.
