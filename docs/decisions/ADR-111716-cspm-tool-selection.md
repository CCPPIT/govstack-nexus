# ADR-111716: اختيار أداة CSPM (CSPM Tool Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111716 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## السياق (Context)

§14 المخاطر السبعة والمرشحون الخمسة (Checkov · Trivy · Prowler · ScoutSuite · Cloud-native) والحرفية: **"اختيار الأداة يعتمد على مزود السحابة والبنية المعتمدة"** — **والجسد**: صفر موارد سحابية أصلاً (لا Cloud Account — سلف 11.1.16 المجمد — فحص آلي) وصفر CSPM مثبت.

## بيان المشكلة (Problem Statement)

أي أداة CSPM تُعتمد؟

## محددات القرار (Decision Drivers)

الحرفية (يعتمد على المزود والبنية — والمزود PENDING سلفاً — لا flip) · المخاطر السبعة · التقاطع السلفي (Trivy ضمن الأدوات — D-111513 — لا flip) · نمط "لا أداة لمجرد شهرة".

## البدائل (Options Considered)

1. **Prowler/ScoutSuite فوراً** — مرفوض: الحرفية صريحة ("اختيار الأداة يعتمد على مزود السحابة والبنية المعتمدة") — و§27.
2. **بلا فحص إعدادات للأبد** — مرفوض: Publicly Exposed Storage وOverprivileged IAM مخاطر معلنة — والCloud قادم.
3. **أدوات متعددة فوراً** — مرفوض: بلا مزود — والتراكم بلا حاجة.

## القرار (Decision) والمسوغة (Rationale)

تأجيل **الاختيار** بقرار معتمد بعد Hosting Strategy والمزود (الحرفية حرفياً) — والمرشحون الخمسة بالتقييم (Trivy متقاطعة سلفياً نمط الفحص) — والمخاطر السبعة إطار قبول أي إعداد Cloud مستقبلي — التفصيل: [D-111714](../security/cspm-assessment.md).

## العواقب الأمنية (Security Consequences)

إيجابية: الأداة ملائمة للبنية الفعلية — لا فحص شكلي. سلبية: بلا CSPM — لا Cloud أصلاً الآن.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — التفعيل بعد المزود.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [D-111714](../security/cspm-assessment.md).
