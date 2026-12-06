# Multi-Tenant Cost Model — نموذج التكلفة متعدد الحكومات

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | النموذج متعدد الحكومات (D-112106 — §6.4/§7) |
| **معرف الوثيقة** | MVB-PH11.1.21-D-112106 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## الغرض

توثيق توزيع التكلفة بين الحكومات والمؤشرات التحليلية — بجرد فعلي — **"لا يجوز استخدام التكلفة المالية كمبرر لتجاوز عزل بيانات الحكومات أو صلاحياتها"** (§6.4 حرفياً).

## النطاق

الفئات الثلاث · الجدول التوضيحي · المعادلات الثلاث · الحدود.

## التفاصيل التقنية

### 1) الفئات الثلاث (§6.4)

**Direct Tenant Costs** (التكاليف القابلة للربط المباشر بحكومة معينة) · **Shared Platform Costs** (التكاليف المستخدمة بجميع الحكومات) · **Variable Usage Costs** (التكاليف المعتمدة على حجم الاستخدام).

### 2) الجدول التوضيحي (§6.4)

| Cost Component | Allocation |
|---|---|
| Tenant-specific Storage | Direct |
| Tenant-specific AI Usage | Usage-Based |
| Shared API Infrastructure | Shared |
| Shared Monitoring | Shared |
| Shared Identity Infrastructure | Shared or Hybrid |
| Tenant-specific Integration | Direct |

### 3) المعادلات (§7 — الثلاث)

- `TenantCost = DirectCost + AllocatedSharedCost` — حيث DirectCost التكلفة المباشرة للحكومة وAllocatedSharedCost حصتها من الموارد المشتركة.
- `CostPerActiveUser = TotalAllocatedCost / ActiveUsers`
- `CostPerService = AllocatedServiceCost / ServiceUsage`
- **"هذه مؤشرات تحليلية، ويجب تحديد تعريف Active User وService Usage بدقة قبل المقارنة"** (§7.3 حرفياً) — وتوحيد المقام والفترة الزمنية شرط قابلية المقارنة (D-112117).

### 4) الحدود الحاكمة

**العزل لا يُضحى بالتكلفة حرفياً** — واتساقاً مع تقييم عزل المستأجرين السلفي ([../architecture/security-audit/tenant-isolation-security-assessment.md](../architecture/security-audit/tenant-isolation-security-assessment.md)) والسيادة الحكومية ([../resilience/data-sovereignty-assessment.md](../resilience/data-sovereignty-assessment.md) — D-112023) — وخدمة Identity & Access الحيوية Critical ([../resilience/critical-business-services-catalog.md](../resilience/critical-business-services-catalog.md) — D-112003) لا تُجمّع تكلفتها بحيث تفضيل اقتصادي يضعف العزل.

### 5) الجسد الفعلي

**صفر مستأجرين حكوميين فعليين** (لا Tenants مسجلين ولا بيانات حكومية — الجسد الحي compose محلي) — والنموذج والمعادلات والجدول تصورية كاملة — والمعرّفات (Active User · Service Usage) بلا تعريف معتمد حتى Gate 2 وGate 5.

## الاعتماديات

[cost-allocation-specification.md](cost-allocation-specification.md) — D-112104 · [../architecture/security-audit/tenant-isolation-security-assessment.md](../architecture/security-audit/tenant-isolation-security-assessment.md) — تقييم العزل سلفاً · [unit-economics-specification.md](unit-economics-specification.md) — D-112117.

## معايير القبول

AC-06 (توثيق Multi-Tenant Cost Model — الفئات الثلاث والمعادلات الثلاث والحد الحرفي).

## المراجع

- [finops-architecture.md](finops-architecture.md) — D-112101 · [finops-kpi-catalog.md](finops-kpi-catalog.md) — D-112122 · قرار ADR-112105.
