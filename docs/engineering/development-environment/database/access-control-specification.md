# مواصفة التحكم بالوصول لقاعدة البيانات — Database Access Control Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة الصلاحيات (DBE-007 — §9) |
| **معرف الوثيقة** | MVB-PH11.1.5-DBE-007 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## الغرض

توثيق مبدأ الحد الأدنى من الصلاحيات والأدوار (§9) — دون إنشاء Database Users أو Roles (§25 حصراً).

## النطاق

المبدأ §9.1 + الأدوار الخمسة §9.2 + قواعد الأمن §9.3 الست — بجرد فعلي.

## التفاصيل التقنية

### 1) الأدوار الخمسة (§9.2) — الحالة الفعلية

| Role | المسؤولية | الوضع |
|---|---|---|
| Database Administrator | Administrative Operations | مستقبلي بقرار — لا Admin منشأ |
| Application Role | Runtime Application Access | **nexus_dev قائم** (دور التطبيق الوحيد — compose/development.py) |
| Migration Role | Schema Changes | مستقبلي ("فصل صلاحيات Migrations عند الحاجة" — §9.3) |
| Read-Only Role | Read-Only Access | مستقبلي بقرار |
| Testing Role | Test Environment Operations | مستقبلي — الاختبار حالياً بلا خادم (:memory:) |

### 2) قواعد الأمن الست (§9.3) — حالة كل قاعدة

1. عدم استخدام Superuser في تشغيل التطبيق → التطبيق يعمل بنexus_dev العادي — لا superuser بالتكوين القائم **ملتزم** · 2. عدم مشاركة حساب Administrator مع التطبيق → لا حساب Admin أصلاً **ملتزم بالغياب** · 3. فصل صلاحيات Migrations عند الحاجة → Migration Role مستقبلي (نطاقه بقرار ADR-1386) **مكمل بقرار** · 4. مراجعة صلاحيات Schema وTables وSequences → مراجعة مستقبلية عند أول بيئة مشتركة **معلقة** · 5. كلمات مرور قوية أو مصادقة مناسبة → change-me-local-only تطوير فقط + إلزامية الإنتاج من البيئة **مكمل بقرار إنتاج** · 6. مراجعة الوصول دورياً → سياسة دورية مستقبلية (مراحل Security/Operations) **معلقة**.

**"يجب تحديد التصميم النهائي للصلاحيات وفق بيئة التشغيل وسياسة الأمن"** (حرفياً) — تصميم الأدوار النهائي: ADR-1386 (Proposed) + ADR-1397 (Access Policy — Pending).

### 3) الحدود

لا إنشاء Users أو Roles (§25 حصراً — بندا "إنشاء Database Users" و"إنشاء Database Roles") · لا تعديل nexus_dev القائم.

## الاعتماديات

[naming-convention.md](naming-convention.md) · [security-specification.md](security-specification.md) · قراري ADR-1386/1397 · BE-016 (المبدأ الحاكم — Backend مصدر الحقيقة).

## معايير القبول

AC-08 (أدوار قاعدة البيانات معرفة) — الخمسة والست بالحالة الفعلية — تخفيف Uncontrolled Database Access (**Critical**).

## المراجع

- [../backend/backend-security-specification.md](../backend/backend-security-specification.md) — BE-016 (المتمم) · [database-readiness-report.md](database-readiness-report.md).
