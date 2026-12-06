# ADR-112119: اعتماد استراتيجية قابلية النقل (Cloud Portability Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112119 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## السياق (Context)

المتطلبات التسعية — **"Cloud Agnostic لا يعني أن جميع الخدمات متطابقة بين المزودين أو أن النقل سيكون دون تكلفة"** — والاتساق السلفي (IaC توثيقي D-111609 · العقود الحية · صفر *.tf — لا flip) — والجسد: compose حي وعقود حية.

## بيان المشكلة (Problem Statement)

هل يُفترض النقل السهل بين المزودين؟

## محددات القرار (Decision Drivers)

الحرفية (النقل له تكلفة) · Exit Cost Assessment إلزامي · R-112109 (Vendor Lock-in) · Gate 6/7.

## البدائل (Options Considered)

1. **ارتباط كامل بمزود واحد** — مرفوض: R-112109 (Vendor Lock-in — High) وExit Cost Assessment حرفياً.
2. **افتراض نقل بلا تكلفة** — مرفوض: "Cloud Agnostic لا يعني أن جميع الخدمات متطابقة بين المزودين أو أن النقل سيكون دون تكلفة" حرفياً.
3. **اعتماد المتطلبات توثيقياً** — مقبول: التسعة والجسد الحي أساساً.

## القرار (Decision) والمسوغة (Rationale)

اعتماد استراتيجية النقل (المتطلبات التسعية) توثيقياً — والجسد الحي (compose وعقود) أساساً فعلياً — وExit Cost إلزامي بأي اختيار — التفصيل: [../finops/cloud-portability-cost-assessment.md](../finops/cloud-portability-cost-assessment.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا ارتباط قاهر — المفاوضات محكومة. سلبية: بلا IaC فعلي — النقل مؤجل.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — compose كما هو.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../finops/cloud-portability-cost-assessment.md](../finops/cloud-portability-cost-assessment.md).
