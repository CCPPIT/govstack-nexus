# ADR-111813: تأجيل اعتماد مسح أمن البنية التحتية (Infrastructure Security Scanning)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111813 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## السياق (Context)

المرشحون الستة (Checkov · Trivy · Prowler · ScoutSuite · OpenSCAP · Cloud-native) والنطاق الحادي عشري — **"لا يتم اعتماد أي أداة أو تشغيلها على بيئة فعلية قبل تحديد النطاق"** — **والجسد الحي**: لا Cloud ولا Firewall ولا IAM فعلياً (§27 سلفاً) وcompose محلي بخمس خدمات — والاتساق السلفي (CSPM "بحسب المزود" — D-111714).

## بيان المشكلة (Problem Statement)

هل تُشغل أداة مسح بنية الآن أم يؤجل الاعتماد؟

## محددات القرار (Decision Drivers)

الحرفية (النطاق أولاً) · خارج النطاق (تشغيل أدوات على مستودع غير مصرح · تعديل Firewall/Cloud) · الجسد الحي المحدود · الاتساق السلفي.

## البدائل (Options Considered)

1. **تشغيل ScoutSuite/Checkov محلياً** — مرفوض: "تشغيل أدوات فحص على مستودع غير محدد أو غير مصرح به" خارج النطاق.
2. **جدولة مسح بci.yml** — مرفوض: "تعديل ملفات CI/CD" خارج النطاق.
3. **تأجيل الاعتماد بالنطاق أولاً** — مقبول: المرشحون الستة موثقون والجسد المجمد محفوظ.

## القرار (Decision) والمسوغة (Rationale)

تأجيل اعتماد أي أداة مسح بنية بقرار معتمد — والنطاق الحادي عشري والمرشحون موثقون — والتحقق عند أول اعتماد بنية سحابية (بقرارها) — التفصيل: [../security-testing/infrastructure-security-test-specification.md](../security-testing/infrastructure-security-test-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: أي مسح مستقبلي محكوم بالنطاق المصرح. سلبية: بلا مسح فعلي — الإعدادات تتحقق آلياً بالمجسد.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — compose وci.yml كما هما — الفحص الآلي يثبت الصفر.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-testing/infrastructure-security-test-specification.md](../security-testing/infrastructure-security-test-specification.md).
