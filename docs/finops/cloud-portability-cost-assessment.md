# Cloud Portability Cost Assessment — تقييم قابلية النقل وتكاليف الخروج

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تقييم النقل (D-112119 — §21) |
| **معرف الوثيقة** | MVB-PH11.1.21-D-112119 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## الغرض

توثيق متطلبات قابلية النقل وحوكمة الارتباط — بجرد فعلي — **"Cloud Agnostic لا يعني أن جميع الخدمات متطابقة بين المزودين أو أن النقل سيكون دون تكلفة"** (§21 حرفياً).

## النطاق

المتطلبات التسعية · الحد الحرفي · الجسد الحي.

## التفاصيل التقنية

### 1) المتطلبات (§21 — التسعية)

Infrastructure as Code · Containerized Workloads · Portable Database Strategy where feasible · Standard API Contracts · Object Storage Abstraction where justified · Centralized Configuration · Provider Adapter Boundaries · Documented Migration Strategy · Exit Cost Assessment.

### 2) الحد الحرفي

- Cloud Agnostic **ليس تطابقاً ولا نقلاً بلا تكلفة حرفياً** — وExit Cost Assessment بند إلزامي (اتساقاً مع R-112109 Vendor Lock-in — D-112124) — والمقارنة الاقتصادية بD-112118 (بند Contractual Commitments وExit and Migration Costs حرفياً).

### 3) الجسد الحي

- **Containerized Workloads حية جزئياً**: الخدمات الخمس nexus-* بcompose حي (فحص آلي) — ومعيار خادم الويب الواحد سلفاً.
- **Standard API Contracts حية**: العقود الحية سلفاً (REST + OpenAPI) — لا flip.
- **Infrastructure as Code توثيقية**: صفر *.tf فعلياً (فحص آلي — والسلف [../engineering/infrastructure/iac-architecture.md](../engineering/infrastructure/iac-architecture.md) D-111609 توثيقي بلا تنفيذ — لا flip).
- Object Storage Abstraction "where justified" (لا Object Storage فعلياً — سلف مجمد — لا flip) · Centralized Configuration (المخزن السلفي — لا flip) · Migration Strategy وExit Cost تصوريان.

## الاعتماديات

[cloud-provider-evaluation-matrix.md](cloud-provider-evaluation-matrix.md) — D-112118 · [../engineering/infrastructure/iac-architecture.md](../engineering/infrastructure/iac-architecture.md) — سلف D-111609 · [finops-risk-register.md](finops-risk-register.md) — D-112124.

## معايير القبول

AC-19 (تقييم Cloud Portability — المتطلبات التسعية والحد الحرفي والجسد الحي).

## المراجع

- [finops-architecture.md](finops-architecture.md) — D-112101 · [../engineering/infrastructure/cloud-provider-evaluation.md](../engineering/infrastructure/cloud-provider-evaluation.md) — سلف D-111607 · قرار ADR-112119.
