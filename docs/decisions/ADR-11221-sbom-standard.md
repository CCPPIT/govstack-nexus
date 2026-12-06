# ADR-11221: معيار SBOM (SBOM Standard)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11221 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## السياق (Context)

§13.1 المعياران: SPDX (Standard for Software Package Data Exchange) وCycloneDX (SBOM and Supply Chain Security Standard) والحرفية: **"يمكن تقييم المعيارين واختيار ما يناسب متطلبات المشروع"** — و§13.2 المعمارية الثلاثية (Frontend/Backend/Container SBOMs → Combined) — و§13.3 المعلومات الثمانية — والجسد: **صفر ملفات SBOM** (فحص آلي — §26: نشر SBOM فعلي محظور) — والمدخلات الثلاثة جاهزة بنيوياً (القفل · pyproject · Dockerfiles).

## بيان المشكلة (Problem)

أي معيار SBOM يُختار ومتى؟

## محددات القرار (Decision Drivers)

الحرفية (التقييم والاختيار) · الثلاثية · المعلومات الثمانية · Critical الحرفي (Supply Chain Compromise) · §26.

## البدائل (Options)

1. **SPDX فوراً** — مرفوض: §26 (نشر SBOM محظور) — الاختيار بقرار بعد البوابة.
2. **CycloneDX فوراً** — مرفوض: التقييم الفعلي معلق — والسياسة الخماسية (§13.4) بقرار.
3. **بلا SBOM للأبد** — مرفوض: فوائد §13 الست صريحة — التدقيق والامتثال يحتاجانه.

## القرار المقترح (Proposed Decision)

اختيار المعيار (SPDX أو CycloneDX) بقرار معتمد بعد تقييم فعلي (الأدوات المرشحة للفحص — ADR-11219 — ونقاط البناء بالCI — DEP-015) — ومعمارية §13.2 الثلاثية نمط التوليد — والمعلومات الثمانية حد أدنى لكل مكون — والسياسة الخماسية (نقاط محددة · ربط بإصدار · ضمن Artifacts · تحديث · فحص) شروطه — التفصيل: [DEP-011](../engineering/development-environment/dependencies/sbom-generation-specification.md).

## العواقب (Consequences)

إيجابية: مسار امتثال موثق جاهز. سلبية: بلا SBOM الآن — الفجوة بقرارها المعلق.

## المخاطر (Risks)

Supply Chain Compromise (**Critical — §25**) — SBOM Analysis من فئات الكشف (§11.1).

## الأثر الأمني (Security Impact)

تحديد المتأثر بثغرة بمستوى المكون — لا بالتخمين.

## الأثر التشغيلي (Operational Impact)

صفر أعباء الآن — التوليد بقرار عند نقاط البناء.

## الأثر على الاختبار (Testing Impact)

SBOM Analysis لا يعدل الحزمة العازلة.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [DEP-011](../engineering/development-environment/dependencies/sbom-generation-specification.md).
