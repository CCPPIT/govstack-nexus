# ADR-111809: اعتماد استراتيجية اختبار أمن الـAPI (API Security Testing Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111809 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## السياق (Context)

مخاطر OWASP API Top 10 العشرية وفئات API-SEC-001..015 وتحقق OpenAPI السباعي — **"أحد أهم أسطح الهجوم في GOVSTACK NEXUS"** — **والجسد الحي**: api-v1.yaml الحية (سلاسل العقود — نمط OpenAPI-first) وapi-standards.md (مغلف الاستجابة) وصفر أدوات API-Auditing مثبتة.

## بيان المشكلة (Problem Statement)

هل يُبنى اختبار أمن API موحد أم لكل نقطة دخول منهج؟

## محددات القرار (Decision Drivers)

الOWASP العشرية · الفئات الخماسية عشرية · العقود الحية · خارج النطاق (تثبيت أدوات) · ST-001..009.

## البدائل (Options Considered)

1. **اختبارات مخصصة لكل endpoint يدوياً** — مرفوض: يفقد الاتساق مع OWASP والفئات الموحدة.
2. **أدوات API-Auditing فوراً** — مرفوض: خارج النطاق والصفر الأدواتي يفحصه الآلي.
3. **استراتيجية موحدة فوق العقود الحية** — مقبول: Schemathesis/ZAP/Prism مرشحة "بحسب نطاق الاختبارات".

## القرار (Decision) والمسوغة (Rationale)

اعتماد استراتيجية موحدة فوق العقود الحية (api-v1.yaml) — والفئات الخماسية عشرية مربوطة بالسيناريوهات — والأدوات مرشحة بلا تثبيت — التفصيل: [../security-testing/api-security-test-specification.md](../security-testing/api-security-test-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: تغطية موحدة للأسطح الأهم مربوطة بالعقود. سلبية: بلا اختبار منفذ — لا نتائج فعلية.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — العقود والمغلف السلفيان مجمدان.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-testing/api-security-test-specification.md](../security-testing/api-security-test-specification.md).
