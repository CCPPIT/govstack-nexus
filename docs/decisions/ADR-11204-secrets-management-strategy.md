# ADR-11204: استراتيجية إدارة الأسرار (Secrets Management Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11204 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## السياق (Context)

§10.1 الفئات الست و§10.2 الدورة السباعية و§10.3 المتطلبات العشرة و§10.4 الخيارات الستة والحرفية: **"لا يعني ذكر هذه الخيارات اعتماد مزود معين"** — والجسد: placeholders حصراً + env_file حقن + لا .env بGit + .dockerignore (**/.env) + حقول سجل محدودة (BE-013) — والسلفان BE-010 وADR-11182 (11.1.7 — سياسة الطبقات الأربع) — وSecret Leakage **Critical** — و§24: إدخال أسرار حقيقية وإنشاء Secret Store وإعداد Cloud Secret Manager محظورة.

## بيان المشكلة (Problem)

أي استراتيجية أسرار تُعتمد دون كسر السلاسل؟

## محددات القرار (Decision Drivers)

الحرفية (لا اعتماد مزود بالذكر) · Critical الحرفي · المتطلبات العشرة · السلفان (بلا flip) · §24.

## البدائل (Options)

1. **Cloud Secret Manager الآن** — مرفوض: §24 (إعداد Cloud Secret Manager محظور) + "Strong Candidate" تقييم لا اعتماد.
2. **أسرار حقيقية بالقالب للتسهيل** — مرفوض: §24 + Critical — "لا أسرار حقيقية هنا أبداً" (القالب الحرفي).
3. **Dedicated Vault فوراً** — مرفوض: "Future Evaluation" حرفياً + بلا بيئة نشر.

## القرار المقترح (Proposed Decision)

استراتيجية **التدرج-المعلن**: التطوير — placeholders + env_file (الجسد القائم نمطاً معتمداً) · الإنتاج المستقبلي — Cloud Secret Manager ("Strong Candidate" وفق §10.4) بقرار معتمد مستقل مقترن بسلفي BE-010 وADR-11182 — والدورة السباعية والمتطلبات العشرة معيار التشغيل — وبيئة CI بلا أسرار حتىئذ (CI Secret Store عند أول حاجة معلنة) — التفصيل: [CFG-006](../engineering/development-environment/configuration/secrets-management-architecture.md).

## العواقب (Consequences)

إيجابية: ثلاث سلاسل أسرار متسقة (BE-010 → 11182 → 11204) — Critical معالج بالطبقات. سلبية: بلا مزود معتمد — بقراره بعد البوابة.

## المخاطر (Risks)

Secret Leakage (**Critical — §23**) — Secret Management تعالج بطبقاتها المنفذة.

## الأثر الأمني (Security Impact)

المتطلبات العشرة معيار ملزم — Rotation وRevocation بقراريهما.

## الأثر التشغيلي (Operational Impact)

env_file الحالي يكفي التطوير — الانتقال بسلاسة بقرار.

## الأثر على الاختبار (Testing Impact)

صفر أسرار اختبار — synthetic حصراً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [CFG-006](../engineering/development-environment/configuration/secrets-management-architecture.md).
