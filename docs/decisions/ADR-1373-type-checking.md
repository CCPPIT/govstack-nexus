# ADR-1373: التحقق من الأنواع (Type Checking)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1373 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§4: "mypy / Pyright — Static Type Checking" و§17 أدوات الجودة — **والقائم**: لا mypy ولا Pyright مثبتة (dev trio = pytest · pytest-django · ruff حصراً) — تلميحات الأنواع قائمة جزئياً بالكود (-> str وغيرها) — و.gitignore يتوقع .mypy_cache — وفجوة "backend Type Checking absent" مسجلة بسجل 11.1.1.

## بيان المشكلة (Problem)

أي أداة أنواع تُعتمد ومتى، دون تثبيت الآن وبتكلفة مدروسة؟

## محددات القرار (Decision Drivers)

الغائبون الحاليون · §25 · "لا تُضاف لمجرد الشيوع" (§7.3) · Compatibility Review (§16.2 حرفياً) — فالتلميحات القائمة جزئياً لا تفرض أداة.

## البدائل (Alternatives)

1. **mypy الآن بstrict** — مرفوض: §25 + تكلفة تبنٍ على 84 ملفاً غير مجهزة — تدريجي بقرار.
2. **Pyright الآن** — مرفوض: نفس البوابة — المقارنة بمعايير §7.2 عند الحسم.
3. **بلا أنواع نهائياً** — مرفوض: التلميحات قائمة جزئياً — الاتجاه معلن.

## القرار المقترح (Proposed Decision)

استراتيجية **التدريج-المعلق**: الأداة (mypy أو Pyright — الحسم بمعايير BE-019) تُعتمد بقرار معتمد بعد Compatibility Review، بالمسار: الأنواع للطبقات الحرجية أولاً (domain/application) ثم التعميم — والتلميحات تستمر إلزامية بالكود الجديد — التفصيل: [BE-015](../engineering/development-environment/backend/code-quality-specification.md).

## العواقب (Consequences)

إيجابية: لا حمل الآن — مسار واضح مدروس. سلبية: فجوة الأنواع مفتوحة (موثقة بسجل الفجوات) — بلا بوابة آلية أنواع.

## المخاطر (Risks)

Dependency Conflicts (High) — أداة بنطاق معلن بعد مراجعة.

## الأثر الأمني (Security Impact)

الأنواع الثابتة تقلل أخطاء الحدود (مدخلات/مخرجات) — مكمل BE-016.

## الأثر التشغيلي (Operational Impact)

لا تغيير بالـCI — بوابة الأنواع تضاف بقرارها.

## الأثر على الاختبار (Testing Impact)

22 اختباراً حياً تغطي جزءاً من قيمة الأنواع سلوكياً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-015](../engineering/development-environment/backend/code-quality-specification.md).
