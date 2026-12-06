# ADR-111206: استراتيجية قاعدة بيانات الاختبار (Test Database Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111206 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## السياق (Context)

§7.2 الأربعة والاتجاه الحرفي: **"استخدام PostgreSQL للاختبارات التي تعتمد على خصائص PostgreSQL الفعلية، مع إمكانية استخدام بدائل أسرع لاختبارات لا تعتمد على قاعدة البيانات، بعد تقييم التوافق"** والحرفية الحاكمة: **"لا ينبغي الاعتماد على SQLite وحدها لإثبات صحة سلوك خاص بـ PostgreSQL"** — والجسد الحي: testing.py `":memory:"` (SQLite) + EAGER + MD5 — عزل جذري للوحدات — **والفجوة: لا PostgreSQL integration tests** (لا Testcontainers — §27: تشغيل PostgreSQL Containers محظور).

## بيان المشكلة (Problem)

أي استراتيجية قاعدة اختبار تُعتمد دون خداع SQLite؟

## محددات القرار (Decision Drivers)

الحرفيتان (PG للخصائص الفعلية · SQLite لا تكفي وحدها) · الجسد (:memory: حي للوحدات) · §26 SQLite/PostgreSQL Differences · §27.

## البدائل (Options)

1. **SQLite فقط للأبد** — مرفوض: الحرفية صريحة — سلوك PG الخاص غير ممثل.
2. **PG Container الآن** — مرفوض: §27 (تشغيل Containers محظور) + بلا Docker daemon بالبيئة — بقرار.
3. **Managed Test DB خارجية** — مرفوض: "تحتاج حماية وتكلفة واتصال" حرفياً — بلا حاجة موثقة.

## القرار المقترح (Proposed Decision)

استراتيجية **الطبقتين-المنفصلتين**: الوحدات على :memory: (القائم الحي — "بدائل أسرع لاختبارات لا تعتمد على قاعدة البيانات" حرفياً) — وطبقة PostgreSQL integration tests (Disposable Container أو Dedicated Test DB — "للاختبارات التي تعتمد على خصائص PostgreSQL الفعلية") تُنشأ بقرار معتمد بعد البوابة — وعزل القاعدة السبعة (§7.3) والمطلقة (لا Cleanup لغير قاعدة الاختبار) قيود دائمة — التفصيل: [D-111205](../engineering/development-environment/testing/database-testing-specification.md).

## العواقب (Consequences)

إيجابية: سرعة الوحدات محفوظة + تمثيل PG مستقبلي — بلا خداع. سلبية: بلا اختبار PG فعلي — الفجوة بقرارها.

## المخاطر (Risks)

SQLite/PostgreSQL Differences (§26) — "PostgreSQL Integration Tests" تعالج حرفياً.

## الأثر الأمني (Security Impact)

قاعدة الاختبار معزولة حصراً — لا بيانات حقيقية إطلاقاً.

## الأثر التشغيلي (Operational Impact)

بلا Container runtime قبل القرار — البنية بقرار.

## الأثر على الاختبار (Testing Impact)

22 passed الحية على :memory: — طبقة PG تضاف فوقها لا تحل محلها.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111205](../engineering/development-environment/testing/database-testing-specification.md).
