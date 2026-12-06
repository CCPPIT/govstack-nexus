# ADR-111802: تبنّي تصنيف STRIDE كأساس التحليل (STRIDE Adoption)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111802 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## السياق (Context)

الفئات الست (Spoofing · Tampering · Repudiation · Information Disclosure · Denial of Service · Elevation of Privilege) وسيناريوهات المنصة — **"التحقق من الصلاحيات في Backend نفسه"** (سلف D-111209) — **والجسد الحي**: الضوابط مربوطة بقرارات السلف (MFA — D-111703 · Audit الثمانية — D-111718 · Tenant Isolation — D-111721).

## بيان المشكلة (Problem Statement)

هل يُتبنى تصنيف STRIDE أساساً أم تصنيف مخصص؟

## محددات القرار (Decision Drivers)

الاتساق السلفي (ضوابط STRIDE = قرارات 11.1.17) · السيناريوهات ST-001..009 المقترحة · الحرفية (الضوابط قبل الاختبارات).

## البدائل (Options Considered)

1. **تصنيف مخصص حسب المرحلة** — مرفوض: يفقد المقارنة مع المنهجيات الحكومية والمراجعات الخارجية.
2. **STRIDE + PASTA فوراً** — مرفوض: تعقيد بلا حاجة موثقة والنمذجة NOT PERFORMED.
3. **تبنّي STRIDE الست** — مقبول: مقنن وسهل الربط بالضوابط والاختبارات.

## القرار (Decision) والمسوغة (Rationale)

تبنّي STRIDE كأساس تصنيف التهديدات بGOVSTACK NEXUS — والفئات الست مربوطة بضوابط موثقة وسيناريوهات اختبار مقترحة — التفصيل: [../security-testing/stride-analysis.md](../security-testing/stride-analysis.md).

## العواقب الأمنية (Security Consequences)

إيجابية: تصنيف متقن قابل للربط بالاختبارات (Test Design بالدورة). سلبية: بلا تحليل منفذ — NOT PERFORMED.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — التصنيف إطار توثيقي بعد الاعتماد.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-testing/stride-analysis.md](../security-testing/stride-analysis.md).
