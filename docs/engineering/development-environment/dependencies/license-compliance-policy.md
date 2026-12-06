# سياسة امتثال التراخيص — License Compliance Policy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | امتثال التراخيص (DEP-010 — الخرج DEP-D10 · §12) |
| **معرف الوثيقة** | MVB-PH11.1.10-DEP-010 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## الغرض

توثيق إدارة امتثال التراخيص (§12) — الفئات التسع ومتطلبات المراجعة والسياسة الخماسية — بالحرفيتين: **"هذا وصف عام وليس حكماً قانونياً بشأن استخدام أي حزمة بعينها"** و**"لا يجوز رفض مكتبة تلقائياً بناءً على اسم الترخيص دون تحليل شروطه وسياق الاستخدام والتوزيع"** — بجرد فعلي.

## النطاق

الفئات · المتطلبات · السياسة · الحالة.

## التفاصيل التقنية

### 1) فئات التراخيص (§12.1 — التسع)

MIT (Permissive) · Apache-2.0 (Permissive with explicit patent provisions) · BSD (Permissive) · ISC (Permissive) · MPL-2.0 (Weak Copyleft) · LGPL (Copyleft with specific conditions) · GPL (Strong Copyleft) · AGPL (Network-use obligations may apply) — والحرفية: **"هذا وصف عام وليس حكماً قانونياً بشأن استخدام أي حزمة بعينها"** — والجسد: Stack القائم مسموح الاستخدام عملياً (MIT/Apache/BSD نمطاً) — والفحص الآلي للتراخيص بقرار (License Scan — DEP-009).

### 2) متطلبات المراجعة (§12.2 — السبعة)

تحديد License لكل Dependency · مراجعة الالتزامات القانونية · متطلبات الإشعارات · متطلبات توزيع المصدر عند الاقتضاء · التوافق مع Open Source Strategy · تحديد المحظورة والموافقات الخاصة · حفظ سجل المكونات وتراخيصها — والسجل الحامل: Dependency Inventory (DEP-016 — حقل License من حقوله الاثني عشر).

### 3) سياسة التراخيص (§12.3 — القوائم الخمسة)

Approved Licenses · Restricted Licenses · Prohibited Licenses · Licenses Requiring Legal Review · Unknown Licenses — والحرفية الحاكمة: **"لا يجوز رفض مكتبة تلقائياً بناءً على اسم الترخيص دون تحليل شروطه وسياق الاستخدام والتوزيع"** — أي أن التصنيف تحليلي لا اسمياً — والقوائم تُعتمد بقرار (License Reviewer — §20) — وLicense Incompatibility (High — §25) — License Review يعالج.

### 4) الاستراتيجية المستهدفة

حقل License إلزامي بكل سجل اعتماد (§9.3 القالب و§19.1 الحقول) — وأي حزمة جديدة تمر بند License بالقائمة العشرية (DEP-007) — وأداة الفحص الآلي (إن اعتُمدت) تمر بالحرفيتين — وسجل المكونات يوفي متطلب الحفظ.

## الاعتماديات

[dependency-approval-checklist.md](dependency-approval-checklist.md) — DEP-007 · [dependency-inventory-specification.md](dependency-inventory-specification.md) — DEP-016 · قرار ADR-11220.

## معايير القبول

AC-09 (اعتماد License Review Process) — التسع والسبعة والخماسية بالحرفيتين.

## المراجع

- [dependency-readiness-report.md](dependency-readiness-report.md) — License Incompatibility (High) · [dependency-management-architecture.md](dependency-management-architecture.md) — License Reviewer.
