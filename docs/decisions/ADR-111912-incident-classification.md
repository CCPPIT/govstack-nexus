# ADR-111912: اعتماد تصنيف الحوادث (Incident Classification)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111912 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## السياق (Context)

الفئات INC-001..012 والعوامل الثمانية والسجل السبعة عشرية — **"ليس كل حدث أمني حادثاً مؤكداً"** — **"هذا سيناريو افتراضي لتوضيح تحليل الأحداث، وليس ادعاء بوجود حادث"** — والجسد: صفر حوادث مسجلة.

## بيان المشكلة (Problem Statement)

هل يُعتمد تصنيف موحد للحوادث أم يُصنف كل حادث حسب السياق؟

## محددات القرار (Decision Drivers)

الفئات الاثنتا عشرية · العوامل الثمانية · الاتساق السلفي (Credential Leakage سلفي — D-111719 · AI Incident — D-111821) · السجل الفارغ.

## البدائل (Options Considered)

1. **تصنيف حر لكل حادث** — مرفوض: يفقد الاتساق والتقارير (Incident Volume · Recurrence).
2. **12 فئة + تصنيفات فرعية فورية** — مرفوض: تعقيد بلا حوادث فعلية لضبطها.
3. **اعتماد الفئات والعوامل توثيقياً** — مقبول: جاهز لأول حادث مستقبلي.

## القرار (Decision) والمسوغة (Rationale)

اعتماد الفئات الاثنتا عشرية والعوامل الثمانية والسجل السبعة عشرية توثيقياً — والضبط بعد حوادث فعلية (Post-Incident Review) — التفصيل: [../security-operations/incident-management-specification.md](../security-operations/incident-management-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: التصنيف المتسق يسرع الاستجابة والتقارير. سلبية: صفر حوادث مسجلة — السجل فارغ منشأً.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا نظام تتبع حوادث فعلي.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-operations/incident-management-specification.md](../security-operations/incident-management-specification.md).
