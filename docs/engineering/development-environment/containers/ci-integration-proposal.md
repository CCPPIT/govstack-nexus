# مقترح تكامل التحويل مع CI — CI Integration Proposal

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مقترح CI (CON-014 — الخرج CON-D14 · §16) |
| **معرف الوثيقة** | MVB-PH11.1.7-CON-014 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## الغرض

توثيق مقترح دمج التحويل مع خط CI (§16) — والحرفية الحاكمة: **"لا يجب نشر Image إلى Registry أو بيئة إنتاج دون موافقة وسياسة Release واضحة"** — بجسد خط قائم مجمد.

## النطاق

الخط المرجعي · الجسد القائم · المراحل المستهدفة · سياسة النشر.

## التفاصيل التقنية

### 1) الخط المرجعي (§16 حرفياً)

Git Push → CI Pipeline → (Code Quality → Unit Tests → Integration Tests → Docker Build → Image Scan → Build Validation) — والبناء والفحص والتحقق لاحقاً بقرار اعتماد CI.

### 2) الجسد القائم المجمد (فحص آلي)

`.github/workflows/ci.yml`: Code Quality + Unit Tests (`pytest tests/unit -q`) + فاحص الطبقات (`validate-backend-layers.py`) على Python 3.12 — **بلا أي مرحلة docker** (فحص آلي: صفر mentions) — والتجميد كامل (§23: تعديل ملفات المشروع محظور — لا مرحلة Docker Build تُضاف الآن).

### 3) المراحل المستهدفة (بقرار مستقبلي)

مرحلتا **Docker Build** و**Image Scan** تُضافان بعد اعتماد استراتيجية البناء (CON-013) بقرار CI معتمد — و**Integration Tests** داخل حاويات تقييمها متسق مع الفصل الحاسم (:memory: للاختبار — CON-011: أي integration حاوياتي بقرار مستقل يعدّل عزل testing.py المعتمد).

### 4) سياسة النشر (الحرفية)

**"لا يجب نشر Image إلى Registry أو بيئة إنتاج دون موافقة وسياسة Release واضحة"** — لا Registry حالياً (Future Assessment — CON-002) — وأي نشر مستقبلي: موافقة صريحة + سياسة Release موثقة + Image Scanning سلفاً — والبناء Validation فقط حتىئذ.

## الاعتماديات

[image-build-strategy.md](image-build-strategy.md) · [security-checklist.md](security-checklist.md) — SEC-CON-004 · قرار ADR-11185.

## معايير القبول

AC-18 (توثيق CI Integration) — الخط والجسد والسياسة الحرفية.

## المراجع

- [.github/workflows/ci.yml](../../../../.github/workflows/ci.yml) — الخط القائم · [docker-runtime-evaluation.md](docker-runtime-evaluation.md) — Registry.
