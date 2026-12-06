# ADR-1425: استراتيجية اختبار الـWebhooks (Webhook Testing Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1425 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## السياق (Context)

§11 (الأربع · السبعة · الخمسة الأمنية) و**"Decision: COULD — PENDING APPROVAL"** حرفياً — **والقائم**: صفر webhooks (لا endpoints ولا أدوات — فحص آلي بالغياب) + الحرفية الحاكمة للعامل (idempotency قبل الحساس) — و§24: إعداد Webhook Endpoints محظور.

## بيان المشكلة (Problem)

متى وكيف تُعتمد بيئة اختبار webhooks؟

## محددات القرار (Decision Drivers)

"Could" (أدنى أولوية) · الأمن الخماسي §11.3 (Validate Authenticity · Prevent Replay · Payload Schema · لا ثقة · Idempotent) · §24 · الحاجة المتوقعة برهان تكاملات مستقبلية.

## البدائل (Alternatives)

1. **إعداد endpoints اختبار الآن** — مرفوض: §24 + COULD حرفياً + بلا تكاملات.
2. **اعتمادها مع Mock Servers دفعة** — مرفوض: تقييم منفصل — حالتان مختلفتان.
3. **بلا توثيق** — مرفوض: القرار الجاهز للتكاملات القادمة.

## القرار المقترح (Proposed Decision)

بيئة اختبار webhooks **Could مؤجلة-جاهزة**: عند أول تكامل webhook فعلي يُعتمد التصميم بقرار — المتطلبات السبعة والأمن الخماسي معيار التطبيق — والإختبار يدمج مع استراتيجية Mock للتكامل ذاته (حسب نوعه — ADR-1424) — التفصيل: [LS-009](../engineering/development-environment/local-services/webhook-testing-specification.md).

## العواقب (Consequences)

إيجابية: أدنى أولوية محترمة — القرار جاهز بالمدخلات الأمنية. سلبية: بلا بيئة webhook — الموثق بالحرفية.

## المخاطر (Risks)

Unnecessary Services (High) — COULD تعالج.

## الأثر الأمني (Security Impact)

الخماسي §11.3 معيار التطبيق — Replay والثقة مرفوضان سلفاً.

## الأثر التشغيلي (Operational Impact)

بلا endpoints — بلا حمل — الجاهزية بقرار.

## الأثر على الاختبار (Testing Impact)

Webhook Validation معلقة (LS-017) — بقرار الاعتماد.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LS-009](../engineering/development-environment/local-services/webhook-testing-specification.md).
