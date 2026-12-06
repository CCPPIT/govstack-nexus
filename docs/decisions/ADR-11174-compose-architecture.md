# ADR-11174: معمارية Compose (Compose Architecture)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11174 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) — **حالة §19 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## السياق (Context)

§6.1 الهيكل المقترح (infrastructure/containers/ بcompose.yaml وdev/test/prod) والحرفية: **"يجب ألا تُنشأ هذه الملفات قبل اعتماد التصميم ومراجعة Repository Architecture"** — والجسد القائم المجمد: `infrastructure/docker/docker-compose.yml` (الخمس — REP-009) — ومرجعية 11.1.6: **"لا يتم اعتماد Docker Compose كخيار نهائي قبل مراجعة Phase 11.1.7"** — و§23: إنشاء compose.yaml محظور.

## بيان المشكلة (Problem)

أي معمارية Compose تُعتمد رسمياً (الهيكل · الملفات · الملامح)؟

## محددات القرار (Decision Drivers)

الحرفية (بلا إنشاء قبل الاعتماد) · الجسد القائم · نموذج الخدمات §6.2 (core/standard/extended) · الملامح §6.3 · مرجعية 11.1.6 (المراجعة تمت — CON-003) · §23.

## البدائل (Options)

1. **إنشاء هيكل containers/ المقترح الآن** — مرفوض: الحرفية و§23 صريحان — بلا اعتماد ولا مراجعة Repository Architecture مسجلة.
2. **اعتماد docker-compose.yml القائم نهائياً كما هو** — مرفوض جزئياً: لا يحقق الملفات البيئية الأربعة ولا Profiles — الامتداد بقرار تنفيذ.
3. **أداة تنسيق بديلة** — مرفوض: compose الخيار المعلن Proposed حرفياً — لا مبرر بديل.

## القرار المقترح (Proposed Decision)

معمارية **التدرج-المعلن**: compose الخيار المعلن (Proposed) — الجسد القائم يتجمد كما هو — الهيكل المقترح (containers/ بملفاته الأربعة وscripts) تصميم مستهدف يُنشأ **بقرار تنفيذ معتمد** بعد البوابة مع مراجعة Repository Architecture المسجلة — والملامح الثلاثة نموذج التشغيل — وهذا القرار يحسم مرجعية 11.1.6 §13.3 بالمراجعة (Proposed — لا flip قبل البوابة) — التفصيل: [CON-003](../engineering/development-environment/containers/compose-design.md).

## العواقب (Consequences)

إيجابية: مسار ترحيل واضح بلا هدم — الحرفية محترمة. سلبية: بلا ملفات بيئية الآن — موثق بالحرفية.

## المخاطر (Risks)

Unnecessary Services (Medium — §22) — الملامح والحرفية ("لا يعني وجود Profile...") تعالجان.

## الأثر الأمني (Security Impact)

ملفات test/prod منفصلة معيار فصل الأمن — SEC-CON-007/008 بقراراتها.

## الأثر التشغيلي (Operational Impact)

أمرا Makefile القائمان يعملان بلا تغيير حتى الترحيل المعتمد.

## الأثر على الاختبار (Testing Impact)

compose.test.yaml مستقبلياً — والفصل الحاسم (:memory:) يبقى الحاكم للاختبار الحي.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [CON-003](../engineering/development-environment/containers/compose-design.md).
