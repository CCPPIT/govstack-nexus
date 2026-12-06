# ADR-1390: تكوين بيئة قاعدة البيانات (Environment Configuration)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1390 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Proposed** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## السياق (Context)

§13 الفئات الست ("أسماء توضيحية فقط" حرفياً) والقواعد السبع — **والقائم منفذ فعلاً**: مجموعة POSTGRES_* الخماسية ب.env.example [مطلوب] + بيئة الحاويات (compose يمرر POSTGRES_* بقيمه الافتراضية) + قوالب البيئات الثلاثة (development/staging/production بكل منها .env.example + README) + إلزامية الإنتاج (os.environ[...] بلا defaults) — و§25: تعديل التكوين محظور.

## بيان المشكلة (Problem)

أي استراتيجية تكوين تُعتمد رسمياً وكيف تبقى مفصولة البيئات؟

## محددات القرار (Decision Drivers)

القواعد السبع حرفياً · القائم الحي · Credential Exposure (**Critical**) · §25 · إلزامية الإنتاج القائمة.

## البدائل (Alternatives)

1. **إعادة تسمية DB_*/DB_SSLMODE حرفياً** — مرفوض: يفكك التوحيد القائم (POSTGRES_*) عبر المستودع والقوالب.
2. **ملف تكوين منفصل لكل خدمة** — مرفوض: القالب الموحد (ROOT-008) حي وقاعدة المستودع.
3. **كتابة القيم مباشرة بالإعدادات** — مرفوض: يكسر "بلا أسرار بالكود" والإلزامية.

## القرار المقترح (Proposed Decision)

اعتماد الاستراتيجية القائمة رسمياً: POSTGRES_* بمجموعة DATABASE الموحدة + قوالب بيئات منفصلة + إلزامية الإنتاج — DB_SSLMODE مستقبلي بقرار ADR-1398 — القواعد السبع معياراً — التفصيل: [DBE-010](../engineering/development-environment/database/configuration-specification.md).

## العواقب (Consequences)

إيجابية: قرار مؤسس بحي متكامل متسق عبر ثلاث بيئات معلنة. سلبية: SSLMODE معلق — أسماء المستودع تختلف عن الأمثلة (موثق).

## المخاطر (Risks)

Credential Exposure (**Critical**) — القاعدتان 1 و2 (Git + Secret Manager) تعالجان.

## الأثر الأمني (Security Impact)

إلزامية الإنتاج + فصل القوالب — تسرب صفر.

## الأثر التشغيلي (Operational Impact)

نسخ→تعديل→تشغيل — سير العمل موحد (BE-017/DBE-017).

## الأثر على الاختبار (Testing Impact)

testing بلا اعتماد متغيرات قاعدة — عزل كامل.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [DBE-010](../engineering/development-environment/database/configuration-specification.md).
