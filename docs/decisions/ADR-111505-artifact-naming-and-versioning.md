# ADR-111505: تسمية وترقيم الـArtifacts (Artifact Naming and Versioning)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111505 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §24 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## السياق (Context)

§7.3 هوية الـArtifact (الحقول الثلاثة عشر — Artifact ID · Component · Version · Commit SHA · Build ID · Checksum · SBOM Reference) و§7.4 عدم القابلية للتغيير — **والجسد: صفر Artifacts منشأة** — وversion 0.1.0 (المنتج) + ملاحظة الإصدارات الحية (§14.3).

## بيان المشكلة (Problem)

أي سياسة تسمية وترقيم تُعتمد؟

## محددات القرار (Decision Drivers)

الحقول الثلاثة عشر · عدم القابلية للتغيير · SemVer السلفي (CHANGELOG نمطاً) · §28.

## البدائل (Options)

1. **latest كمرجع** — مرفوض: §8.3 حرفياً ("عدم الاعتماد على latest كمرجع وحيد لنسخة إنتاج").
2. **Artifact قابل للاستبدال** — مرفوض: §7.4 صريح ("ألا يتم استبدال محتواه بصمت").
3. **بلا هوية** — مرفوض: CD-009 (Traceability) هدف معلن — والحقول إطارها.

## القرار المقترح (Proposed Decision)

سياسة **الهوية-الثابتة-المرقمة**: الحقول الثلاثة عشر هوية كل Artifact — والنسخ بSemVer (نمط ملاحظة الإصدارات الحية: إصدار المنتج + إصدارات الحزم المستقلة) — وعدم القابلية للتغيير قيد مطلق بعد الاعتماد (الرفض أو الجديد أو إيقاف Promotion — بسجل التدقيق) — والصور بنمط govstack-nexus-<component>:<version> + Digest — التفصيل: [D-111503](../engineering/development-environment/cicd/artifact-management.md).

## العواقب (Consequences)

إيجابية: كل Artifact قابل للتتبع حتى الCommit — لا استبدال صامت. سلبية: بلا Artifacts — البناء بقراراته.

## المخاطر (Risks)

Artifact Replacement (§27) — "Immutable Artifacts" تعالج حرفياً.

## الأثر الأمني (Security Impact)

Checksum وSBOM Reference حقلا أمان — وسلاسل التوريد.

## الأثر التشغيلي (Operational Impact)

الترقيم الحي (0.1.0) نمطاً — أي إصدار رسمي بقرار.

## الأثر على الاختبار (Testing Impact)

Commit SHA يربط النتائج والإصدارات — Traceability كامل.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111503](../engineering/development-environment/cicd/artifact-management.md).
