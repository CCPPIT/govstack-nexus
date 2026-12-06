# مواصفة تكامل الـAPI (API Integration Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة تكامل عقود الـAPI |
| **معرف الوثيقة** | MVB-PH10.8-BIR-008 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §23) |
| **المالك** | فريق معمارية GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.8 |

## الغرض

توثيق معمارية عقود الـAPI — **"نقاط النهاية الفعلية تشتق من المتطلبات الوظيفية المعتمدة"** (حرفياً §7.1) — وعقد OpenAPI النافع.

## النطاق

**هيكل المسارات المقترح حرفياً §7.1:** `/api/v1/` تحت: identity · organizations · providers · marketplace · building-blocks · service-design · composition · interoperability · compliance · workflows · notifications — **الفعلي**: `/api/v1/identity/users/register` + `/api/health/` (فحص فعلي بلا تفاصيل حساسة — BE-013) — **العقد النافع**: [api-v1.yaml](../../../packages/api-contracts/openapi/api-v1.yaml) (القرار REP-008 — OpenAPI 3.1.0 — "نقطة فحص الصحة فقط؛ تتوسع العقود مع تنفيذ المجالات" حرفياً).

## التفاصيل التقنية

**متطلبات العقد الثلاثة عشر حرفياً §7.2:** نقطة النهاية · الطريقة · مخطط الطلب · مخطط الاستجابة · متطلبات المصادقة · متطلبات التخويل · قواعد التحقق · استجابات الأخطاء · سلوك الترقيم · سلوك الترشيح · متطلبات Idempotency حيث تصلح · استراتيجية الإصدارات · توثيق OpenAPI — **عقد الأخطاء §7.3**: المثال الحرفي (type/code/message/details/correlation_id) "مثال عقد مفاهيمي لا مخطط استجابة منفذ" — **التوفيق (BIR-002)**: المغلف القياسي المعتمد فعلياً `{ success, data, message, error }` (REP-008 — shared/api/responses.py + المعالج الموحد base.py:110) هو العقد النافع؛ مثال §7.3 مفاهيمي يراجع مع توسيع العقود — **والحرفية الحاكمة: "تفاصيل البنية الحساسة وأخطاء SQL وآثار المكدس والاعتماديات لا تكشف أبداً في استجابات API عامة"**.

## الاعتماديات

[BIR-009](frontend-backend-integration-specification.md) — الاتصال · [REP-008](../repository-implementation/repository-architecture-specification.md) · [BIR-014](error-handling-standard.md) · [ADR-108-005](../../decisions/ADR-108-005-api-contract-integration.md) · D-42.

## معايير القبول

- AC-10: معمارية عقود API موثقة (الـ13 + العقد النافع + عقد الأخطاء).
- الحالة: Proposed — Pending Approval (بوابة §23).

## المراجع

MVB-PH10.8 §7.1-7.3 · packages/api-contracts · REP-008 · D-42.
