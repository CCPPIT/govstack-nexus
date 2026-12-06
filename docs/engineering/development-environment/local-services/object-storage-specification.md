# مواصفة محاكاة تخزين الكائنات — Object Storage Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة تخزين الكائنات (LS-007 — §9) |
| **معرف الوثيقة** | MVB-PH11.1.6-LS-007 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## الغرض

توثيق محاكاة تخزين الملفات محلياً (§9) — **Decision: CONDITIONAL — PENDING APPROVAL** (§9 حرفياً) — دون تثبيت MinIO (§24 حصراً).

## النطاق

أنواع الملفات الستة §9.1 + الخيارات الأربعة §9.2 + المعمارية §9.3 + المتطلبات التسعة §9.4 + التجريد §9.5 — بجرد فعلي.

## التفاصيل التقنية

### 1) أنواع الملفات المحتملة الستة (§9.1)

Building Block Documentation · Technical Specifications · Provider Attachments · Compliance Evidence · Architecture Diagrams · Software Release Artifacts — **"قد تتعامل"** — لا رفع ملفات منفذ بالمنصة بعد (صفر models ملفات — BE-007).

### 2) الخيارات الأربعة (§9.2) — التقييم بالقائم

| Option | Description | الوضع الفعلي |
|---|---|---|
| Local Filesystem | Simple Local Storage | **الأساس القائم** — STORAGE_BACKEND=local ("local حالياً" — تعليق .env الحرفي) — staticfiles مثبت بgitignore |
| MinIO | S3-Compatible Object Storage | مرشح — **غائب عن compose** (فحص آلي = 0) — تثبيته §24 حصراً |
| Cloud Storage Sandbox | External Test Environment | مستقبلي برهان النشر |
| — (خيار مضمّن بالتصنيف) | Django Storage Interface | التجريد §9.5 القابل للتوصيل |

### 3) المعمارية (§9.3) — التجريد الحاكم

Frontend → Django API → File Storage Interface → Storage Adapter → Local Filesystem / Object Storage — والحرفية: **"يجب أن يستخدم Backend واجهة Storage مستقلة قدر الإمكان حتى لا يرتبط Domain بمنصة تخزين محددة"** (§9.5) — متسقة حرفياً مع عزل Domain (BE-008 — فاحص الطبقات).

### 4) المتطلبات التسعة (§9.4) — معلقة بقرار ADR-1423

File Upload · Download · Metadata · Size Validation · Content-Type Validation · Access Control · File Integrity · Malware Scanning Assessment · Retention Policy — والحرفية: **"يجب فصل File Metadata عن Binary File Content"** — تصميم مستقبلي عند أول ميزة ملفات.

### 5) الحدود

لا MinIO ولا خدمة تخزين جديدة (§24) · STORAGE_BACKEND=local القائم يتجمد كما هو (بلا سلوك فعلي بعده — placeholder env) — التجريد هو القرار الجاهز.

## الاعتماديات

[service-inventory.md](service-inventory.md) · .env.example (المجموعة 6 STORAGE) · infrastructure/storage/README.md · قرار ADR-1423.

## معايير القبول

AC-07 (استراتيجية التخزين مقيَّمة) — الأربعة والتسعة والتجريد بالحرفية.

## المراجع

- [../backend/backend-structure-specification.md](../backend/backend-structure-specification.md) — BE-007 (التجريد) · [local-services-readiness-report.md](local-services-readiness-report.md).
