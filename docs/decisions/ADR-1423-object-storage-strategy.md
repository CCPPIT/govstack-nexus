# ADR-1423: استراتيجية تخزين الكائنات (Object Storage Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1423 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## السياق (Context)

§9 الخيارات الأربعة والمتطلبات التسعة والحرفيتان: **"يجب أن يستخدم Backend واجهة Storage مستقلة قدر الإمكان حتى لا يرتبط Domain بمنصة تخزين محددة"** و**"يجب فصل File Metadata عن Binary File Content"** — **والقائم**: STORAGE_BACKEND=local ("local حالياً" حرفياً) + STORAGE_S3_* فارغة ("فارغ = غير مفعّل") + infrastructure/storage/ README معلن + بلا MinIO (فحص آلي = 0) + صفر نماذج ملفات (BE-007) — و§24: Object Storage Setup NOT AUTHORIZED.

## بيان المشكلة (Problem)

أي استراتيجية تخزين محلي تُعتمد ومتى؟

## محددات القرار (Decision Drivers)

الحرفيتان (التجريد · فصل الوصف) · "Conditional" بالتصنيف · §24 · معايير LS-019 · أنواع الملفات الستة "قد تتعامل".

## البدائل (Alternatives)

1. **تثبيت MinIO الآن** — مرفوض: §24 حصراً + بلا ميزة ملفات (صفر models) — حاجة موثقة الغياب.
2. **تخزين محلي مباشر بDomain** — مرفوض: الحرفية §9.5 صريحة (فصل المجال عن المنصة).
3. **سحابة اختبار الآن** — مرفوض: خارج النطاق المحلي وبرهان النشر.

## القرار المقترح (Proposed Decision)

استراتيجية **التجريد-القائد**: واجهة Storage مستقلة (حرفياً) هي التصميم الملزم — والتنفيذ الأول (Local Filesystem — الأساس القائم بالenv) ثم MinIO (S3-Compatible) بقرار معتمد عند أول ميزة ملفات — والمتطلبات التسعة والفصل الحرفي (Metadata/Content) معيار التطبيق — التفصيل: [LS-007](../engineering/development-environment/local-services/object-storage-specification.md).

## العواقب (Consequences)

إيجابية: المجال محمي من الارتباط — القرار جاهز بمدخلاته. سلبية: بلا تخزين فعلي الآن — placeholder env يتجمد.

## المخاطر (Risks)

Storage Data Loss (High — §23) — Persistence Strategy بقرار ADR-1428/11.1.7.

## الأثر الأمني (Security Impact)

Access Control وMalware Scanning Assessment ضمن التسعة — بقرار التطبيق.

## الأثر التشغيلي (Operational Impact)

بلا حاوية تخزين — أخف — والس3 placeholder جاهز.

## الأثر على الاختبار (Testing Impact)

Storage Upload/Download معلقتان (LS-017) — بقرار الاعتماد.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LS-007](../engineering/development-environment/local-services/object-storage-specification.md).
