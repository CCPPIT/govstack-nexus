# Change Management Policy — سياسة إدارة التغييرات

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | إدارة التغييرات (D-112214 — §15) |
| **معرف الوثيقة** | MVB-PH11.1.22-D-112214 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.22 — ضمن 11.1 |

## الغرض

توثيق فئات التغييرات وبنية طلباتها ودورة حياتها — بجرد فعلي.

## النطاق

الفئات ×3 · بنية الطلب ×14 · دورة الحياة ×9 · الاتساق.

## التفاصيل التقنية

### 1) الفئات (§15.1 — الثلاثة)

**Standard Change** (تغيير متكرر ومعتمد مسبقاً) · **Normal Change** (تغيير يحتاج مراجعة واعتماد) · **Emergency Change** (تغيير طارئ لمعالجة خطر أو انقطاع) — واتساق Emergency مع دورة الاحتواء المصرح السلفية (D-111912 — لا flip) وChange Management السلفي ([../engineering/infrastructure/infrastructure-change-policy.md](../engineering/infrastructure/infrastructure-change-policy.md) — D-111618 — لا flip).

### 2) بنية الطلب (§15.2 — الأربعة عشرية)

Change ID · Requester · Change Owner · Business Justification · Technical Description · Affected Resources · Risk Assessment · Security Impact · Cost Impact · Data Impact · Rollback Plan · Test Plan · Approval · Execution Evidence.

### 3) دورة الحياة (§15.3 — التسع)

Change Request → Impact Analysis → Risk Assessment → Technical Review → Approval → Controlled Execution → Validation → Audit Evidence → Change Closure — والاعتماد إجراء مصرح والتنفيذ محكوم (اتساقاً مع "كل إجراء يجب أن يكون مصرحاً به" — لا flip) والأدلة إلزامية (IC-018 — لا flip).

### 4) الجسد الفعلي

**صفر طلبات تغيير منفذة** (لا موارد بنية تحتية للتغيير — فحص آلي — §29 يحظر "تعديل موارد البنية التحتية") — والبنية جاهزة عند Gate 4 IaC Governance Approval وGate 9 Final.

## الاعتماديات

[../engineering/infrastructure/infrastructure-change-policy.md](../engineering/infrastructure/infrastructure-change-policy.md) — سلف D-111618 · [iac-governance-specification.md](iac-governance-specification.md) — D-112207 · [exception-management-policy.md](exception-management-policy.md) — D-112215.

## معايير القبول

AC-16 (توثيق Change Management — الفئات الثلاث والبنية الأربعة عشرية والدورة التسعية).

## المراجع

- [exception-management-policy.md](exception-management-policy.md) — D-112215 · [infrastructure-governance-architecture.md](infrastructure-governance-architecture.md) — D-112201 · قرار ADR-112214.
