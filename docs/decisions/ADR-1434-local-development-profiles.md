# ADR-1434: ملامح التطوير المحلية (Local Development Profiles)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1434 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Proposed** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## السياق (Context)

§19 الملامح الثلاثة والتوصية: **"التوصية المبدئية هي البدء بتقييم Profile A ثم إضافة الخدمات عند ظهور Use Cases حقيقية"** — **والقائم**: compose الخمسة (أقرب لC ناقصاً Email/Storage/Mock) — لكن الاختبار بلا أي حاوية (:memory: + EAGER — Lightweight) — و§24: لا compose جديد ولا ملفات profiles.

## بيان المشكلة (Problem)

أي ملف تطوير يُعتمد رسمياً وكيف تُطبق التوصية على وضع قائم يتجاوزها؟

## محددات القرار (Decision Drivers)

التوصية الحرفية (A أولاً) · الجسد الفعلي (الخمس المعلنة) · §24 (لا تعديل) · Excessive Consumption (Medium) · اختبار بلا خدمات (العزل الحقيقي).

## البدائل (Alternatives)

1. **اعتماد C (القائم) رسمياً** — مرفوض: يخالف التوصية الحرفية — الاعتماد الرسمي يتبع الحاجة.
2. **إيقاف redis/celery فوراً** — مرفوض: §24 + إعلان معتمد — لا إيقاف غير مصرح.
3. **ملفات compose منفصلة (compose.profiles)** — مرفوض: §24 (إنشاء ملفات) — بقرار 11.1.7.

## القرار المقترح (Proposed Decision)

اعتماد **A للتنمية اليومية وC للتفعيل** فلسفةً موحدة: التوصية الحرفية (A أولاً ثم الحاجة) معيار الاعتماد الرسمي — والخمس المعلنة تظل متاحة كما هي (بلا إيقاف — §24) بوصفها بيئة التفعيل الجاهزة — وملفات profiles المفصولة (إن أوجدها التطبيق) بقرار مع 11.1.7 — والاختبار يبقى خارج الأ"profiles" كلياً — التفصيل: [LS-016](../engineering/development-environment/local-services/development-profiles.md).

## العواقب (Consequences)

إيجابية: التوصية محترمة سياسياً — الوضع القائم مبرر بوصفه جاهزية لا استهلاكاً إلزامياً. سلبية: التمييز العملي (A vs C) بقرار 11.1.7 — الموثق هنا.

## المخاطر (Risks)

Excessive Resource Consumption (Medium) — A-أولاً يقلل الاستخدام الفعلي.

## الأثر الأمني (Security Impact)

خدمات أقل مشغلة = سطح أقل — متسق مع LS-013.

## الأثر التشغيلي (Operational Impact)

الخدمات الانتقائية بcompose متاحة اليوم (docker compose up service) — بلا تعديل.

## الأثر على الاختبار (Testing Impact)

الحزمة بلا حاويات — Lightweight حرفياً — شاهدها 22 passed.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LS-016](../engineering/development-environment/local-services/development-profiles.md).
