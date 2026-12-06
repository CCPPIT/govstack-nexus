# مواصفات اختبار أمن الملفات والتخزين — File & Object Storage Security Test Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | أمن الملفات (D-111814 — §18) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111814 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق التعامل الآمن مع ملفات المنتجات والوثائق والأدلة الفنية (§18) — والحرفية الحاكمة: **"يجب تحديد سياسة منفصلة للملفات المرفوعة، مع تقييم الحاجة إلى Malware Scanning وContent Disarm and Reconstruction بحسب المخاطر"** — بجرد فعلي.

## النطاق

المجالات العشرية · الحرفية · الجسد.

## التفاصيل التقنية

### 1) مجالات الاختبار (§18 — العشرية)

File Type Validation · File Size Restrictions · Content-Type Verification · Malicious File Detection · Storage Access Authorization · Private Object Access · Download Authorization · File Metadata Handling · Signed URL Expiration · File Retention and Deletion — **متسقة حرفياً مع متطلبات التخزين السلفية (Private by Default · File Type Validation · File Size Limits · Malware Scanning Assessment · Signed URL بنمطاً — §9.4 — D-111605 — لا flip — التقاطعات موثقة)**.

### 2) الحرفية الحاكمة والجسد

**"يجب تحديد سياسة منفصلة للملفات المرفوعة، مع تقييم الحاجة إلى Malware Scanning وContent Disarm and Reconstruction بحسب المخاطر"** — والسيناريوهات المرتبطة (ST-007 Public access to private evidence file → Denied · ST-008 Oversized upload request → Controlled rejection — "مقترحة") — **والجسد الحي**: صفر Object Storage فعلي (لا S3 ولا MinIO — سلف 11.1.16 المجمد — فحص آلي) — والواجهات الحية بمعالجة الملفات بالوحدة (نمطاً) — والاختبار عند التفعيل (بقرار ADR-111605).

## الاعتماديات

[../engineering/infrastructure/storage-architecture.md](../engineering/infrastructure/storage-architecture.md) — D-111605 سلفاً · [api-security-test-specification.md](api-security-test-specification.md) — ST-008 · قرار ADR-111812.

## معايير القبول

AC-15 (توثيق File Security Tests) — العشرية بالحرفية والاتساق.

## المراجع

- [../security/abac-policy-specification.md](../security/abac-policy-specification.md) — AST-005 Evidence · [infrastructure-security-test-specification.md](infrastructure-security-test-specification.md) — D-111815 · قرار ADR-111812.
