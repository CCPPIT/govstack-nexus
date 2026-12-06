# Cost Allocation Specification — مواصفة توزيع التكلفة

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة التوزيع (D-112104 — §6.1/§6.2/§6.3) |
| **معرف الوثيقة** | MVB-PH11.1.21-D-112104 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## الغرض

توثيق أبعاد توزيع التكلفة ونماذجه — بجرد فعلي.

## النطاق

الأبعاد العشرية · النماذج الخمسة · قواعد التوزيع.

## التفاصيل التقنية

### 1) أبعاد التوزيع (§6.1 — العشرية)

Project · Environment · Service · Module · Team · Cost Center · Government Tenant · Region · Provider · Resource Type — **"يجب دراسة أبعاد التوزيع التالية"** حرفياً — والدراسة قبل الاعتماد (Gate 2 Cost Allocation).

### 2) نماذج التوزيع (§6.3 — الخمسة)

| Model | Description |
|---|---|
| Direct Allocation | توزيع التكلفة المباشرة |
| Shared Allocation | توزيع تكلفة الموارد المشتركة |
| Usage-Based Allocation | التوزيع حسب الاستخدام |
| Fixed Allocation | توزيع ثابت متفق عليه |
| Hybrid Allocation | مزيج من النماذج |

### 3) القواعد

- كل تكلفة تُوزع بنموذج معلن (لا توزيع ضمني) — والموارد المشتركة بنموذج Shared موثق.
- الوسوم التخصيصية بالمعيار: [resource-tagging-standard.md](resource-tagging-standard.md) (D-112105).
- التوزيع متعدد الحكومات بالتفصيل: [multi-tenant-cost-model.md](multi-tenant-cost-model.md) (D-112106) — **"لا يجوز استخدام التكلفة المالية كمبرر لتجاوز عزل بيانات الحكومات أو صلاحياتها"** (§6.4 حرفياً).

### 4) الجسد الفعلي

**صفر توزيع فعلي** (لا موارد سحابية ولا بيانات تكلفة — فحص آلي) — الموارد الحية الوحيدة (compose ×1 بخمس خدمات nexus-*) محلية بلا Cost Center فعلية — والأبعاد والنماذج جاهزة عند أول Billing Integration معتمد.

## الاعتماديات

[resource-tagging-standard.md](resource-tagging-standard.md) — D-112105 · [multi-tenant-cost-model.md](multi-tenant-cost-model.md) — D-112106 · [cloud-cost-model.md](cloud-cost-model.md) — D-112103.

## معايير القبول

AC-04 (تحديد Cost Allocation Dimensions — العشرية والنماذج الخمسة).

## المراجع

- [finops-architecture.md](finops-architecture.md) — D-112101 · [unit-economics-specification.md](unit-economics-specification.md) — D-112117 · قرار ADR-112103.
