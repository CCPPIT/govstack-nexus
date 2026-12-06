# ADR-111605: معمارية التخزين (Storage Architecture)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111605 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## السياق (Context)

§9.1 الفئات الست و§9.3 الخيارات الأربعة و§9.4 المتطلبات الحادية عشرية — **والحرفية الحاكمة: "لا ينبغي تخزين ملفات المستخدمين داخل Application Container Filesystem باعتباره تخزيناً دائماً"** — **والجسد الحي**: volumes بcompose للحاويات (نمط dev — سلف CON) وinfrastructure/storage/README سلفية و**صفر Object Storage فعلي** (لا S3 ولا MinIO — §27).

## بيان المشكلة (Problem)

أي معمارية تخزين تُعتمد بلا تخزين دائم داخل الحاويات؟

## محددات القرار (Decision Drivers)

الحرفية (لا Container Filesystem دائم) · الفئات الست · المتطلبات (Private by Default · Encryption · Versioning) · §27.

## البدائل (Options)

1. **تخزين داخل الحاويات دائماً** — مرفوض: الحرفية صريحة ("لا ينبغي تخزين... باعتباره تخزيناً دائماً") — وفقدان عند إعادة البناء.
2. **Object Storage فعلي الآن** — مرفوض: §27 ("إنشاء Object Storage" محظور).
3. **بلا تصميم تخزين** — مرفوض: INF-004 هدف معلن — ومرفقات المنصة (وثائق Building Blocks وEvidence) قادمة.

## القرار المقترح (Proposed Decision)

معمارية **التخزين-المنفصل-الخاص**: Object Storage خارجي (تقييم الخيارات الأربعة بعد Hosting — S3-Compatible المرجح التوافقي نمطاً) بقيود §9.4 الحادية عشرية (Private by Default · Encryption at Rest وin Transit · Retention وLifecycle) — والحرفية قيد مطلق (الحاويات مؤقتة فقط — volumes الحية نمط dev لا إنتاج) — والتفصيل: [D-111605](../engineering/infrastructure/storage-architecture.md).

## العواقب (Consequences)

إيجابية: بيانات المستخدمين خارج الحاويات — ديمومة وحماية. سلبية: بلا تخزين فعلي — التفعيل بقرار.

## المخاطر (Risks)

Public Storage Bucket (§16.3) — "Private-by-Default" تعالج حرفياً.

## الأثر الأمني (Security Impact)

Private by Default والتحقق من الملفات — قيود التخزين.

## الأثر التشغيلي (Operational Impact)

volumes الحية مؤقتة نمطاً — أي تخزين إنتاجي بقرار.

## الأثر على الاختبار (Testing Impact)

Artifacts السلفية نمط المخرجات — والاحتفاظ بسياسات الاختبار (D-111316).

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §28). — التفصيل: [D-111605](../engineering/infrastructure/storage-architecture.md).
