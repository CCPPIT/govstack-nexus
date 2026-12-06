# ADR-11122: استراتيجية التطوير على Windows (Windows Development Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11122 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 |

## السياق (Context)

§4.1 الدعم التسعة و§4.2 الحرفية: **"يجب ألا يصبح المشروع مرتبطاً بنظام Windows فقط"** — والهدف الحرفي "Windows Developer Experience مع قابلية تشغيل موثوقة على Linux عند الحاجة".

## بيان المشكلة (Problem)

كيف توفر تجربة Windows كاملة دون غلق باب Linux؟

## محددات القرار (Decision Drivers)

جدول التوافق §4.2 (Supported/subject to setup/Not assumed-Candidate) · أدوات متعددة المنصات · CI على Ubuntu (دليل حي جزئي) · §23.

## البدائل (Alternatives)

1. **ارتباط Windows حصري بأدواته** — مرفوض: يخالف الحرفية §4.2.
2. **مصفوفة CI لنظامين فوراً** — مرفوض: توسعة CI بلا قرار معتمد.
3. **تجاهل Linux** — مرفوض: CI الفعلي Ubuntu يخالفه أصلاً.

## القرار المقترح (Proposed Decision)

استراتيجية ثنائية-قابلة-للنقل: تجربة Windows الأولى بأدوات متعددة المنصات حصراً + جدول التوافق الحرفي كعقد + "CI Execution: Not assumed/Candidate" و"Production Runtime: Not assumed/Candidate" حرفياً — التفصيل: [WSA-002](../engineering/development-environment/workstation/operating-system-architecture.md).

## العواقب (Consequences)

إيجابية: انتقال Linux مفتوح بتكلفة معلومة. سلبية: التحقق Linux فعلياً معلق بقرار.

## المخاطر (Risks)

افتراض توافق دون فحص — يمنعه اشتراط القرار.

## الأثر الأمني (Security Impact)

لا تغيير — الأدوات نفسها بمنصاتها.

## الأثر التشغيلي (Operational Impact)

دليل الدخول الوحيد يعمل بأي منصة مدعومة.

## الأثر على الاختبار (Testing Impact)

CI Ubuntu دليل جزئي مستمر — الاختبارات موحدة الأوامر.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [WSA-002](../engineering/development-environment/workstation/operating-system-architecture.md).
