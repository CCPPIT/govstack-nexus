# مواصفة إدارة الموارد (Resource Management Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة إدارة موارد المحطة عند التشغيل |
| **معرف الوثيقة** | MVB-PH11.1.2-WSA-015 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

إدارة الموارد (§17): **"تحديد سياسة لإدارة الموارد عند تشغيل"** الخدمات السبع — بالمقاييس الستة — **"يجب ألا نضيف خدمات تستهلك الموارد دون حاجة مثبتة"** (حرفياً) — Resource Efficiency (§2).

## النطاق

التصميم — **بلا قياس فعلي (Device Audit NOT PERFORMED)** وبلا تشغيل خدمات جديدة — المقاييس وصفاً للسياسة لا قراءات.

## التفاصيل التقنية

### الخدمات السبع محل السياسة (§17 حرفياً — بالحالة الفعلية)

| الخدمة | الحالة الفعلية |
|---|---|
| VS Code | محرر Required — بلا تثبيت مُتحقق |
| Next.js | dev server قائم التعريف (turbo run dev) |
| Django | runserver قائم التعريف (backend:dev) |
| PostgreSQL | حاوية compose قائمة التعريف (Proposed) |
| Docker | **Conditional — Pending Evaluation** ([WSA-011](container-tooling-assessment.md)) |
| Browser Tests | مرشح (Chromium — WSA-012) — بلا تشغيل |
| Additional Development Services | **ممنوعة بلا حاجة مثبتة** — الحرفية §17 |

### المقاييس الستة (§17 حرفياً — بالأغراض الحرفية)

| المقياس | الغرض الحرفي |
|---|---|
| CPU Usage | Processor Load |
| RAM Usage | Memory Pressure |
| Disk Usage | Storage Capacity |
| Disk I/O | Filesystem Performance |
| Network Usage | Download & Connectivity |
| Container Resources | Container Overhead |

### السياسة

1. **قياس قبل اعتماد**: كل القيادات الفعلية للمقاييس تسبق قرار المواصفات النهائية ("يجب إجراء Resource Assessment على الجهاز الحقيقي" — §5.2 حرفياً) — Device Audit معلق.
2. **الحد الأدنى تشغيلياً**: لا تشغيل متوازٍ (web + backend + قاعدة + Docker) إلا عند الحاجة الفعلية للسيناريو — والسيناريو Standard (16GB) حد أدنى مرشح للتشغيل المتوازي والـProfessional (32GB) هدف تخطيطي مريح — "ليس شرطاً لاعتماد المشروع" حرفياً.
3. **حاويات مقيّدة مستقبلاً**: Resource Management فجوة مسجلة بcompose (DERS-009) — قيود resources بقرار الاعتماد.
4. **لا خدمات زائدة**: تكرار الحرفيتين §17 و§10-DERS-008 — "عدم تشغيل خدمات غير مطلوبة لمجرد أنها شائعة".

## الاعتماديات

[ADR-11124 خط أساس العتاد](../../../decisions/ADR-11124-hardware-baseline.md) · [DERS-009 متطلبات الحاويات](../requirements/containerization-requirements.md) · [WSA-003 الملفات الأربعة](hardware-requirements-matrix.md).

## معايير القبول

- **AC-16**: توثيق Resource Management — الخدمات السبع والمقاييس الستة والسياسة أعلاه.
- صفر قياس أو تشغيل جديد — السياسة تصميم حصراً (§23 حرفياً).

## المراجع

1. [مواصفة المحطة WSA-001](workstation-architecture-specification.md).
2. [تقييم الحاويات WSA-011](container-tooling-assessment.md).
