# ADR-112121: تأجيل معمارية لوحات FinOps (FinOps Dashboard Architecture)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112121 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## السياق (Context)

اللوحات الأربع (Executive · Engineering · AI Cost · Governance) بمؤشراتها — Grafana مرشح لا معتمد (ADR-112122) — و**"تثبيت FinOps Tools" حرفياً خارج النطاق §32** — والجسد: صفر لوحات فعلية.

## بيان المشكلة (Problem Statement)

هل تُبنى لوحات قبل بيانات تكلفة؟

## محددات القرار (Decision Drivers)

اللوحات الأربع · مؤشرات D-112122 · خارج النطاق (الأدوات — §32 حرفياً) · Gate 1/4.

## البدائل (Options Considered)

1. **تثبيت Grafana وبناء اللوحات** — مرفوض: "تثبيت FinOps Tools" حرفياً خارج النطاق §32.
2. **إهمال اللوحات** — مرفوض: Centralized Visibility وAccessible Cost Data مبادئ (D-112101).
3. **توثيق التصميم** — مقبول: اللوحات الأربع بمؤشراتها جاهزة.

## القرار (Decision) والمسوغة (Rationale)

اعتماد معمارية اللوحات (الأربع بمؤشراتها) توثيقياً — والبناء بعد Pipeline معتمد (Gate 1/Gate 4) — التفصيل: [../finops/finops-dashboard-specification.md](../finops/finops-dashboard-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لوحة Governance تكشف Unapproved Resources وViolations. سلبية: بلا لوحات — الرؤية توثيقية.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا أدوات — الفحص الآلي يثبت الصفر.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../finops/finops-dashboard-specification.md](../finops/finops-dashboard-specification.md).
