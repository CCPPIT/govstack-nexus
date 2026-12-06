# سجل قرارات بيانات الاختبار والمحاكاة — ADR Register

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل القرارات (D-111319 — §23) |
| **معرف الوثيقة** | MVB-PH11.1.13-D-111319 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## الغرض

تسجيل قرارات بيانات الاختبار والخدمات المحاكية (§23) — السبعة عشر بحالة §23 الحرفية (Proposed) — و**"لا يعتبر أي ADR معتمداً قبل مراجعته والموافقة عليه"** — **النقطة الفارقة الثالثة على التوالي: سلسلة §23 السباعية-العشرية ADR-111301..111317 حرة بلا إزاحة**.

## النطاق

القرارات السبعة عشر · التمايز الرقمي · الخريطة.

## التفاصيل التقنية

### 1) سلسلة القرارات (§23 — كما أُعلنت حرفياً — بلا إزاحة)

| §23 المعلن | المسجل | القرار | الوثيقة |
|---|---|---|---|
| ADR-111301 | **ADR-111301** | Test Data Architecture | D-111301 |
| ADR-111302 | **ADR-111302** | Synthetic Data Generation | D-111302 |
| ADR-111303 | **ADR-111303** | Factory and Fixture Strategy | D-111303 |
| ADR-111304 | **ADR-111304** | Database Seeding Policy | D-111304 |
| ADR-111305 | **ADR-111305** | Scenario-Based Test Data | D-111305 |
| ADR-111306 | **ADR-111306** | Mock API Platform | D-111307 |
| ADR-111307 | **ADR-111307** | GovStack Simulator Architecture | D-111308 |
| ADR-111308 | **ADR-111308** | Identity Simulation | D-111309 |
| ADR-111309 | **ADR-111309** | Payment Simulation | D-111310 |
| ADR-111310 | **ADR-111310** | Messaging Simulation | D-111311 |
| ADR-111311 | **ADR-111311** | Webhook Simulation | D-111312 |
| ADR-111312 | **ADR-111312** | Object Storage Simulation | D-111313 |
| ADR-111313 | **ADR-111313** | Local Integration Profiles | D-111314 |
| ADR-111314 | **ADR-111314** | Docker Compose Strategy | D-111314 |
| ADR-111315 | **ADR-111315** | Test Data Retention | D-111316 |
| ADR-111316 | **ADR-111316** | Integration Observability | D-111317 |
| ADR-111317 | **ADR-111317** | Mock-to-Sandbox Transition | D-111306 |

### 2) التمايز الرقمي الموثق (الدرس المستدام — ثالثة متتالية)

السلسلة **111301..111317 حرة تماماً** — أعلى مسجل سلفي رقمياً (111216 < 111301) ولا تماس مع الخمسيات (11110..11115 · 11121..11129 · **11130..11136 سلسلة المحطة الأمنية** · 11186..11225 — قيم أقل بمرتبتين) ولا مع 111101..111114 ولا 111201..111216 — ولا ملفاتها موجودة (فحص آلي قبل التأليف) — **حالة §23 الحرفية: PROPOSED ×17**.

### 3) القالب الموحد والملفات

القالب الأحد عشر (Context · Problem · Decision Drivers · Options · Proposed Decision · Consequences · Risks · Security Impact · Operational Impact · Testing Impact · Approval Status) — الملفات بdocs/decisions/: ADR-111301-test-data-architecture · 111302-synthetic-data-generation · 111303-factory-fixture-strategy · 111304-database-seeding-policy · 111305-scenario-based-test-data · 111306-mock-api-platform · 111307-govstack-simulator-architecture · 111308-identity-simulation · 111309-payment-simulation · 111310-messaging-simulation · 111311-webhook-simulation · 111312-object-storage-simulation · 111313-local-integration-profiles · 111314-docker-compose-strategy · 111315-test-data-retention · 111316-integration-observability · 111317-mock-to-sandbox-transition.

## الاعتماديات

[phase-readiness-report.md](phase-readiness-report.md) — D-111320 · [../../../../architecture/repository/repository-decisions.md](../../../../architecture/repository/repository-decisions.md) — C-44/D-57 · سجل 11.1.12 (السلف).

## معايير القبول

AC-20 (توثيق ADRs) — السلسلة السبعة عشر بلا إزاحة والتمايز الموثق.

## المراجع

- [../adr-register.md](../adr-register.md) — سجل 11.1.12 (السلف) · [../tool-evaluation-report.md](../tool-evaluation-report.md) — سجل 11.1.12 · [integration-diagnostics-specification.md](integration-diagnostics-specification.md) — D-111317.
