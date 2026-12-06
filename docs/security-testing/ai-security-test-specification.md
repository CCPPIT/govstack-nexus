# مواصفات اختبار أمن الذكاء الاصطناعي — AI Security Test Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | أمن الذكاء الاصطناعي (D-111821 — §25) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111821 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق اختبار آمنة المكونات المرتبطة بالذكاء الاصطناعي "عند وجودها" (§25) — بجرد فعلي.

## النطاق

السطح الثلاثي · المجالات الخمسة · المرجعان.

## التفاصيل التقنية

### 1) سطح الهجوم والمجالات (§25 — الثلاثي والخماسي)

Prompt Injection · Insecure Output Handling · Model or Tool Misuse — والمجالات الخمسة: Prompt Injection Resistance · Insecure Output Handling · Model Behavior Boundaries · Tool and Function Calling Security · Data Leakage through AI Interfaces — **والجسد الحي (الجرد الدقيق)**: **صفر LLM Runtime فعلياً** (صفر تكامل فعلي — فحص آلي) — وintegrations/ai سلفية ×README (policies · evaluations · knowledge · schemas — سلاسل ADR-111501..504 — لا flip) — والوكلاء المعلنون سلفياً (نمطاً — الأذونات ضمنية بتقديم الاستدعاء — D-111201).

### 2) المرجعان (§25.3) والاتساق

**"يجب الاستفادة من OWASP Top 10 for LLM Applications وMITRE ATLAS عند بناء هذه القدرات"** — متسقة حرفياً مع سلاسل أمن الذكاء الاصطناعي السلفية (D-111715 الأمن الصفري التشغيلي · D-111215 الاتجاه الأمني — لا flip) — والسطح المقابل لمخاطر السلف (Insecure Output Handling وTool Misuse نمط D-111715 — لا flip) — والاختبار عند أول تكامل فعلي (بوابة النطاق — لا flip).

## الاعتماديات

[../../integrations/ai/policies/README.md](../../integrations/ai/policies/README.md) — الحي السلفي · [fuzz-testing-specification.md](fuzz-testing-specification.md) — D-111820 · قرار ADR-111819.

## معايير القبول

AC-21 (توثيق AI Security Tests) — الثلاثي والخماسي والمرجعان بالجرد الدقيق.

## المراجع

- [../security/government-security-governance.md](../security/government-security-governance.md) — D-111715 · [security-regression-test-strategy.md](security-regression-test-strategy.md) — D-111822 · قرار ADR-111819.
