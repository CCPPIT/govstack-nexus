# ADR-111819: اعتماد استراتيجية أمن الذكاء الاصطناعي (AI Security Testing Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111819 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## السياق (Context)

سطح الهجوم الثلاثي (Prompt Injection · Insecure Output Handling · Model or Tool Misuse) والمجالات الخمسة — **"يجب الاستفادة من OWASP Top 10 for LLM Applications وMITRE ATLAS عند بناء هذه القدرات"** — **والجسد الحي (الجرد الدقيق)**: صفر LLM Runtime فعلياً وintegrations/ai سلفية ×README — والاتساق السلفي (الأمن الصفري التشغيلي D-111715).

## بيان المشكلة (Problem Statement)

هل تُبنى قدرات اختبار AI قبل أول تكامل فعلي؟

## محددات القرار (Decision Drivers)

الجسد (صفر LLM Runtime) · المرجعان (OWASP LLM · MITRE ATLAS) · الاتساق السلفي (الأذونات الضمنية — D-111201) · خارج النطاق.

## البدائل (Options Considered)

1. **إضافة تكامل LLM للاختبار** — مرفوض: التكامل مجمد سلفاً ("لا يتم تفعيل أي تكامل ذكاء اصطناعي") ويعاكس الأمن الصفري.
2. **إهمال اختبار AI كلياً** — مرفوض: سطح AI من فئات سطح الهجوم العشرية (D-111803).
3. **اعتماد الاستراتيجية تبنياً مستقبلياً** — مقبول: المرجعان موثقان والاختبار عند أول تكامل.

## القرار (Decision) والمسوغة (Rationale)

اعتماد الاستراتيجية بإطار "عند وجودها" — والسطح الثلاثي والمجالات الخمسة والمرجعان موثقون — والاختبار عند أول تكامل فعلي ببوابة النطاق — التفصيل: [../security-testing/ai-security-test-specification.md](../security-testing/ai-security-test-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: أي تكامل مستقبلي يدخل مغطى بالسطح والمجالات. سلبية: بلا اختبار فعلي (لا Runtime أصلاً).

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — integrations/ai كما هي — الفحص الآلي يثبت الصفر.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-testing/ai-security-test-specification.md](../security-testing/ai-security-test-specification.md).
