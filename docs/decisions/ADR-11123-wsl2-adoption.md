# ADR-11123: تبنّي WSL2 (WSL2 Adoption)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11123 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 |

## السياق (Context)

§4.3 حرفياً: **"Decision: WSL2 — PENDING EVALUATION. لا يُفترض أنه ضروري قبل معرفة متطلبات المشروع والجهاز"** — والفوائد الأربع والتحديات الأربع موثقة حرفياً.

## بيان المشكلة (Problem)

هل تُبني بيئة Linux على Windows الآن أم تؤجل، وما شروط التبنّي؟

## محددات القرار (Decision Drivers)

الفوائد/التحديات الحرفية §4.3 · ترابط القرار مع Docker Desktop (WSL2 Requirements — WSA-011) · سؤال DERS-016 المفتوح · §23 (Enabling WSL2 محظور حرفياً).

## البدائل (Alternatives)

1. **تمكين WSL2 الآن** — مرفوض: §23 حرفياً + بلا حاجة مثبتة.
2. **استبعاد WSL2 نهائياً** — مرفوض: يغلق خياراً مرشحاً بفوائد موثقة.
3. **اعتماده ضمن Docker Desktop فوراً** — مرفوض: Docker نفسه Pending Evaluation — ترابط القرارين لا يعتمد أحدهما قبل الآخر.

## القرار المقترح (Proposed Decision)

WSL2 — **PENDING EVALUATION** حرفياً: بلا تمكين وبلا استبعاد — شروط التقييم المستقبلية: موازنة الفوائد الأربع مقابل التحديات الأربع + ربط قرار Docker Desktop + Device Audit + موافقة مستقلة — التفصيل: [WSA-002](../engineering/development-environment/workstation/operating-system-architecture.md).

## العواقب (Consequences)

إيجابية: الحياد موثق والخيار مفتوح بشروط واضحة. سلبية: أدوات Linux-حصراً تبقى غير متاحة محلياً حتى القرار.

## المخاطر (Risks)

تصاعد تعقيد (ملفات مشتركة بين النظامين · Docker networking) — يقيَّد بالتحديات الحرفية عند التقييم.

## الأثر الأمني (Security Impact)

تمكين WSL2 = ميزة نظام تتطلب تقييماً أمنياً ضمن خط الأساس (WSA-013).

## الأثر التشغيلي (Operational Impact)

بلا تغيير تشغيلي الآن — السكربتات الثلاثة واجهة Windows القائمة.

## الأثر على الاختبار (Testing Impact)

لا تغيير — CI Ubuntu يغطي الجانب Linux حياً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [WSA-002](../engineering/development-environment/workstation/operating-system-architecture.md).
