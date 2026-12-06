# ADR-111104: سياسة صرامة TypeScript (TypeScript Strictness Policy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111104 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) — **حالة §16 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## السياق (Context)

§6.4 الخيارات الثمانية والحرفية: **"يجب تقييم التوافق مع المكتبات الحالية وعبء ترحيل الكود قبل فرض جميع الخيارات"** — والجسد: packages/typescript-config/base.json بـ **strict + noUncheckedIndexedAccess + noUnusedLocals + noUnusedParameters + noFallthroughCasesInSwitch** (5 من 8 — strict يشمل noImplicitAny وstrictNullChecks) — و**exactOptionalPropertyTypes غير مفعلة** — و§20: لا تعديل tsconfig.

## بيان المشكلة (Problem)

أي سياسة صرامة تُعتمد فوق الخمسة المفعلة؟

## محددات القرار (Decision Drivers)

الحرفية (التقييم قبل فرض الكل) · الخمسة القائمة · Strict Typing Migration Cost (§19) · §20.

## البدائل (Options)

1. **تفعيل exactOptionalPropertyTypes فوراً** — مرفوض: §20 (لا تعديل) + الحرفية (تقييم العبء أولاً).
2. **تخفيف الصرامة (إيقاف noUnused*)** — مرفوض: المفعل نمط معتمد — تراجع بلا مبرر.
3. **بلا سياسة صرامة** — مرفوض: §6.4 صريح — "يوصى بتقييم تفعيل Strict Mode" منفذ فعلاً.

## القرار المقترح (Proposed Decision)

سياسة **الخمسة-الثابتة-والتقييم-المعلق**: الخمسة المفعلة (strict + الثلاثة المنفردة + noUnchecked) معيار ثابت لا يخفف — وexactOptionalPropertyTypes تفعيلها بعد تقييم التوافق وعبء الترحيل بقرار معتمد (تطبيق تدريجي — §19) — والخط بالCI (QG-03) بقرار ADR-111111 — التفصيل: [CQ-005](../engineering/development-environment/quality/type-safety-policy.md).

## العواقب (Consequences)

إيجابية: الصرامة القائمة معتمدة بلا تراجع — الخيار المتبقي بقراره. سلبية: بلا اكتمال الخيارات — التقييم معلق.

## المخاطر (Risks)

Strict Typing Migration Cost (§19) — "تطبيق تدريجي" يعالج حرفياً.

## الأثر الأمني (Security Impact)

strictNullChecks وnoUnchecked يقللان أنماط الوصول غير الآمنة.

## الأثر التشغيلي (Operational Impact)

tsc عبر turbo كما هو — بلا انقطاع.

## الأثر على الاختبار (Testing Impact)

البناء الحي بالصرامة القائمة — بلا تغيير.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [CQ-005](../engineering/development-environment/quality/type-safety-policy.md).
