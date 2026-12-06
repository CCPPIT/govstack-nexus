# ADR-11205: أولوية التكوين (Configuration Precedence)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11205 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## السياق (Context)

§12 التدرج التصميمي (Approved Runtime → Environment-Specific → Defaults) والحرفيتان: **"يجب أن تكون الأولوية الفعلية محددة لكل Framework ومصدر إعدادات، وألا تُفترض قاعدة عامة تتعارض مع سلوك Next.js أو Django أو Docker"** و**"تجنب وجود مصادر متعددة لنفس القيمة دون سياسة واضحة"** — والجسد: Django (env فوق defaults — DJANGO_SETTINGS_MODULE) · Next.js (NEXT_PUBLIC_ inline بالbundle وقت البناء — قاعدة إطار) · Compose (environment فوق قيم الصور — التجاوزات المعلنة "داخل شبكة Compose: اسم خدمة القاعدة") — و§24.

## بيان المشكلة (Problem)

أي سياسة أولوية تُعتمد بلا تعارض مع سلوك الأطر؟

## محددات القرار (Decision Drivers)

الحرفيتان (لا قاعدة عامة · لا تعدد بلا سياسة) · سلوك الأطر الثلاثة الفعلي · الجسد المعلن · §24.

## البدائل (Options)

1. **قاعدة أولوية عامة موحدة للجميع** — مرفوض: الحرفية صريحة ("ألا تُفترض قاعدة عامة").
2. **تعدد مصادر لكل قيمة (مرونة)** — مرفوض: "تجنب وجود مصادر متعددة دون سياسة واضحة".
3. **بلا توثيق للأولويات** — مرفوض: "محددة لكل Framework" إلزامية.

## القرار المقترح (Proposed Decision)

سياسة **الأولوية-للإطار**: التدرج التصميمي مرجعاً عاماً ("مثال تصميمي" حرفياً) — والقواعد الفعلية الثلاث موثقة بالجسد (Django env>defaults · Next.js build-time للتشهيلية · Compose environment>image) — وكل قيمة بمصدر واحد معلن — وسياسة أي تعارض جديد توثق بقرار — التفصيل: [CFG-009](../engineering/development-environment/configuration/configuration-precedence-policy.md).

## العواقب (Consequences)

إيجابية: لا سلوك مفاجئ من الأطر — السياسات معلنة. سلبية: بلا توحيد فائق — مقصود بالحرفية.

## المخاطر (Risks)

Configuration Drift (High — §23) — مصدر واحد لكل قيمة يحد الانحراف.

## الأثر الأمني (Security Impact)

مصدر واحد يمنع تسريب عبر تجاوز غير مقصود.

## الأثر التشغيلي (Operational Impact)

سلوك الأطر الثلاثة كما هو — موثق لا مفروض.

## الأثر على الاختبار (Testing Impact)

DJANGO_SETTINGS_MODULE تحكم صريح — testing معزول.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [CFG-009](../engineering/development-environment/configuration/configuration-precedence-policy.md).
