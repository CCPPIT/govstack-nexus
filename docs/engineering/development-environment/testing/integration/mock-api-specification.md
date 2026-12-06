# مواصفة Mock APIs — Mock API Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة Mock APIs (D-111307 — §9) |
| **معرف الوثيقة** | MVB-PH11.1.13-D-111307 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## الغرض

توثيق قدرات بيئة Mock APIs (§9) — القدرات العشر والأدوات السبع والحالات العشر — بجرد فعلي.

## النطاق

القدرات العشر · الأدوات المرشحة · سيناريوهات الاستجابة.

## التفاصيل التقنية

### 1) القدرات المطلوبة (§9.1 — العشر)

Request Matching · Response Templates · Dynamic Responses · Error Simulation · Timeout Simulation · Authentication Simulation · Rate Limit Simulation · Webhook Simulation · Request Logging · Scenario Switching.

### 2) الأدوات المرشحة (§9.2 — السبعة)

WireMock (HTTP API Mocking) · MockServer (API Simulation) · Prism (OpenAPI-Based Mocking) · MSW (Frontend API Mocking) · pytest-mock (Python Test Mocking) · respx (HTTPX Request Mocking) · responses (Python Requests Mocking) — والحرفية الحاكمة: **"يجب اختيار الأدوات وفق طبيعة التكامل، وعدم استخدام Mock Server منفصل لكل خدمة دون مبرر"** — والتفصيل بتقرير التقييم (D-111318 — Tool Selection: PENDING EVALUATION).

### 3) سيناريوهات الاستجابة (§9.3 — العشر)

Successful Request → HTTP 200 · Resource Created → 201 · Invalid Input → 400 · Unauthenticated → 401 · Unauthorized → 403 · Resource Missing → 404 · Conflict → 409 · Rate Limited → 429 · External Failure → 503 · Timeout → Simulated Timeout — والحرفية: **"هذه أمثلة اختبارية، ويجب تحديد الاستجابات الفعلية وفق API Contracts"** — متسقة مع عقود المستودع الحية (integrations/govstack/contracts — api-v1.yaml بالجرد) وكتالوج الاستجابات السلفي (ADR-006 وD-111206).

### 4) الجسد

صفر Mock APIs فعلية (فحص آلي — §27: تثبيت WireMock/MockServer/Prism محظور) — والحالات العشر إطار قبول لأي منصة تُعتمد — وTimeouts نمطاً مع Explicit Waits السلفية (لا Arbitrary Sleeps — D-111210).

## الاعتماديات

[tool-evaluation-report.md](tool-evaluation-report.md) — D-111318 · [mock-services-architecture.md](mock-services-architecture.md) — D-111306 · [../../../../../integrations/govstack/contracts/](../../../../../integrations/govstack/contracts/) — العقود الحية · قرار ADR-111306.

## معايير القبول

AC-08 (تحديد Mock API Capabilities) — القدرات العشر والحالات العشر بالحرفية.

## المراجع

- [webhook-simulation-specification.md](webhook-simulation-specification.md) — D-111312 · [phase-readiness-report.md](phase-readiness-report.md) — §27 · قرار ADR-111306.
