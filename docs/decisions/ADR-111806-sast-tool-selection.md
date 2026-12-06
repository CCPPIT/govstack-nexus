# ADR-111806: تأجيل اختيار أداة SAST (SAST Tool Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111806 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## السياق (Context)

المرشحون الخمسة (Semgrep · Bandit · CodeQL · Ruff · ESLint) — **"الأداة لا تضمن اكتشاف جميع الثغرات، ويجب تقييم النتائج يدوياً"** — **والجسد الحي (الجرد الدقيق)**: ruff مثبت وحي (يفحص apps آلياً) وESLint بحزمة الواجهة — وصفر semgrep/bandit/CodeQL مثبتة (§36).

## بيان المشكلة (Problem Statement)

هل تُعتمد أداة SAST أساسية الآن أم يؤجل الاختيار؟

## محددات القرار (Decision Drivers)

خارج النطاق (تثبيت أدوات · تعديل CI/CD) · المرشحون الخمسة · الحرفية (التقييم اليدوي) · ruff الحي.

## البدائل (Options Considered)

1. **تثبيت Semgrep فوراً** — مرفوض: خارج النطاق حرفياً وصفر أدوات أمنية مثبتة يفحصها الآلي.
2. **اعتماد ruff كأداة SAST كاملة** — مرفوض: ruff linter جودة لا محلل ثغرات — توثيق الدور الجديد يحتاج قراراً مستقبلاً.
3. **تأجيل الاختيار بأدوات مرشحة موثقة** — مقبول: يبقي الجسد الحي مجمداً والاختيار مسنداً لاحقاً.

## القرار (Decision) والمسوغة (Rationale)

تأجيل اختيار الأداة الأساسية بقرار معتمد بعد تحديد النطاق والاعتماد — والمرشحون الخمسة موثقون بالمتطلبات الثمانية — وruff/ESLint حيتان بالجرد (بدورهما الحالي المجمد) — التفصيل: [../security-testing/sast-specification.md](../security-testing/sast-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: الاختيار مسند بمتطلبات موثقة — لا ارتباط مبكر بأداة. سلبية: بلا SAST منفذ — لا اكتشاف فعلي.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا تثبيت — الفحص الآلي يثبت الصفر.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-testing/sast-specification.md](../security-testing/sast-specification.md).
