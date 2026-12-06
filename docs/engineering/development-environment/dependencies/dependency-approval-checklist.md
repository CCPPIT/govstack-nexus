# قائمة اعتماد الاعتماديات — Dependency Approval Checklist

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | قائمة الاعتماد (DEP-007 — الخرج DEP-D07 · §9) |
| **معرف الوثيقة** | MVB-PH11.1.10-DEP-007 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## الغرض

توثيق سياسة اختيار واعتماد الاعتماديات (§9) — القائمة العشرية والمستويات التسعة وسجل القرار — بالمبدأ: **"لا ينبغي إضافة مكتبة جديدة دون تقييم"** — بجرد فعلي للحالة.

## النطاق

القائمة العشرية · المستويات التسعة · سجل القرار · الحالة.

## التفاصيل التقنية

### 1) قائمة التقييم (§9.1 — العشرية الحرفية)

Business Need (ما المشكلة؟) · Functionality (هل الوظيفة ضرورية؟) · Maintenance (نشطة الصيانة؟) · Security (ثغرات معروفة؟) · Compatibility (توافق مع Stack المشروع؟) · License (ترخيص مناسب؟) · Popularity (استخدام موثوق؟) · Documentation (توثيق جيد؟) · Alternatives (بدائل أفضل؟) · Lock-in (ارتباط تقني كبير؟) — معيار إلزامي لأي حزمة جديدة.

### 2) مستويات الاعتماد (§9.2 — التسعة)

| Dependency | Approval Level |
|---|---|
| Small Utility | Standard Review |
| Core Framework | Architecture Review |
| Authentication Library | Security Review |
| Cryptography Library | Security Specialist Review |
| Payment SDK | Security and Integration Review |
| AI Provider SDK | Architecture and Data Privacy Review |
| Native Binary | Platform and Supply Chain Review |

— والجسد يطبق النمط سلفاً: Next.js وReact وDjango (Core — Architecture Review بمراحل 10/11) · bcrypt بالسلاسل (Security) — والبقية معيار مستقبلي.

### 3) سجل قرار الاعتماد (§9.3 — القالب العشاري)

Dependency Name · Purpose · Ecosystem · Selected Version · License · Maintenance Status · Security Assessment · Alternatives · Compatibility · Approval Status — وكل اعتماد مهم يوثق بالقالب — والسلاسل السلفية (REP/BE) نمط التوثيق المعتمد.

### 4) الحالة الحالية (§26)

**صفر إضافات مسموحة الآن** — Dependency Installation: NOT AUTHORIZED — أي حزمة جديدة (zod · react-query · zustand · mypy · coverage...) تمر القائمة العشرية والمستوى المناسب بقرار معتمد — والحزم المذكورة أمثلة بالوثائق لا قائمة تثبيت (§5.4 الحرفية) — والسجل (DEP-016) يحمل Approval Status وLast Reviewed لكل اعتماد.

## الاعتماديات

[dependency-management-architecture.md](dependency-management-architecture.md) — DEP-001 (الأدوار) · [license-compliance-policy.md](license-compliance-policy.md) — DEP-010 · [dependency-inventory-specification.md](dependency-inventory-specification.md) — DEP-016 · قرار ADR-11217.

## معايير القبول

AC-06 (توثيق Dependency Approval Process) — العشرية والتسعة والقالب.

## المراجع

- [dependency-readiness-report.md](dependency-readiness-report.md) — Excessive Dependencies (Medium) · [../configuration/configuration-change-management.md](../configuration/configuration-change-management.md) — نمط الحوكمة.
