# مواصفة محاكاة واجهات الـAPI الخارجية — API Mocking Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة المحاكاة (LS-008 — §10) |
| **معرف الوثيقة** | MVB-PH11.1.6-LS-008 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## الغرض

توثيق استراتيجية محاكاة الأنظمة الخارجية (§10) — **Decision: SHOULD — PENDING APPROVAL** (§10 حرفياً) — دون إعداد Mock Servers فعلية (§24 حصراً).

## النطاق

أمثلة التكامل الستة §10.1 + الاستراتيجية السباعية §10.2 + الأدوات الأربعة §10.3 + المعمارية §10.4 + الحوكمة الخماسية §10.5 — بجرد فعلي.

## التفاصيل التقنية

### 1) أمثلة التكامل المستقبلية الستة (§10.1)

Identity Providers · Payment Providers · Messaging Providers · Registry Services · Government APIs · Building Block Implementations — **والقائم الموثق**: integrations/ (27 ملفاً) يجرد المستقبل بالأسماء نفسها — govstack/building-blocks (identity · messaging · payments · registry · consent · information-mediator · workflow) + govstack/adapters + external-providers + ai — **"لا ينبغي الاعتماد على الأنظمة الحقيقية أثناء كل اختبار محلي"** (حرفياً) — وجذر integrations/ هو نقطة التصميم القائمة.

### 2) استراتيجية المحاكاة السباعية (§10.2) — الحالات المحاكاة

Successful Responses · Validation Errors · Authentication Failures · Timeouts · Rate Limits · Server Errors · Network Failures — كلها تصميم مستقبلي بقرار ADR-1424 — والطبقة الحالية: pytest Mocking بديل التطبيق (بالقائمة §10.3) يكفي الاختبار الحالي.

### 3) الأدوات الأربعة (§10.3) — التقييم

| Tool | Purpose | الوضع |
|---|---|---|
| WireMock | HTTP Service Virtualization | مرشح — غير مثبتة |
| MockServer | API Mocking | مرشح — غير مثبتة |
| Prism | OpenAPI Mocking | مرشح — الأرجح توافقاً مع العقد api-v1.yaml (Contract Validation) |
| pytest Mocking | Application-Level Mocking | متاحة ضمن pytest القائم — الطبقة الفعالة الحالية |

**"يتم اختيار الأداة حسب نوع التكامل، وليس بالضرورة تثبيت جميع الأدوات"** (حرفياً) — لكل Building Block قراره بقرار ADR-1425/تكاملات 11.1.7 وما بعدها.

### 4) المعمارية والحوكمة (§10.4/§10.5)

Django Integration Adapter → HTTP Client → Mock API Service → Simulated Response → Integration Test Result — والحوكمية الخمسة: توثيق Mock Scenarios · ربط Mock Contracts بـ OpenAPI عند الإمكان (العقد api-v1.yaml القائم نقطة الربط) · **"منع اعتبار Mock نتيجة دليلاً على نجاح التكامل الحقيقي"** · اختبار حالات الفشل · مراجعة التوافق مع API Contract — قواعد ملزمة لأول Mock معتمد (تخفيف Mock API Misinterpretation — High).

### 5) الحدود

لا Mock Servers فعلية (§24 حصراً) · integrations/ (READMEs التوثيقية) يتجمد كما هو — التصميم جاهز بقرار.

## الاعتماديات

[service-inventory.md](service-inventory.md) · integrations/govstack/building-blocks/ (الجرد الموثق) · قراري ADR-1424/1425 · packages/api-contracts (العقد).

## معايير القبول

AC-08 (استراتيجية المحاكاة معرفة) — السبعة والأربعة والخمسة بالحرفية.

## المراجع

- [../api-development-architecture.md](../api-development-architecture.md) — معمارية الـAPI الأم · [testing-specification.md](testing-specification.md) — LS-017.
