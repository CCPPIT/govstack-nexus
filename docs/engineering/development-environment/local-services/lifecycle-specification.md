# مواصفة إدارة دورة حياة الخدمات — Lifecycle Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة دورة الحياة (LS-011 — §13) |
| **معرف الوثيقة** | MVB-PH11.1.6-LS-011 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## الغرض

توثيق الإدارة الموحدة لتشغيل الخدمات وإيقافها (§13) — **"لكن لا يتم اعتماد Docker Compose كخيار نهائي قبل مراجعة Phase 11.1.7"** (§13.3 حرفياً — الحرفية الحاكمة لهذه الوثيقة).

## النطاق

دورة الحياة السباعية §13.1 + المتطلبات الثمانية §13.2 + تقييم Docker Compose §13.3 — بجرد فعلي.

## التفاصيل التقنية

### 1) دورة الحياة (§13.1) — الخطوات السبع بالقائم

Service Definition (compose services) → Configuration Validation (env_file + healthchecks) → Service Startup (`docker compose up -d` — Makefile docker-up) → Health Check (pg_isready + redis ping آلياً · depends_on service_healthy يمنع بدء غير الصحيح) → Application Development (runserver/الخدمات) → Service Shutdown (`docker compose down` — Makefile docker-down) → State and Data Validation (volumes مسماة تحفظ الحالة).

### 2) المتطلبات الثمانية (§13.2) — الحالة

Controlled Startup (depends_on conditions — منفذ للقاعدة وRedis) · Graceful Shutdown (down نظيف) · Health Checks (**للقاعدة وRedis فقط — الbackend وcelery وweb بلا healthcheck** — فجوة موثقة تُعالج بقرار ADR-1430/11.1.7) · Failure Detection (فحصان آليان + restart policy) · Restart Policy (unless-stopped على الخدمات الخمس — منفذ) · Persistent Data Handling (nexus_pgdata · nexus_redisdata — منفذ) · Log Inspection (docker logs + سجلات JSON) · Resource Cleanup (down + volumes صريحة).

### 3) تقييم Docker Compose (§13.3) — الحرفية الحاكمة

الفوائد الخمس المعلنة (Service Orchestration · Reproducible Environment · Shared Configuration · Persistent Volumes · Health Checks) — **"يمكن استخدام Docker Compose لتشغيل مجموعة الخدمات المحلية عندما يكون ذلك مناسباً"** — **"لكن لا يتم اعتماد Docker Compose كخيار نهائي قبل مراجعة Phase 11.1.7"** — والفعلي: compose كامل قائم من مراحل معتمدة (REP-009) — يتجمد كما هو (§24: Docker Compose Creation NOT AUTHORIZED) — والقرار النهائي مرجع حرفي لـ11.1.7 (ADR-1428).

### 4) الحدود

لا compose جديد ولا تعديل قائم (§24) · لا سكربتات دورة حياة جديدة — الأوامر القائمة (Makefile) تكفي.

## الاعتماديات

[networking-specification.md](networking-specification.md) · Makefile (docker-up/down) · compose · قراري ADR-1427/1428 · **11.1.7** (المرجع الحرفي).

## معايير القبول

AC-11 (دورة حياة الخدمات معرفة) — السبع والثمانية بالجسد.

## المراجع

- [../docker-architecture.md](../docker-architecture.md) · [../database/hosting-strategy.md](../database/hosting-strategy.md) — الاستضافة · [local-services-readiness-report.md](local-services-readiness-report.md).
