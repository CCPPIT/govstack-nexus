# Resource Tagging Standard — معيار وسوم الموارد

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معيار الوسوم (D-112105 — §6.2) |
| **معرف الوثيقة** | MVB-PH11.1.21-D-112105 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## الغرض

توثيق معيار وسوم الموارد التخصيصية — بجرد فعلي — **"يجب عدم وضع أسماء أو بيانات شخصية أو حكومية حساسة داخل Tags"** (§6.2 حرفياً).

## النطاق

الوسوم التسعة · قواعد المحتوى · الجسد.

## التفاصيل التقنية

### 1) الوسوم المقترحة (§6.2 — التسعة)

```text
project=govstack-nexus
environment=development
service=marketplace
module=catalog
owner=platform-team
cost-center=engineering
tenant-scope=shared
managed-by=terraform
criticality=high
```

### 2) قواعد المحتوى

- لا أسماء ولا بيانات شخصية ولا حكومية حساسة داخل Tags حرفياً — والوسوم قيم تشغيلية عامة فقط.
- `tenant-scope` قيمها (shared / tenant-id مجهول) — **ولا يوضع معرف حكومة أو بيانات تصنيفية داخل الوسوم** — اتساقاً مع السيادة (سلف — D-111720 "لا يجوز افتراض أن سياسة أمنية واحدة مناسبة لكل دولة" — لا flip).
- الوسوم مدخلات التوزيع (الأبعاد العشرية — D-112104) — وتوحدها شرط Coverage.

### 3) الجسد الفعلي

**صفر وسوم فعلية** (لا موارد سحابية ولا IaC — فحص آلي: صفر *.tf — §32 يحظر) — و`managed-by=terraform` تصوري مستقبلي (Terraform/OpenTofu مرشح — ADR-112122 — والسلف [../engineering/infrastructure/iac-architecture.md](../engineering/infrastructure/iac-architecture.md) D-111609 توثيقي بلا تنفيذ) — والخدمات الحية nexus-* بلا tags (compose محلي).

## الاعتماديات

[cost-allocation-specification.md](cost-allocation-specification.md) — D-112104 · [../engineering/infrastructure/iac-architecture.md](../engineering/infrastructure/iac-architecture.md) — سلف D-111609 · [../resilience/data-sovereignty-assessment.md](../resilience/data-sovereignty-assessment.md) — D-112023.

## معايير القبول

AC-05 (تحديد Resource Tagging Standard — الوسوم التسع وقواعد المحتوى الحرفية).

## المراجع

- [finops-architecture.md](finops-architecture.md) — D-112101 · [multi-tenant-cost-model.md](multi-tenant-cost-model.md) — D-112106 · قرار ADR-112104.
