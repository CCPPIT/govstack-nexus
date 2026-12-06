# ADR-111908: اعتماد استراتيجية ربط الأحداث (Event Correlation Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111908 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## السياق (Context)

سلاسل الربط (Failed Login → Successful Login → Unusual Administrative Action → Large Data Export → Correlated Alert) — **"هذا سيناريو افتراضي لتوضيح تحليل الأحداث، وليس ادعاء بوجود حادث"** — والتصنيف EVT-001..010 — والجسد: صفر ربط فعلي (لا SIEM).

## بيان المشكلة (Problem Statement)

هل تُعتمد استراتيجية ربط موحدة أم تقيّم الأحداث منفردة؟

## محددات القرار (Decision Drivers)

الحرفية (سيناريو افتراضي) · التصنيف العشري · القواعد DET-001..012 · خارج النطاق (لا منصة).

## البدائل (Options Considered)

1. **تقييم الأحداث منفردة** — مرفوض: يفقد السياق المتسلسل ويرفع الإنذارات الكاذبة (R-111902).
2. **ربط آلي فوري بقاعدة SIEM** — مرفوض: لا منصة معتمدة والربط يتطلب سجلات مركزية (غير منشأة).
3. **اعتماد الاستراتيجية والسلاسل توثيقياً** — مقبول: جاهزة للمنصة المعتمدة مستقبلاً.

## القرار (Decision) والمسوغة (Rationale)

اعتماد استراتيجية الربط والسلاسل الافتراضية توثيقياً — والربط الآلي بعد جمع السجلات واعتماد المنصة (Gates 2 و3) — التفصيل: [../security-operations/event-normalization-specification.md](../security-operations/event-normalization-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: صورة أمنية متسلسلة جاهزة التصميم. سلبية: بلا ربط فعلي — لا تنبيهات مرتبطة.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا معالجة فعلة.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-operations/event-normalization-specification.md](../security-operations/event-normalization-specification.md).
