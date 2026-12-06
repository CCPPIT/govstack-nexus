# ADR-11209: كشف انحراف التكوين (Configuration Drift Detection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11209 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## السياق (Context)

§17 الأمثلة الخمسة (Staging عن المرجع · Endpoint غير مسجل · Debug ببيئة غير تطويرية · متغير غير موثق · إصدار غير معتمد) والآليات الخمس (Configuration Validation · CI Checks · Infrastructure as Code · Configuration Audit · Deployment Policy Checks) و"يمكن تنفيذ ذلك مستقبلاً" — والجسد: DEBUG=False غير التطويرية محكوم فعلاً · السجل المرجع للتوثيق · ci.yml نمط CI Checks — وConfiguration Drift (High) — و§24.

## بيان المشكلة (Problem)

أي استراتيجية كشف انحراف تُعتمد قبل الأتمتة؟

## محددات القرار (Decision Drivers)

الحرفية (مستقبلاً) · الأمثلة الخمسة مرجعاً · الآليات الخمس · High الحرفي · §24.

## البدائل (Options)

1. **أداة كشف آلية الآن** — مرفوض: "مستقبلاً" حرفياً + §24 — بقرار معتمد.
2. **المرجع غير موثق (حكم شخصي)** — مرفوض: "المرجع المعتمد" = السجل — الحكم الذاتي انحراف.
3. **بلا آلية إطلاقاً** — مرفوض: High صريح — الآليات إلزامية معياراً.

## القرار المقترح (Proposed Decision)

استراتيجية **المرجع-المعتمد**: المرجع = السجل (CFG-005/014) + settings الملتزمة + القالب — والأمثلة الخمسة قائمة كشف مرجعية — والآليات الخمس تفعَل تدرجياً بقرارات (التحقق أولاً ثم CI ثم Audit) — والمثال المحكوم فعلاً (Debug) يظل فحصاً مستمراً بالفاحص — التفصيل: [CFG-013](../engineering/development-environment/configuration/configuration-drift-detection.md).

## العواقب (Consequences)

إيجابية: تعريف انحراف موضوعي (بالمعتمد لا الشخصي). سلبية: بلا كشف آلي شامل — التدرج بقرارات.

## المخاطر (Risks)

Configuration Drift (High — §23) — Automated Auditing تعالج بالتدرج.

## الأثر الأمني (Security Impact)

Endpoint غير مسجل ومتغير غير موثق أنماط تسريب مبكرة — الكشف يسبقها.

## الأثر التشغيلي (Operational Impact)

فاحصات المراحل الحالية أول آليات الكشف — نمطاً.

## الأثر على الاختبار (Testing Impact)

فحص DEBUG/testing مستمر آلياً — مثال منفذ.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [CFG-013](../engineering/development-environment/configuration/configuration-drift-detection.md).
