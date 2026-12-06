# تصميم Docker Compose — Docker Compose Design

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تصميم Compose (CON-003 — الخرج CON-D03 · §6) |
| **معرف الوثيقة** | MVB-PH11.1.7-CON-003 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## الغرض

توثيق معمارية Compose المقترحة (§6) — والحرفية الحاكمة: **"يجب ألا تُنشأ هذه الملفات قبل اعتماد التصميم ومراجعة Repository Architecture"** (§6.1 حرفياً) — بجسد قائم مجمد.

## النطاق

الهيكل المقترح · نموذج الخدمات · الملامح الثلاثة · التقاء مرجعية 11.1.6.

## التفاصيل التقنية

### 1) الهيكل المقترح (§6.1) — بلا إنشاء (§23)

```
infrastructure/containers/     (مقترح — غير منشأ)
├── compose.yaml · compose.dev.yaml · compose.test.yaml · compose.prod.yaml
├── frontend/Dockerfile · backend/Dockerfile
├── database/configuration/ · redis/configuration/
└── scripts/
```

**الجسد القائم المجمد**: `infrastructure/docker/docker-compose.yml` (الخمس الحاويات — REP-009) + `backend.Dockerfile` و`web.Dockerfile` + الأم [../docker-architecture.md](../docker-architecture.md) — **بلا دليل containers/ منشأ** (فحص آلي) وبلا compose.yaml/dev/test/prod — والانتقال للهيكل المقترح بقرار تنفيذ معتمد (ADR-11174) مع مراجعة Repository Architecture.

### 2) نموذج الخدمات (§6.2 — بالحالة الحرفية)

| Service | Profile | Purpose | الجسد |
|---|---|---|---|
| frontend | **core** | Web Interface | nexus-web معلنة |
| backend | **core** | API | nexus-backend معلنة |
| postgres | **core أو external-db** | Database | nexus-postgres — قرار ADR-11177 مع DBE-003 |
| redis | **extended** | Cache / Broker | nexus-redis — Conditional (ADR-1418) |
| celery-worker | **extended** | Background Processing | nexus-celery — Conditional (ADR-1420) |
| mailpit | **standard** | Email Testing | غائبة — SHOULD (ADR-1422) |
| minio | **extended** | Object Storage | غائبة — CONDITIONAL (ADR-1423) |

والحرفية: **"يجب أن يسمح التصميم بتشغيل الحد الأدنى من الخدمات دون إجبار المطور على تشغيل الخدمات الاختيارية"** — والقائم يطبقها جزئياً (اختيار خدمات مفردة بـ`docker compose up service`).

### 3) الملامح الثلاثة (§6.3 — بالحرفية)

**Minimal Profile** (Frontend · Backend · PostgreSQL أو اتصال بقاعدة خارجية محلية) · **Standard Profile** (Minimal + Mailpit + API Mocking Service عند الحاجة) · **Extended Profile** (Standard + Redis · Celery Worker · MinIO) — والحرفية الحاكمة: **"لا يعني وجود Profile أن الخدمات المرتبطة به أصبحت متطلبات أساسية"** — متسقة مع تصنيف 11.1.6 (§4.2 — "يجب عدم اعتبار جميع الخدمات مطلوبة في أول إصدار") والتوصية المبدئية Profile A (LS-016).

### 4) التقاء مرجعية 11.1.6 (§13.3)

**"لا يتم اعتماد Docker Compose كخيار نهائي قبل مراجعة Phase 11.1.7"** (11.1.6 حرفياً) — المراجعة تمت بهذه الوثيقة: compose الخيار المعلن **Proposed** بقرار ADR-11174 — والحسم النهائي بالبوابة §24 (اعتماد ADRs) ثم 11.1.8 — والجسد القائم يتجمد بلا أي تعديل (§23).

## الاعتماديات

[containerization-architecture.md](containerization-architecture.md) · [../local-services/lifecycle-specification.md](../local-services/lifecycle-specification.md) — LS-011 · قراري ADR-11174/11177.

## معايير القبول

AC-06 (توثيق Compose Profiles) — النموذج السباعي والملامح الثلاثة والحرفيتان.

## المراجع

- [backend-dockerfile-specification.md](backend-dockerfile-specification.md) · [frontend-dockerfile-specification.md](frontend-dockerfile-specification.md) — CON-004/005.
- [../local-services/development-profiles.md](../local-services/development-profiles.md) — LS-016 (الأم النمطية للملامح).
