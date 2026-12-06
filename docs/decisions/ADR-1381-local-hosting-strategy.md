# ADR-1381: استراتيجية الاستضافة المحلية (Local Hosting Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1381 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## السياق (Context)

§6 الخيارات الثلاثة ومصفوفة §6.4 السباعية و**"Decision: PENDING APPROVAL"** و**"يجب اختيار استراتيجية أساسية واحدة لتجنب تشغيل نسخ متعددة غير ضرورية من PostgreSQL على الجهاز نفسه"** حرفياً — والقائم: الخيار B (Docker) هو الوحيد ذو الجسد الكامل (compose REP-009 + حجم دائم + healthcheck + تهيئة موحدة) — وLocal Database Strategy: PENDING DECISION (§1).

## بيان المشكلة (Problem)

أي استراتيجية استضافة محلية واحدة تُعتمد رسمياً؟

## محددات القرار (Decision Drivers)

المصفوفة السباعية حرفياً · "استراتيجية واحدة" · §25 (لا تثبيت Native ولا تفعيل WSL2) · جسد B القائم كامل · ADR-1107 السلف (PostgreSQL عبر Docker).

## البدائل (Alternatives)

1. **Native Windows** — مرفوض مؤقتاً: بلا جسد قائم + تباين أجهزة الفريق + تعقيد خدمات.
2. **WSL2** — مرفوض مؤقتاً: بلا جسد قائم + تعقيد الربط — وWSL2 بقرار محطة معلق (WSA-011.3).
3. **جمع أكثر من استراتيجية** — مرفوض: الحرفية صريحة "أداة واحدة... نسخ متعددة".

## القرار المقترح (Proposed Decision)

**Docker-Based PostgreSQL** الاستراتيجية الأساسية المقترحة (الخيار B — كما منفذ فعلاً بcompose) — مع بقاء Native كخيار بديل موثق إن أوجدها قرار مستقبلي — والتفاوض النهائي على المصفوفة بالبوابة — التفصيل: [DBE-003](../engineering/development-environment/database/hosting-strategy.md).

## العواقب (Consequences)

إيجابية: قرار مؤسس بالجسد الكامل — Reproducibility وTeam Consistency High بالمصفوفة. سلبية: استهلاك موارد Docker (التحدي المعلن) — بقرار المعتمد.

## المخاطر (Risks)

Multiple PostgreSQL Installations (Medium) — "استراتيجية واحدة" تعالج.

## الأثر الأمني (Security Impact)

عزل الشبكة بالحاوية + credentials موحدة القوالب.

## الأثر التشغيلي (Operational Impact)

docker-up أمر واحد — إيقاف/تشغيل نظيف — قابل للتكرار لكل مطور.

## الأثر على الاختبار (Testing Impact)

الاختبار معزول عن الاستضافة أصلاً (:memory:) — صفر اعتماد.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [DBE-003](../engineering/development-environment/database/hosting-strategy.md).
