# ADR-112012: تأجيل استراتيجية استعادة PostgreSQL (PostgreSQL Recovery Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112012 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.20 — ضمن 11.1 |

## السياق (Context)

المكونات السبعة والأدوات الستة والتدفق التسعي — **"يجب اختبار هذه الآلية عملياً قبل اعتبارها وسيلة تعافٍ معتمدة"** — **"منع استعادة النسخ فوق قاعدة الإنتاج دون موافقة"** — **والجسد الحي**: nexus-postgres الحي بvolumes dev — صفر نسخ وWAL — والاتساق السلفي (Cleanup حصراً على قواعد الاختبار — لا flip).

## بيان المشكلة (Problem Statement)

هل تُعتمد استراتيجية استعادة PostgreSQL قبل وجود نسخ؟

## محددات القرار (Decision Drivers)

الحرفيات (الاختبار العملي أولاً · منع الاستعادة فوق الإنتاج) · خارج النطاق ("تفعيل WAL Archiving" و"إعداد Database Replication" — §31 حرفياً) · Gate 3/6/7.

## البدائل (Options Considered)

1. **تفعيل WAL Archiving فوراً** — مرفوض: "تفعيل WAL Archiving" حرفياً خارج النطاق.
2. **اختبار استعادة على الإنتاج** — مرفوض: "اختبار استعادة Production" حرفياً خارج النطاق.
3. **اعتماد الإطار والأدوات توثيقياً** — مقبول: الأدوات الستة والتدفق والضوابط جاهزة.

## القرار (Decision) والمسوغة (Rationale)

اعتماد إطار الاستعادة (المكونات والأدوات والتدفق والضوابط التسعة) توثيقياً — والاعتماد الفعلي بعد اختبار عملي معتمد (Gate 7) — والنسخ فوق الإنتاج محظورة دون موافقة — التفصيل: [../resilience/postgresql-recovery-specification.md](../resilience/postgresql-recovery-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا استعادة فوق الإنتاج بلا موافقة — الأدلة محفوظة. سلبية: بلا PITR فعلي — التعافي غير معتمد.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — nexus-postgres كما هو — الفحص الآلي يثبت الصفر.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../resilience/postgresql-recovery-specification.md](../resilience/postgresql-recovery-specification.md).
