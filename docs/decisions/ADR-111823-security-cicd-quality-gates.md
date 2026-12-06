# ADR-111823: تأجيل بوابات الجودة الأمنية بالـCI/CD (Security CI/CD Quality Gates)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111823 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## السياق (Context)

سياسة البوابة الخمسية والبروفايلات الستة — **"يجب تحديد قواعد الاستثناءات وصلاحية قبول المخاطر بصورة رسمية"** — **والجسد الحي**: ci.yml الوحيد المجمد (لا security workflow — فحص آلي) وصفر أدوات مثبتة — والاتساق السلفي (Quality Gates السلفية D-111413).

## بيان المشكلة (Problem Statement)

هل تُفعّل بوابات أمنية بالـCI الآن أم تُوثق السياسة؟

## محددات القرار (Decision Drivers)

خارج النطاق (تعديل CI/CD حرفياً) · البوابة الخمسية · البروفايلات الستة · ci.yml المجمد.

## البدائل (Options Considered)

1. **إضافة security job بci.yml** — مرفوض: "تعديل ملفات CI/CD" حرفياً خارج النطاق وci.yml مجمد.
2. **بوابات بلا سياسة استثناءات** — مرفوض: الحرفية تطلب قواعد الاستثناءات رسمياً.
3. **توثيق السياسة والبروفايلات بلا تفعيل** — مقبول: البوابات جاهزة عند أول تفعيل مصرح.

## القرار (Decision) والمسوغة (Rationale)

توثيق سياسة البوابة والبروفايلات الستة — وتأجيل أي تفعيل بci.yml بقرار معتمد بعد الاعتماد — والسياسة تتكامل مع Quality Gates السلفية دون تكرار — التفصيل: [../security-testing/security-testing-strategy.md](../security-testing/security-testing-strategy.md).

## العواقب الأمنية (Security Consequences)

إيجابية: أي تفعيل مستقبلي محكوم بالسياسة والاستثناءات الرسمية. سلبية: بلا بوابات منفذة — الـCI الحي كما هو.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — ci.yml كما هو حرفياً — الفحص الآلي يثبت الوحد.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-testing/security-testing-strategy.md](../security-testing/security-testing-strategy.md).
