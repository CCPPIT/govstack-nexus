# ADR-11172: Docker Desktop مقابل الـRuntime البديل (Docker Desktop vs Alternative Runtime)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11172 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) — **حالة §19 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## السياق (Context)

§3.1: Docker Desktop "Windows Container Management Option — **Under Evaluation**" حرفياً — و§14.1 يشترط تقييم "Installation and Licensing Conditions" — و**"لا يُفترض أن WSL2 مفعّل أو أن Docker Desktop مثبت"** (§14.2 حرفياً) — و§23: تثبيت Docker Desktop محظور.

## بيان المشكلة (Problem)

أي حزمة تشغيل على Windows تُعتمد عند وافق التثبيت؟

## محددات القرار (Decision Drivers)

الحالة الحرفية Under Evaluation · الترخيص (شروط استخدام Docker Desktop للمنشآت) · متطلبات WSL2/Hyper-V · PowerShell Compatibility · تكلفة الملكية (معايير LS-019) · §23.

## البدائل (Options)

1. **Docker Desktop (WSL2 backend)** — المرشح الأول: تكامل رسمي وأدوات كاملة — معلّق بالترخيص والقياس.
2. **Docker Desktop (Hyper-V backend)** — بديل للأجهزة بلا WSL2 — أثقل موارد.
3. **Podman Desktop / Rancher Desktop** — مرشحا توافق (docker-compatible) — تقييم ثانوي.
4. **Docker Engine داخل WSL2 يدوياً (بلا Desktop)** — أخف ترخيصاً — أعلى يدوية صيانة.

## القرار المقترح (Proposed Decision)

التقييم الموثق بالبدائل الأربعة **بلا حسم**: الحسم بعد قياس فعلي على جهاز المطوّر (Device Audit — WSA-011.2) ومراجعة الترخيص — وكل حزمة تثبيت بموافقة صريحة — Docker Desktop يظل Under Evaluation حرفياً حتىئذ — التفصيل: [CON-002](../engineering/development-environment/containers/docker-runtime-evaluation.md) و[CON-012](../engineering/development-environment/containers/windows-wsl2-compatibility.md).

## العواقب (Consequences)

إيجابية: قرار مؤسس بالقياس والترخيص لا بالافتراض. سلبية: بلا حزمة معتمدة الآن — موثق بالحرفية.

## المخاطر (Risks)

Docker Resource Consumption (High — §22) — القياس قبل الاعتماد يعالج.

## الأثر الأمني (Security Impact)

حزمة رسمية موثقة المصدر — Supply Chain (SEC-CON-012) معيار الاختيار.

## الأثر التشغيلي (Operational Impact)

أوامر compose موحدة cross-shell مهما اختيرت.

## الأثر على الاختبار (Testing Impact)

صفر أثر — الاختبار بلا حاويات.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [CON-002](../engineering/development-environment/containers/docker-runtime-evaluation.md).
