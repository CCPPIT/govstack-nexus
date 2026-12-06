# ADR-1389: إدارة الاتصالات (Connection Management)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1389 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## السياق (Context)

§12 الموضوعات السبعة و**"يجب ألا يتم اختيار قيم Connection Limits قبل تحديد موارد قاعدة البيانات والحمل المتوقع"** حرفياً — والقائم: **CONN_MAX_AGE=60 بالإنتاج** ("إعادة استخدام الاتصالات لمدة دقيقة لتحسين الأداء" — تعليق حرفي) · التطوير/الاختبار بالافتراضي · ATOMIC_REQUESTS غير مفعل (المعاملات بUse Cases) — و§25: Configuration Changes محظورة.

## بيان المشكلة (Problem)

أي سياسة اتصالات تُعتمد رسمياً ومتى تُحسم قيمها؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (بلا قيم قبل الموارد والحمل) · القيمة القائمة (60 إنتاجاً) · §25 · Excessive Connections (High) · بيئة التشغيل والحمل معلقي القياس.

## البدائل (Alternatives)

1. **تحديد Limits الآن بأرقام افتراضية** — مرفوض: الحرفية صريحة — بلا موارد وحمل محددين.
2. **Pooler (pgbouncer) الآن** — مرفوض: §25 + بلا حاجة حمل مثبتة — بقرار نشر.
3. **CONN_MAX_AGE=None (دائمة) الآن** — مرفوض: يفترض حملاً غير مقاس.

## القرار المقترح (Proposed Decision)

اعتماد الوضع القائم رسمياً (60 إنتاجاً · افتراضيات غيره · معاملات بUse Cases) — والحسم النهائي (Timeout · Limits · Persistent · Pooling) بقرار معتمد **بعد** تحديد موارد القاعدة والحمل المتوقع (حرفياً) — التفصيل: [DBE-009](../engineering/development-environment/database/connection-management-specification.md).

## العواقب (Consequences)

إيجابية: بلا أرقام عشوائية — القائم يكفي التطوير. سلبية: القيم النهائية معلقة بالقياس — موثقة بالحرفية.

## المخاطر (Risks)

Excessive Connections (High) — الحرفية والقرار المؤجل يعالجان.

## الأثر الأمني (Security Impact)

حدود اتصال مستقبلية جزء من سطح الهجوم — بقرارها.

## الأثر التشغيلي (Operational Impact)

restart unless-stopped + healthcheck يعالجان فشل الاتصال عملياً.

## الأثر على الاختبار (Testing Impact)

:memory: بلا اتصالات شبكة — صفر أثر.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [DBE-009](../engineering/development-environment/database/connection-management-specification.md).
