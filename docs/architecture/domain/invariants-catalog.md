# فهرس قواعد الأعمال الثابتة (Business Invariants Catalog)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | فهرس الثوابت التي لا تُنتهك داخل نطاق النموذج — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.6-DOC-08 |
| **الخرج المرتبط** | DA-008 — Business Invariants Catalog |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.6 — هندسة طبقات Domain وApplication |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

توثيق الثوابت **المنفذة فعلاً** في المجال (المستخرجة من الكود — لا مثاليات مُخترعة)، وسياسة إدخال الثوابت المستقبلية.

## النطاق

- **يشمل:** فهرس الثوابت المنفذة، آلية الفرض، سياسة الإدخال.
- **لا يشمل:** قواعد سياقات غير منفذة (أمثلة §6.4 توضيحية فقط).

## التفاصيل التقنية

### 1) الثوابت المنفذة (identity_access — من الكود الفعلي)

| # | الثابت | آلية الفرض | المخالفة |
|---|---|---|---|
| INV-IA-01 | كلمة المرور: ≥8 محارف + رقم + حرف كبير | PasswordPolicy.validate → قائمة مخالفات | ValidationError (422, details) |
| INV-IA-02 | البريد بتنسيق صالح | EmailAddress (post_init) | InvalidEmailError → 422 |
| INV-IA-03 | الاسم الكامل: أول/أخير بحروف صالحة | FullName (post_init) | InvalidFullNameError → 422 |
| INV-IA-04 | بريد المستخدم **فريد** عالمياً | exists_by_email قبل الإنشاء (Application) | ConflictError → 409 |
| INV-IA-05 | حالة الحساب من المجموعة المعتمدة | UserStatus enum | لا حالة خارجها |
| INV-IA-06 | الحساب الجديد يبدأ pending_activation | User.register (مصنع) | لا إنشاء بحالة أخرى |

### 2) سياسة إدخال الثوابت المستقبلية

1. الثابت يدخل هذا الفهرس **قبل** تنفيذه في الكود (موثق بمصدره: متطلب معتمد).
2. موضع الفرض: كائن القيمة/المصنع أولاً، الجذر للثوابت العابرة، Domain Service للعابرة للكيانات.
3. كل ثابت مقترن باختبار وحدة يثبت رفض المخالفة.
4. أمثلة الخطة §6.4 (اسم غير فارغ/إصدار غير صالح/Blueprint غير مستوفٍ) **توضيحية** — تُستخرج النهائية من متطلبات المنتج المعتمدة (§6.4 حرفياً).

## الاعتماديات

- [domain-modeling-standards.md](domain-modeling-standards.md) · [aggregate-standards.md](aggregate-standards.md).
- [../../validation/phase-10.6-validation-report.md](../../validation/phase-10.6-validation-report.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| توثيق Business Invariants | فهرس الثوابت المنفذة بآلياتها + سياسة الإدخال |

## المراجع

1. خطة MVB-PH10.6 (§6.4).
2. [../../../apps/backend/modules/identity_access/domain/services/password_policy.py](../../../apps/backend/modules/identity_access/domain/services/password_policy.py).
