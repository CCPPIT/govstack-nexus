# ADR-111909: اعتماد إطار هندسة الكشف (Detection Engineering Framework)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111909 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## السياق (Context)

مكونات القاعدة الحادية عشرية ودورة الحياة الثمانية والقواعد DET-001..012 — **"هذه قواعد مقترحة تحتاج إلى ضبطها واختبارها على بيانات واقعية مناسبة"** — والجسد: صفر قواعد منفذة (Detection Rules: NOT IMPLEMENTED).

## بيان المشكلة (Problem Statement)

هل يُعتمد إطار موحد للكشف أم قواعد مخصصة حسب المنصة؟

## محددات القرار (Decision Drivers)

الحرفية (الضبط بالبيانات الواقعية) · المكونات الحادية عشرية · السيناريوهات ST-001..015 السلفية (D-111801) · خارج النطاق (لا منصة).

## البدائل (Options Considered)

1. **قواعد مخصصة لكل منصة مبكراً** — مرفوض: المنصة PENDING (D-111907) والضبط يتطلب بيانات واقعية.
2. **إهمال هندسة الكشف** — مرفوض: "اكتشاف الأنشطة غير الطبيعية أو الخبيثة" نشاط معلن.
3. **اعتماد الإطار والقواعد توثيقياً** — مقبول: المكونات موحدة والدورة محكومة بالاعتماد.

## القرار (Decision) والمسوغة (Rationale)

اعتماد إطار هندسة الكشف (المكونات والدورة والكتالوج) توثيقياً — والضبط والتنفيذ بعد جمع السجلات واعتماد المنصة — التفصيل: [../security-operations/detection-engineering-specification.md](../security-operations/detection-engineering-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: قواعد موحدة القياس (Severity · Confidence · FP) قابلة للنقل بين المنصات. سلبية: بلا كشف فعلي — NOT IMPLEMENTED.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا محرك كشف.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-operations/detection-engineering-specification.md](../security-operations/detection-engineering-specification.md).
