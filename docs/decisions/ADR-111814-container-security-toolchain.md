# ADR-111814: تأجيل اعتماد منظومة أمن الحاويات (Container Security Toolchain)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111814 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## السياق (Context)

المرشحون الخمسة (Trivy · Grype · Syft · Dockle · Cosign) والمجالات العشرية — **"لا يتم اعتماد أي أداة أو تشغيلها على بيئة فعلية قبل تحديد النطاق"** — **والجسد الفعلي الدقيق**: الصور غير مبنية (صفر Images — سلف 11.1.15) وDockerfiles ×2 القائمان (Minimal Base Images متحققة نمطاً) — والاتساق السلفي (Trivy/Cosign بقرارات D-111504).

## بيان المشكلة (Problem Statement)

هل تُعتمد منظومة فحص حاويات قبل وجود صور؟

## محددات القرار (Decision Drivers)

الجسد (صفر Images) · الحرفية (النطاق أولاً) · خارج النطاق (تثبيت أدوات) · المرشحون الخمسة · Stage 2 السلفي.

## البدائل (Options Considered)

1. **بناء صور وفحصها الآن** — مرفوض: البناء مجمد سلفاً (لا flip) وصفر Images يفحصه الآلي.
2. **تثبيت Trivy وجدولته** — مرفوض: تثبيت أدوات وتعديل CI خارج النطاق.
3. **تأجيل الاعتماد للمنظومة عند أول بناء** — مقبول: المرشحون موثقون والفحص عند أول Image فعلي.

## القرار (Decision) والمسوغة (Rationale)

تأجيل اعتماد المنظومة بقرار معتمد — والمجالات العشرية والمرشحون الخمسة موثقون — والفحص عند أول بناء فعلي (Stage 2 — بقراره السلفي) — التفصيل: [../security-testing/container-security-test-specification.md](../security-testing/container-security-test-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: أي فحص مستقبلي محكوم بالنطاق والمرشحين الموثقين. سلبية: بلا فحص صور فعلي (لا صور أصلاً).

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — Dockerfiles القائمان كما هما — الفحص الآلي يثبت صفر الصور.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-testing/container-security-test-specification.md](../security-testing/container-security-test-specification.md).
