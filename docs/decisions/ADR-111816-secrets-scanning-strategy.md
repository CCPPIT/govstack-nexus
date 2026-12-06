# ADR-111816: اعتماد استراتيجية مسح الأسرار (Secrets Scanning Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111816 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## السياق (Context)

المرشحون الأربعة (Gitleaks · detect-secrets · TruffleHog · TLS assessment) والمجالات الحادية عشرية — **"أي Secret يتم اكتشافه يجب التعامل معه كاحتمال تعرض حقيقي، وتقييم الحاجة إلى إلغائه أو تدويره وفق إجراء معتمد"** — **والجسد الحي**: صفر أسرار فعلياً (الفحص الآلي — قاعدة الصفر السلفية) وأمثلة .env آمنة ×3 — والاتساق السلفي (المحظورات الستة D-111513 · Secret Exposure §27).

## بيان المشكلة (Problem Statement)

هل يُشغل مسح أسرار الآن أم تُعتمد الاستراتيجية توثيقياً؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (احتمال تعرض حقيقي) · الجسد (صفر أسرار) · خارج النطاق (تثبيت أدوات · ادعاء نتائج) · الاتساق السلفي.

## البدائل (Options Considered)

1. **تشغيل Gitleaks فوراً** — مرفوض: تثبيت وتشغيل أدوات خارج النطاق و"ادعاء نتائج فحص".
2. **تجاهل المسح لغياب الأسرار** — مرفوض: الصفر الحي ليس ضمانة مستقبلية والمجالات الحادية عشرية تتطلب آلية.
3. **اعتماد الاستراتيجية والدورة توثيقياً** — مقبول: الحرفية تحكم أي اكتشاف مستقبلي.

## القرار (Decision) والمسوغة (Rationale)

اعتماد استراتيجية المسح توثيقياً (Secret Scanning أول ملف الـPipeline) — والحرفية الحاكمة تحكم كل اكتشاف (تقييم الإلغاء أو التدوير وفق إجراء معتمد) — التفصيل: [../security-testing/secrets-cryptographic-test-specification.md](../security-testing/secrets-cryptographic-test-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: أي اكتشاف مستقبلي يعامل كاحتمال تعرض حقيقي. سلبية: بلا مسح آلي حالي — الصفر بالفحص اليدوي الموثق.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا تثبيت — قاعدة الصفر الحية مستمرة.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-testing/secrets-cryptographic-test-specification.md](../security-testing/secrets-cryptographic-test-specification.md).
