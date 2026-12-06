# ADR-111203: استراتيجية اختبار المكونات (Component Testing Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111203 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## السياق (Context)

§5.3 التركيز الثماني (Rendering · User Interactions · Validation · Loading States · Error States · Empty States · Accessibility · Permission-Based Visibility) والأمثلة الثمانية — والجسد الحي: **صفر اختبارات مكونات** (RTL غير مثبت — فحص آلي — والمكونات القائمة 26 ملفاً بsrc) — و§27: تثبيت أدوات وكتابة اختبارات محظور.

## بيان المشكلة (Problem)

أي استراتيجية مكونات تُعتمد ومتى؟

## محددات القرار (Decision Drivers)

التركيز الثماني · الجسد (صفر حالياً) · §5.1 الحرفية (التوافق مع الإصدارات) · §27.

## البدائل (Options)

1. **RTL الآن** — مرفوض: §27 (التثبيت والكتابة محظوران) — بقرار بعد البوابة.
2. **Snapshot Tests شاملة** — مرفوض: هشاشة وقيمة منخفضة — يخالف التركيز السلوكي الثماني.
3. **بلا مكونات للأبد** — مرفوض: §5.3 صريح — واجهة المنصة تحتاجها.

## القرار المقترح (Proposed Decision)

استراتيجية **السلوك-لا-الشكل**: React Testing Library المرشحة (من منظور سلوك المستخدم — التركيز الثماني) — تفعيلها بقرار معتمد بعد تقييم التوافق (§5.1) — والبداية بالمكونات الحرجة (الأمثلة الثمانية نمطاً) — وPermission-Based Visibility متسقة مع الحرفية الأمنية (D-111209 — الرفض من Backend لا الواجهة) — التفصيل: [D-111203](../engineering/development-environment/testing/frontend-testing-specification.md).

## العواقب (Consequences)

إيجابية: مسار مكونات موثق — لا snapshot هش. سلبية: بلا تغطية مكونات — الفجوة بقرارها.

## المخاطر (Risks)

Toolchain Complexity (§26) — RTL دور محدد لا شهرة.

## الأثر الأمني (Security Impact)

الرؤية بالصلاحيات معيار — لا بديلاً عن رفض Backend.

## الأثر التشغيلي (Operational Impact)

لا أعباء قبل القرار — turbo test كما هو.

## الأثر على الاختبار (Testing Impact)

L2 طبقة مستقبلية — الهرم يوازنها مع الوحدات.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111203](../engineering/development-environment/testing/frontend-testing-specification.md).
