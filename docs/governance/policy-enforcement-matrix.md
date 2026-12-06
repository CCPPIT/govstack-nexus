# Policy Enforcement Matrix — مصفوفة إنفاذ السياسات

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مصفوفة الإنفاذ (D-112205 — §8) |
| **معرف الوثيقة** | MVB-PH11.1.22-D-112205 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.22 — ضمن 11.1 |

## الغرض

توثيق نماذج إنفاذ السياسات الأربعة ومصفوفة المستويات — بجرد فعلي — **"يجب اعتماد مستوى الإنفاذ بناءً على تحليل المخاطر، لا تطبيق المنع الشامل دون دراسة"** (§8.5 حرفياً).

## النطاق

النماذج ×4 · المصفوفة ×8 · الحد الحرفي.

## التفاصيل التقنية

### 1) النماذج (§8.1..8.4 — الأربعة)

**Advisory** (تظهر تحذيراً دون منع العملية — مثالها: وجود مورد لا يحتوي على Cost Center Tag) · **Warning** (تحذير يتطلب المراجعة قبل الاستمرار) · **Mandatory** (تمنع العملية إذا لم تستوفِ المتطلبات — مثالها: رفض نشر قاعدة بيانات إنتاج دون متطلبات التشفير المعتمدة) · **Exception-Based** (استثناء معتمد محدود المدة والنطاق).

### 2) المصفوفة (§8.5 — الثمانية)

| Policy Type | Default Enforcement |
|---|---|
| Critical Security | Mandatory |
| Identity and Access | Mandatory |
| Encryption | Mandatory where required |
| Cost Tagging | Warning / Mandatory by scope |
| Resource Naming | Advisory / Mandatory |
| Backup Configuration | Mandatory for critical data |
| Deployment Standards | Mandatory |
| Documentation | Advisory / Mandatory by release gate |

### 3) الحد الحرفي

مستوى الإنفاذ بتحليل المخاطر حرفياً — **لا منع شامل دون دراسة** — اتساقاً مع نمط الحد الأدنى السلفي ("لا ينبغي اعتماد جميع هذه الأدوات دفعة واحدة" — لا flip) وOver-Optimization الحرفي (D-112120 finops — لا flip).

### 4) الجسد الفعلي

**صفر إنفاذ فعلي** (لا Enforcement Layer منفذة — فحص آلي — §29 يحظر "تشغيل Policy Enforcement في الإنتاج") — والنماذج والمصفوفة جاهزة عند Gate 8 Automated Enforcement Approval.

## الاعتماديات

[policy-classification-catalog.md](policy-classification-catalog.md) — D-112204 · [automated-enforcement-boundaries.md](automated-enforcement-boundaries.md) — D-112222 · [exception-management-policy.md](exception-management-policy.md) — D-112215.

## معايير القبول

AC-06 (تحديد Enforcement Levels — النماذج الأربعة والمصفوفة الثمانية والحد الحرفي).

## المراجع

- [policy-as-code-architecture.md](policy-as-code-architecture.md) — D-112203 · [infrastructure-governance-architecture.md](infrastructure-governance-architecture.md) — D-112201 · قرار ADR-112206.
