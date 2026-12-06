# ADR-112218: تأجيل تقارير الحوكمة (Governance Reporting)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112218 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.22 — ضمن 11.1 |

## السياق (Context)

اللوحات ×3 بمؤشراتها — و**"تثبيت FinOps Tools"** نمط التأجيل السلفي (لا flip) — والجسد: صفر لوحات فعلية.

## بيان المشكلة (Problem Statement)

هل تُبنى لوحات حوكمة قبل بيانات؟

## محددات القرار (Decision Drivers)

اللوحات ×3 · المؤشرات ×10 (D-112219) · خارج النطاق حرفياً · Gate 1/9.

## البدائل (Options Considered)

1. **تثبيت أدوات لوحات فوراً** — مرفوض: لا بيانات حوكمة ولا اعتماد أدوات (لا flip).
2. **إهمال التقارير** — مرفوض: GOV-010 (Governance Reporting) حرفياً.
3. **توثيق التصميم** — مقبول: اللوحات الأربع بمؤشراتها جاهزة.

## القرار (Decision) والمسوغة (Rationale)

اعتماد تصميم التقارير (اللوحات بمؤشراتها) توثيقياً — والبناء بعد بيانات معتمدة (Gate 9) — التفصيل: [../governance/governance-reporting-specification.md](../governance/governance-reporting-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لوحة Executive تكشف Critical Policy Violations وCritical Drift. سلبية: بلا لوحات — الرؤية توثيقية.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا أدوات.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../governance/governance-reporting-specification.md](../governance/governance-reporting-specification.md).
