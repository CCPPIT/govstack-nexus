# ADR-11103: استراتيجية توافق Linux (Linux Compatibility Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11103 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 |

## السياق (Context)

§5.1 حرفياً: "مع تصميم المشروع بحيث لا يعتمد على خصائص Windows وحدها" — Portability مبدأ معتمد (§2) — وCI يشتغل ببيئات Ubuntu (python 3.12 · node 20) فعلياً.

## بيان المشكلة (Problem)

كيف يبقى المشروع قابلاً للتشغيل خارج Windows دون بناء مسار Linux موازٍ غير مدعوم الآن؟

## محددات القرار (Decision Drivers)

Portability (§2) · أدوات متعددة المنصات أصلاً · CI كدليل جزئي على قابلية النقل · §21 (لا تنفيذ توافق فعلي الآن).

## البدائل (Alternatives)

1. **تجاهل Linux كلياً** — مرفوض: يهدم Portability ويخالف CI الفعلي (Ubuntu runner).
2. **مصفوفة CI لنظامين فوراً** — مرفوض: توسعة CI بلا قرار معتمد (§21).
3. **قصر المشروع على Windows بأدوات خاصة به** — مرفوض: يكسر حرفية "لا يعتمد على خصائص Windows وحدها".

## القرار المقترح (Proposed Decision)

سياسة توافق سلبية-نشطة: أدوات متعددة المنصات حصراً (Node · Python · Git · Docker) · سكربتات PowerShell قابلة للتشغيل عبر PowerShell Core عند الحاجة · مسارات قياسية · **أي تحقق فعلي لتشغيل Linux يتطلب قراراً معتمداً أولاً** — التفصيل: [DEA-002](../engineering/development-environment/workstation-architecture.md).

## العواقب (Consequences)

إيجابية: بقاء خيار الانتقال مفتوحاً بتكلفة معلومة. سلبية: بقاء التوافق نظرياً حتى أول تحقق معتمد.

## المخاطر (Risks)

افتراض توافق دون فحص — يمنعه اشتراط القرار المسبق.

## الأثر الأمني (Security Impact)

لا تغيير — الأدوات نفسها بمنصاتها المختلفة.

## الأثر التشغيلي (Operational Impact)

مستخدم Linux مستقبلي يدخل عبر نفس التوثيق بعد قرار تمكين.

## الأثر على الاختبار (Testing Impact)

CI الفعلي (Ubuntu) يعد دليلاً جزئياً مستمراً على قابلية النقل.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [DEA-002](../engineering/development-environment/workstation-architecture.md).
