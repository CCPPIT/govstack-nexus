# ADR-111911: اعتماد نموذج شدة التنبيهات والفرز (Alert Severity and Triage)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111911 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## السياق (Context)

الشدة الخماسية ودورة التنبيه والسجل الاثنا عشرية — **"الهدف هو تقليل الضوضاء وتحسين جودة التنبيهات، وليس زيادة عددها"** — والجسد: صفر تنبيهات فعلية.

## بيان المشكلة (Problem Statement)

هل يُعتمد نموذج شدة وفرز موحد قبل وجود تنبيهات؟

## محددات القرار (Decision Drivers)

الحرفية (تقليل الضوضاء) · الشدة الخماسية · الاتساق السلفي (مصفوفة 5×4 — D-111807) · الجودة الستة.

## البدائل (Options Considered)

1. **أولوية الأحجام (تنبيهات كثيرة)** — مرفوض: "الهدف هو تقليل الضوضاء" حرفياً.
2. **شدة مخصصة لكل قاعدة** — مرفوض: يكسر التوحيد ومقارنة الجودة (Alert Accuracy).
3. **اعتماد الشدة الخماسية والفرز** — مقبول: اتساق مع المصفوفة السلفية والحالات.

## القرار (Decision) والمسوغة (Rationale)

اعتماد الشدة الخماسية ودورة الفرز والسجل الموحد توثيقياً — والقياس بعد Baseline (D-111919) — التفصيل: [../security-operations/security-alert-management.md](../security-operations/security-alert-management.md).

## العواقب الأمنية (Security Consequences)

إيجابية: فرز متقن لا يغرق المحللين. سلبية: بلا تنبيهات — النموذج توثيقي.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا قنوات تنبيه فعالة.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-operations/security-alert-management.md](../security-operations/security-alert-management.md).
