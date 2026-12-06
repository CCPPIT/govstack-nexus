# سياسة مراجعة الكود — Code Review Policy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مراجعة الكود (CQ-009 — الخرج D-111109 · §11) |
| **معرف الوثيقة** | MVB-PH11.1.11-CQ-009 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## الغرض

توثيق حوكمة مراجعة Pull Requests (§11) — المتطلبات العشرة وقائمة CR-001..010 وسياسة الاعتماد — بالحرفية: **"عدد الموافقات المطلوب وسياسة CODEOWNERS يحددان لاحقاً وفق نموذج الحوكمة المعتمد"** — بجرد فعلي للغياب.

## النطاق

متطلبات PR · القائمة العشرية · سياسة الاعتماد · الجسد.

## التفاصيل التقنية

### 1) متطلبات Pull Request (§11.1 — العشرة)

Change Summary · Business or Technical Context · Scope of Change · Architecture Impact · Testing Evidence · Security Impact · Database Migration Impact where applicable · API Contract Impact where applicable · Screenshots for relevant UI changes · Known Limitations — نمط متسق مع سلاسل السلف (تقارير الإكمال تحمل الأدلة والانحرافات).

### 2) قائمة المراجعة (§11.2 — CR-001..010)

CR-001 هل يحقق التغيير المطلوب؟ · CR-002 هل يحترم Architecture Boundaries؟ · CR-003 هل توجد Business Logic في الطبقة الخاطئة؟ · CR-004 هل توجد Security Risks؟ · CR-005 هل تتم معالجة الأخطاء بصورة صحيحة؟ · CR-006 هل تمت إضافة الاختبارات المناسبة؟ · CR-007 هل توجد تغييرات غير ضرورية؟ · CR-008 هل توجد Secrets أو بيانات حساسة؟ · CR-009 هل تمت مراجعة Performance Impact؟ · CR-010 هل التوثيق محدث؟ — والقائمة متقاطعة مع الفاحصات (CR-002/003 آلية جزئياً بفاحص الطبقات · CR-008 آلية جزئياً بفاحصات الأسرار).

### 3) سياسة الاعتماد (§11.3 — بالحرفية)

التغييرات العادية: مراجعة هندسية مناسبة · تغييرات Security: مراجعة من مسؤول أمني مخول · تغييرات Architecture: مراجعة Architecture Owner · تغييرات Database: مراجعة أثر البيانات والترحيلات · تغييرات Governance: مراجعة الجهة المسؤولة — والحرفية: **"عدد الموافقات المطلوب وسياسة CODEOWNERS يحددان لاحقاً وفق نموذج الحوكمة المعتمد"** — والجرد الفعلي: **لا PR Template ولا CODEOWNERS بالمستودع** (فحص آلي — §14: "أهداف محتملة، ولا يعني ذكرها أنها موجودة أو معتمدة") — وإنشاؤهما بقرار (§20: لا تعديل قواعد Branch Protection ولا إنشاء Configuration Files).

### 4) الاستراتيجية المستهدفة

القائمة العشرية معيار كل مراجعة — والقالب (PR Template) والملكية (CODEOWNERS) بعد اعتماد نموذج الحوكمة بقرار — والمواءمة مع أدوار الحوكمة (§20 سلف DEP-001 — "ألا تختفي مسؤولية المراجعة والتوثيق").

## الاعتماديات

[ci-quality-gates-specification.md](ci-quality-gates-specification.md) — CQ-008 · [backend-coding-standards.md](backend-coding-standards.md) — CQ-003 (التوزيع) · قرار ADR-111112.

## معايير القبول

AC-13 (توثيق Code Review Governance) — العشرة والعشرية والسياسة بالحرفية.

## المراجع

- [phase-readiness-report.md](phase-readiness-report.md) — CQ-014 · [../dependencies/dependency-approval-checklist.md](../dependencies/dependency-approval-checklist.md) — نمط المستويات السلفي · قرار ADR-111112.
