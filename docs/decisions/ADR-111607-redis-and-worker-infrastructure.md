# ADR-111607: بنية Redis والعمليات الخلفية (Redis and Worker Infrastructure)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111607 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## السياق (Context)

§11 استخدامات Redis (الخمسة) وCelery (الخمسة) والمتطلبات الثمانية — **والقاعدة الحاكمة: "لا يتم إدخال Redis أو Celery لمجرد وجودها ضمن Technology Stack محتمل"** و**"يجب تحديد Use Case يثبت الحاجة إلى Background Processing أو Shared Cache"** — **والجسد الدقيق**: nexus-redis وnexus-celery حاضران بالcompose (سلف CON المعتمد-باللصق — حاضران بالجرد بقراراته لا "لمجرد الوجود") و**Use Cases الخلفية غير منفذة** (صفر مهام Celery حية — فحص آلي 84 py).

## بيان المشكلة (Problem)

متى تُفعّل بنية Redis وWorkers؟

## محددات القرار (Decision Drivers)

القاعدة الحاكمة (لا إدخال لمجرد الوجود — Use Case يثبت) · المتطلبات الثمانية (Authentication · Memory Limits · Queue Visibility) · Retry Governance سلفاً (D-111313/D-111412 — لا flip) · الجسد (حاضران بلا Use Cases).

## البدائل (Options)

1. **تفعيل Workers فوراً** — مرفوض: القاعدة حرفياً ("يجب تحديد Use Case يثبت الحاجة") — وصفر Use Cases موثقة.
2. **إزالة Redis وCelery من compose** — مرفوض: سلف CON المعتمد-باللصق المجمد — §28 سلفاً (القائم لا يُعدل).
3. **بلا بنية خلفية للأبد** — مرفوض: Email Notifications وDocument Processing قادمة بالمنصة — التصميم مطلوب.

## القرار المقترح (Proposed Decision)

بنية **الخلفية-الموجودة-غير-المفعلة**: Redis وCelery حاضران بالcompose (الجرد السلفي) — والتفعيل بقرارات Use Case الموثقة (أول مهام حقيقية: Email أو Document Processing —celery-worker حاضرة تجهيزاً لا استخداماً) — والمتطلبات الثمانية قيود التفعيل — وQueue Visibility وRetry Governance سلاسل السلف — والتفصيل: [D-111606](../engineering/infrastructure/database-infrastructure.md).

## العواقب (Consequences)

إيجابية: لا تفعيل بلا حاجة مثبتة — البنية جاهزة عند الحاجة. سلبية: بلا مهام خلفية — Use Cases بقراراتها.

## المخاطر (Risks)

Over-Engineering (§26) — قاعدة Use Case تعالج حرفياً.

## الأثر الأمني (Security Impact)

Authentication بRedis وPrivate Network Access — قيود التفعيل.

## الأثر التشغيلي (Operational Impact)

الخدمتان الحيتان كما هما — التفعيل بقرارات Use Case.

## الأثر على الاختبار (Testing Impact)

Retry والفشل بنمط سلاسل السلف — بلا مهام حقيقية الآن.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §28). — التفصيل: [D-111606](../engineering/infrastructure/database-infrastructure.md).
