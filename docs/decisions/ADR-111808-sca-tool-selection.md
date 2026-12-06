# ADR-111808: تأجيل اختيار أداة SCA (SCA Tool Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111808 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## السياق (Context)

المرشحون السبعة (OSV-Scanner · Dependabot · Renovate · npm audit · pip-audit · Trivy · Grype) والمتطلبات الثمانية — **والجسد الحي**: pnpm القفل المجمد (2946 سطراً) والحزم الحية (@nexus/* ×3) و84 py — والاتساق السلفي (OSV وTrivy بالأمن السلفي D-111513 · SBOM بDEP-011).

## بيان المشكلة (Problem Statement)

هل تُشغل أداة SCA الآن أم يؤجل الاختيار؟

## محددات القرار (Decision Drivers)

خارج النطاق (تثبيت أدوات · تعديل CI/CD) · المتطلبات الثمانية · التقاطعات السلفية الموثقة · القفل المجمد.

## البدائل (Options Considered)

1. **تشغيل npm audit / pip-audit فوراً** — مرفوض: تثبيت/تشغيل أدوات أمنية خارج النطاق و"ادعاء نتائج فحص".
2. **تثبيت OSV-Scanner والجدولة** — مرفوض: "تعديل ملفات CI/CD" خارج النطاق وci.yml مجمد.
3. **تأجيل الاختيار بالمتطلبات الثمانية** — مقبول: يوثق التقاطعات السلفية ويحفظ الجسد المجمد.

## القرار (Decision) والمسوغة (Rationale)

تأجيل اختيار أداة SCA بقرار معتمد — والمتطلبات الثمانية والمرشحون السبعة موثقون — والقفل المجمد نمط Dependency Integrity الحي لا يُعدل — التفصيل: [../security-testing/sca-specification.md](../security-testing/sca-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: أي فحص مستقبلي محكوم بالمتطلبات الثمانية والتقاطعات. سلبية: بلا اكتشاف CVE فعلي — لا نتائج مسح.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — القفل والحزم كما هي — الفحص الآلي يثبت الصفر الأدواتي.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-testing/sca-specification.md](../security-testing/sca-specification.md).
