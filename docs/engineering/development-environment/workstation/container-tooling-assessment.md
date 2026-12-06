# تقييم أدوات الحاويات على المحطة (Container Tooling Assessment)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تقييم أدوات الحاويات — Docker Desktop |
| **معرف الوثيقة** | MVB-PH11.1.2-WSA-011 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية الحاويات (§13): **"Docker Desktop خيار مرشح لتشغيل الخدمات محلياً"** — المكونات المحتملة الستة والتقييم السبعة — **"لا يتم تشغيل Docker أو تثبيته قبل الموافقة"** (حرفياً).

## النطاق

تقييم — **بلا تشغيل أو تثبيت Docker** (§23 حرفياً) — والبنية القائمة (compose بأربع خدمات) توثق كما هي — Docker بحالة **Should Have — Pending Evaluation** (MoSCoW §21 DERS-001).

## التفاصيل التقنية

### المكونات المحتملة (§13 حرفياً — ستة)

Docker Engine · Docker CLI · Docker Compose · Container Images · Container Volumes · Container Networks — والقائم فعلياً بالبنية الموثقة: compose v2 (ملف التجميع) · صور Alpine رسمية · حجم nexus_pgdata · شبكة compose الافتراضية — كلها تعريفات قائمة بلا تشغيل في بيئة هذا الفحص.

### التقييم السبعة (§13 حرفياً)

| بند التقييم | الحالة / الربط |
|---|---|
| Hardware Requirements | **Device Audit NOT PERFORMED** — الملفات الأربعة بـ[WSA-003](hardware-requirements-matrix.md) |
| Virtualization Support | مطلوب إن اعتُمد Docker Desktop (§4.1 DERS-002) — غير مُتحقق |
| **WSL2 Requirements** | متطلب Docker Desktop على Windows — وWSL2 نفسه **PENDING EVALUATION** (WSA-002) — ترابط القرارين موثق |
| Memory Consumption | غير مقاس — سؤال §23 مفتوح ("ما مواصفات الجهاز المتاحة؟") |
| Disk Usage | صور + أحجام — غير مقاس |
| Filesystem Performance | hot-reload بالمجلدات المربوطة النقطة الحساسة (عرف التقييم الثماني DEA-007) |
| **License and Usage Terms** | مراجعة شروط الترخيص والاستخدام بقرار الاعتماد حصراً |

### القرار المعلق

**"لا يتم تشغيل Docker أو تثبيته قبل الموافقة"** — والاعتماد ببوابة: Device Audit + تقييم السبعة + Compatibility Review + موافقة مستقلة (ADR-11132) — والبدائل قائمة: المسار الأصلي (backend runserver مباشر) مشروع كاملاً — "لا يتم فرض Docker على المطور" (عرف DEA-007/ADR-11109).

## الاعتماديات

[ADR-11132 تبنّي Docker Desktop](../../../decisions/ADR-11132-docker-desktop-adoption.md) · [DERS-009 متطلبات الحاويات](../requirements/containerization-requirements.md) · [WSA-015 إدارة الموارد](resource-management-specification.md) (Container Resources).

## معايير القبول

- **AC-12**: تقييم Docker Desktop — التقييم السبعة أعلاه بحالة القرار المعلق.
- صفر تشغيل أو تثبيت Docker (§23 حرفياً) — compose كما هو.

## المراجع

1. [مواصفة المحطة WSA-001](workstation-architecture-specification.md).
2. [معمارية Docker DEA-007](../docker-architecture.md).
