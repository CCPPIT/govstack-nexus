# ADR-11199: استراتيجية فصل البيئات (Environment Separation Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11199 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## السياق (Context)

§5.1 البيئات الخمس (Development · Testing · CI · Staging · Production) والمتطلبات الستة والقاعدة الحرجة: **"يمنع استخدام Production Secrets أو Production Database داخل بيئة التطوير أو الاختبار"** — والجسد: settings ×4 (بلا **staging.py** — فجوة موثقة) + :memory: + قوالب ×3 + ci.yml — و§24: تعديل Django Settings محظور.

## بيان المشكلة (Problem)

أي استراتيجية فصل بيئات تُعتمد وكيف تُغلق فجوة Staging؟

## محددات القرار (Decision Drivers)

القاعدة الحرجة (مطلقة) · الخماسية · الفجوة الموثقة · الحرفية §7.1 ("مراجعتها مع بنية Django الفعلية قبل إنشائها") · §24.

## البدائل (Options)

1. **إنشاء staging.py الآن** — مرفوض: §24 (تعديل Settings) — التنفيذ بقرار معتمد بعد البوابة.
2. **بيئة موحدة لكل الأغراض** — مرفوض: القاعدة الحرجة والخماسية — فصل صريح.
3. **استخدام أسرار إنتاج بالتطوير "للواقعية"** — مرفوض: القاعدة الحرجة مطلقة — Environment Mixing Critical.

## القرار المقترح (Proposed Decision)

استراتيجية **الخماسية-المنفصلة**: خمس بيئات رسمية لكل منها الستة (Config · DB · Credentials · Logging · Security · Endpoints) — الثلاثة القائمة منفذة بالجسد — وstaging.py يُنشأ بقرار معتمد (ملزم بالحرفية §7.1) — والقاعدة الحرجة قيد مطلق عبر كل البيئات — التفصيل: [CFG-002](../engineering/development-environment/configuration/environment-separation-specification.md).

## العواقب (Consequences)

إيجابية: الإطار الرسمي موحد عبر ثلاث مراحل متتالية. سلبية: بيئة Staging بلا وحدة — الفجوة بقرارها.

## المخاطر (Risks)

Environment Mixing (**Critical — §23**) — Isolation والفصل يعالجان.

## الأثر الأمني (Security Impact)

القاعدة الحرجة هي القرار — صفر اختراق بيئي.

## الأثر التشغيلي (Operational Impact)

الجسد القائم يعمل — الامتداد بقرار.

## الأثر على الاختبار (Testing Impact)

testing.py معزول جذرياً (:memory: · DEBUG=False · بلا أسرار).

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [CFG-002](../engineering/development-environment/configuration/environment-separation-specification.md).
