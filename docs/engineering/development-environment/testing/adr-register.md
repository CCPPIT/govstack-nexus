# سجل قرارات الاختبارات — ADR Register

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل القرارات (D-111216 — §23) |
| **معرف الوثيقة** | MVB-PH11.1.12-D-111216 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## الغرض

تسجيل قرارات الاختبارات (§23) — الستة عشر بحالة §23 الحرفية (Proposed) — و**"لا يعتبر أي ADR معتمداً قبل مراجعته والموافقة عليه"** (نمط §16 سلف CQ-013) — بنقطة فارقة ثانية: **سلسلة §23 الستّية ADR-111201..111216 حرة بلا إزاحة**.

## النطاق

القرارات الستة عشر · التمايز الرقمي · الخريطة.

## التفاصيل التقنية

### 1) سلسلة القرارات (§23 — كما أُعلنت حرفياً — بلا إزاحة)

| §23 المعلن | المسجل | القرار | الوثيقة |
|---|---|---|---|
| ADR-111201 | **ADR-111201** | Testing Architecture Strategy | D-111201 |
| ADR-111202 | **ADR-111202** | Frontend Test Runner | D-111203 |
| ADR-111203 | **ADR-111203** | Component Testing Strategy | D-111203 |
| ADR-111204 | **ADR-111204** | E2E Framework Selection | D-111210 |
| ADR-111205 | **ADR-111205** | Backend Test Runner | D-111204 |
| ADR-111206 | **ADR-111206** | Test Database Strategy | D-111205 |
| ADR-111207 | **ADR-111207** | Test Data Management | D-111207 |
| ADR-111208 | **ADR-111208** | API Contract Testing | D-111206 |
| ADR-111209 | **ADR-111209** | External Service Mocking | D-111204 |
| ADR-111210 | **ADR-111210** | Test Isolation Strategy | D-111208 |
| ADR-111211 | **ADR-111211** | Coverage Policy | D-111202 |
| ADR-111212 | **ADR-111212** | CI Test Execution Strategy | D-111212 |
| ADR-111213 | **ADR-111213** | Performance Testing Strategy | D-111211 |
| ADR-111214 | **ADR-111214** | Accessibility Testing Strategy | D-111210 |
| ADR-111215 | **ADR-111215** | Flaky Test Governance | D-111214 |
| ADR-111216 | **ADR-111216** | Test Reporting Architecture | D-111213 |

### 2) التمايز الرقمي الموثق (الدرس المستدام)

السلسلة الستّية (111201..111216) **لا تتعارض** مع أي مسجل — ولا مع سلسلة الأقدمية **الخماسية الممتدة ADR-11121..11129** (المرحلة 11.1.1 — workstation: operating-system · windows · wsl2 · hardware · vscode ×2 · powershell · git · frontend-toolchain) ولا الخماسية ADR-11110..11115 ولا سلسلة الستّية السلفية ADR-111101..111114 — التمايز فعلي بالطول الرقمي والقيمة (11121 ≠ 111201 ≠ 111210) — والسلاسل الست السلفية (1111 · 11110..11115 · 11121..11129 · 11181..11225) لم تتمس — **حالة §23 الحرفية: PROPOSED ×16**.

### 3) القالب الموحد

Context · Problem · Options · Decision · Consequences · Security Impact · Operational Impact · Approval Status — والسلسلة تمد القالب بالطبقات المعمولة (Decision Drivers · Risks · Testing Impact — الأحد عشر).

### 4) الملفات المسجلة

docs/decisions/: ADR-111201-testing-architecture-strategy · ADR-111202-frontend-test-runner · ADR-111203-component-testing-strategy · ADR-111204-e2e-framework-selection · ADR-111205-backend-test-runner · ADR-111206-test-database-strategy · ADR-111207-test-data-management · ADR-111208-api-contract-testing · ADR-111209-external-service-mocking · ADR-111210-test-isolation-strategy · ADR-111211-coverage-policy · ADR-111212-ci-test-execution-strategy · ADR-111213-performance-testing-strategy · ADR-111214-accessibility-testing-strategy · ADR-111215-flaky-test-governance · ADR-111216-test-reporting-architecture.

## الاعتماديات

[phase-readiness-report.md](phase-readiness-report.md) — D-111217 · [../architecture/repository/repository-decisions.md](../../../architecture/repository/repository-decisions.md) — C-43/D-56.

## معايير القبول

AC-21 (توثيق ADRs) — السلسلة الستة عشر بلا إزاحة والتمايز الموثق.

## المراجع

- [../quality/adr-register.md](../quality/adr-register.md) — سجل 11.1.11 (السلف) · [../dependencies/dependency-governance-adr-register.md](../dependencies/dependency-governance-adr-register.md) — سجل 11.1.10.
