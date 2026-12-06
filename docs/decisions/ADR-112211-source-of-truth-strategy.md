# ADR-112211: اعتماد استراتيجية مصادر الحقيقة (Source of Truth Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112211 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.22 — ضمن 11.1 |

## السياق (Context)

المصفوفة ×8 — **"يجب تحديد مصدر موثوق لكل نوع إعداد"** — **"الأسرار لا تُخزن في Git حتى لو كان المستودع خاصاً"** — والجسد الحي: Lockfiles وGit والعقود حية فعلاً — والاتساق السلفي (فصل الأسرار — D-111710/D-112010 — لا flip).

## بيان المشكلة (Problem Statement)

هل يُحدد مصدر حقيقة موثوق لكل نوع إعداد؟

## محددات القرار (Decision Drivers)

الحرفيتان (المصدر الموثوق · الأسرار خارج Git) · المصفوفة ×8 · الجسد الحي الثلاثي · Gate 5.

## البدائل (Options Considered)

1. **أسرار في Git لأنه خاص** — مرفوض: "الأسرار لا تُخزن في Git حتى لو كان المستودع خاصاً" حرفياً.
2. **مصادر متعددة لنفس الإعداد** — مرفوض: "مصدر موثوق لكل نوع إعداد" حرفياً — والانحراف نتيجة حتمية.
3. **المصفوفة الثمانية بالجسد الحي** — مقبول: Dependencies/Code/Contracts حية فعلاً.

## القرار (Decision) والمسوغة (Rationale)

اعتماد استراتيجية مصادر الحقيقة (المصفوفة الثمانية) توثيقياً — والأسرار بمدير أسرار معتمد حرفياً — والجسد الحي (القفل والمستودع والعقود) أساساً فعلياً — التفصيل: [../governance/configuration-source-of-truth-matrix.md](../governance/configuration-source-of-truth-matrix.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا أسرار بالمستودع — R-112112 السلفية مغطاة. سلبية: بلا IaC وSecrets Manager فعليين — المصفوفة جزئياً توثيقية.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — الجسد الحي كما هو.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../governance/configuration-source-of-truth-matrix.md](../governance/configuration-source-of-truth-matrix.md).
