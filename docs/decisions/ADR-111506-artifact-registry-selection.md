# ADR-111506: اختيار سجل الـArtifacts (Artifact Registry Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111506 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §24 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## السياق (Context)

§9.1 الخيارات الأربعة (GHCR · Docker Hub · Cloud Registry · Self-Hosted OCI) والمعايير التسعة (Security وAccess Control **Critical**) — **والحرفية الحاكمة: "لا يتم اختيار Registry قبل تحديد Hosting Strategy والقيود الأمنية والتشغيلية"** — والجسد: صفر Registry منشأ (فحص آلي — §28).

## بيان المشكلة (Problem)

أي Registry يُعتمد للتخزين؟

## محددات القرار (Decision Drivers)

الحرفية (Hosting Strategy أولاً) · المعايير التسعة (Critical ×2) · الجسد (صفر) · §28.

## البدائل (Options)

1. **GHCR فوراً** — مرفوض: الحرفية صريحة ("لا يتم اختيار Registry قبل تحديد Hosting Strategy") — و§28.
2. **Self-Hosted فوراً** — مرفوض: التكلفة التشغيلية بلا حاجة موثقة (نمط "Private Registry إلا إذا ظهرت حاجة" — سلف DEP-014).
3. **Docker Hub العام** — مرفوض: Access Control Critical — صور المنصة حكومية حساسة.

## القرار المقترح (Proposed Decision)

تأجيل **الاختيار** بقرار معتمد بعد تحديد Hosting Strategy والقيود الأمنية والتشغيلية (الحرفية حرفياً) — والمرجح نمطاً GHCR اتساقاً مع البنية (Actions فعلياً) — والمعايير التسعة إطار التقييم — والتخزين المؤقت (CI Artifacts) بقرارات CI — التفصيل: [D-111505](../engineering/development-environment/cicd/registry-evaluation.md).

## العواقب (Consequences)

إيجابية: الاختيار مبني على الاستضافة الفعلية — لا شهرة. سلبية: بلا Registry — Stage 2 مؤجلة بالتدرج.

## المخاطر (Risks)

Unverified Images (§27) — التقييم والتحقق تعالجان.

## الأثر الأمني (Security Impact)

Security وAccess Control Critical — لا Registry عام للمنصة.

## الأثر التشغيلي (Operational Impact)

صفر أعباء — الاختيار بعد Hosting.

## الأثر على الاختبار (Testing Impact)

Artifact Verification بالترقية (§11.2) — البوابة مستقبلية.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111505](../engineering/development-environment/cicd/registry-evaluation.md).
