# ADR-111304: سياسة Database Seeding (Database Seeding Policy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111304 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## السياق (Context)

§6.1 الخمسة والحرفية الحاكمة: **"لا يجوز استخدام ملف Seed واحد لكل البيئات دون تحديد سياسة واضحة"** — والاستراتيجية الثمانية — وIdempotency الحرفية: **"إعادة تشغيل Seed لا ينبغي أن تنشئ سجلات مكررة أو تفسد حالة قاعدة البيانات"** — وقيد §6.4: **"لا يتم تنفيذ أي Seed قبل التأكد من أن قاعدة البيانات مخصصة للاختبار"** — والجسد: :memory: الحي بلا Seed خارجي وصفر ملفات Seed (§27).

## بيان المشكلة (Problem)

أي سياسة Seed تُعتمد بلا خطر على البيئات؟

## محددات القرار (Decision Drivers)

الحرفيتان الحاكرتان (فصل البيئات · لا Seed إلا لقاعدة الاختبار) · الاستراتيجية الثمانية · الجسد (:memory: نمط Idempotent جذري) · §27.

## البدائل (Options)

1. **Seed واحد شامل للبيئات** — مرفوض: الحرفية صريحة ("لا يجوز... دون تحديد سياسة واضحة").
2. **Seed على بيئة dev مباشرة** — مرفوض: قيد §6.4 حرفياً + سلاسل الفصل السلفية (CFG-002).
3. **بلا سياسة Seed** — مرفوض: Reference Data لازمة لتشغيل النظام — والإنتاج يحتاج تأسيسية معتمدة.

## القرار المقترح (Proposed Decision)

سياسة **Seed-البيئات-المنفصلة-الآمنة**: الأنواع الخمسة بسياساتها المنفصلة — والاستراتيجية الثمانية معيار كل Seed (Environment-Specific · Idempotent · Deterministic Identifiers · Dependency Ordering · Safe Cleanup · Transactions · Versioned Reference · Reproducible) — والتحقق من قاعدة الاختبار **قبل** أي تنفيذ — والSeed بقرار معتمد بعد البوابة (§27) — التفصيل: [D-111304](../engineering/development-environment/testing/integration/database-seeding-policy.md).

## العواقب (Consequences)

إيجابية: لا تفسد ولا مكرر — البيئات محصنة. سلبية: بلا Seed الآن — التأجيل مقصود.

## المخاطر (Risks)

Environment Drift (§26) — "Reproducible Configuration" تعالج.

## الأثر الأمني (Security Impact)

Production Initial Data فقط "معتمدة للإنتاج" — لا تسرب عكسي.

## الأثر التشغيلي (Operational Impact)

:memory: تُنشأ وتُحذف — النمط الحي نمطاً.

## الأثر على الاختبار (Testing Impact)

الاختبارات تبني ذاتها — Seed يكمل لا يستبدل.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111304](../engineering/development-environment/testing/integration/database-seeding-policy.md).
