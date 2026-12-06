# ADR-1135: صرامة TypeScript (TypeScript Strictness)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1135 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Proposed** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 |

## السياق (Context)

§9.1 المبادئ الثمانية و§9.2 الإعدادات الست — **والفعلي منفذ مركزياً**: packages/typescript-config/base.json بstrict:true + noUncheckedIndexedAccess + noFallthroughCasesInSwitch + forceConsistentCasingInFileNames، وweb يضيف noPropertyAccessFromIndexSignature، والتحقق الحي: typecheck يمر بكل الحزم — "يتم اعتماد الإعدادات بعد اختبار توافقها مع جميع التطبيقات والحزم" — **والتوافق مثبت فعلياً**.

## بيان المشكلة (Problem)

أي مستوى صرامة يُعتمد رسمياً وكيف يبقى مركزياً؟

## محددات القرار (Decision Drivers)

الإعدادات القائمة المتوافقة فعلياً · §24 (لا تعديل tsconfig) · Avoid Any وRuntime Validation (Zod معلق) بالمبادئ.

## البدائل (Alternatives)

1. **تخفيف strict لسهولة البدء** — مرفوض: يخالف القائم والمبدأ الأول.
2. **إعدادات أشد (exactOptionalPropertyTypes مثلاً) فوراً** — مرفوض: §24 + التطبيق التدريجي بقرار.
3. **tsconfig محلي لكل حزمة** — مرفوض: يكسر Centralize Shared Configuration القائمة.

## القرار المقترح (Proposed Decision)

اعتماد المجموعة القائمة رسمياً (strict + noUncheckedIndexedAccess + noFallthroughCasesInSwitch + forceConsistentCasingInFileNames + noPropertyAccessFromIndexSignature محلياً web) — الميراث المركزي من typescript-config حصراً — أي تشديد لاحق بقرار ومراجعة توافق — التفصيل: [FE-005](../engineering/development-environment/frontend/typescript-standards.md).

## العواقب (Consequences)

إيجابية: قرار مؤسس بتوافق مثبت فعلياً (typecheck حي). سلبية: Runtime Validation (Zod) معلق بقرار مكمل.

## المخاطر (Risks)

Poor Type Safety (High — §23) — القائمة الصارمة تعالجه أصلاً.

## الأثر الأمني (Security Impact)

الأنواع الصارمة تقلل ثغرات السلوك غير المتوقع (مكمل XSS Prevention).

## الأثر التشغيلي (Operational Impact)

خطأ النوع يلتقط محلياً وCI قبل النشر.

## الأثر على الاختبار (Testing Impact)

typecheck بوابة إلزامية حية — توافق الإعدادات مثبت عبر 9 حزم و3 تطبيقات.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [FE-005](../engineering/development-environment/frontend/typescript-standards.md).
