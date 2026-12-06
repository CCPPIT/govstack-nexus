# Cloud Cost Model — نموذج تكاليف السحابة

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | نموذج التكاليف (D-112103 — §4/§8) |
| **معرف الوثيقة** | MVB-PH11.1.21-D-112103 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## الغرض

توثيق هيكل التكاليف وفئاتها الاثنتي عشرية ونموذج الفوترة وخط بيانات التكلفة — بجرد فعلي.

## النطاق

الفئات ×12 · حقول الفوترة ×13 · Pipeline ×8 · الجسد.

## التفاصيل التقنية

### 1) هيكل التكلفة (§4.1)

Infrastructure Consumption (Compute · Storage · Network) → Cloud Billing → Cost Collection → Cost Allocation → Cost Analytics → FinOps Governance → Cost Optimization — والتصور حرفي من المواصفة.

### 2) فئات التكلفة (§4.2 — الاثنتا عشرية)

| Category | Examples |
|---|---|
| Compute | Virtual Machines, Containers, CPU |
| Database | PostgreSQL, Managed DB |
| Storage | Object Storage, Block Storage |
| Network | Bandwidth, Egress, Load Balancers |
| Security | WAF, KMS, Security Services |
| Observability | Logs, Metrics, Traces |
| Backup | Backup Storage, Retention |
| AI | Model Inference, Embeddings |
| Integration | External APIs, Providers |
| Development | CI Runners, Build Infrastructure |
| Licensing | Commercial Software Licenses |
| Support | Cloud Support Plans |

**"يجب تضمين التكاليف المباشرة وغير المباشرة"** (§4.2 حرفياً).

### 3) نموذج الفوترة (§8.1 — الحقول الثلاثة عشرية)

Billing Account · Billing Period · Resource Identifier · Service Category · Region · Usage Quantity · Unit Price · Discounts · Credits · Taxes · Total Cost · Currency · Cost Center — و**"إنشاء Billing Integration" حرفياً خارج النطاق §32** (نموذج توثيقي بلا تكامل فعلي).

### 4) خط بيانات التكلفة (§8.2 — الثماني)

Cloud Provider Billing → Billing Export / API → Cost Data Ingestion → Normalization → Cost Data Storage → Cost Attribution → Analytics and Reporting → FinOps Dashboard — و**"يجب توثيق مصدر كل قيمة مالية ووقت استخراجها وعملتها"** (§8.2 حرفياً) — وتخزين بيانات التكلفة واحتفاظها بقرار ADR-112123 (بلا تواريخ نهائية — نمط "عدم افتراض مدة قانونية واحدة" السلفي).

### 5) الجسد الفعلي

**صفر فواتير سحابية وبيانات تكلفة فعلية** (لا حساب ولا مزود معتمد — فحص آلي — §32 يحظر) — Pipeline تصوري كامل — والسلف: [../engineering/infrastructure/cloud-provider-evaluation.md](../engineering/infrastructure/cloud-provider-evaluation.md) (D-111607 — "لا يوجد مزود معتمد حالياً" — لا flip).

## الاعتماديات

[finops-architecture.md](finops-architecture.md) — D-112101 · [cost-allocation-specification.md](cost-allocation-specification.md) — D-112104 · [../engineering/infrastructure/cloud-provider-evaluation.md](../engineering/infrastructure/cloud-provider-evaluation.md) — سلف D-111607.

## معايير القبول

AC-02 (تحديد Cost Categories — الاثنتا عشرية بالحرفية المباشرة وغير المباشرة).

## المراجع

- [infrastructure-cost-inventory.md](infrastructure-cost-inventory.md) — D-112102 · [finops-dashboard-specification.md](finops-dashboard-specification.md) — D-112121 · قرار ADR-112102 وADR-112106.
