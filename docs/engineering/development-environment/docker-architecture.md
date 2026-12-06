# معمارية Docker للتطوير (Docker Architecture)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية Docker للتطوير |
| **معرف الوثيقة** | MVB-PH11.1-DEA-007 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 (الأب معتمد ببوابة §26) |

## الغرض

توثيق معمارية Docker للتطوير المحلي (§10): **"Docker هو خيار مقترح لتوحيد تشغيل الخدمات"** مع تقييمه الثماني — **و"لا يتم فرض Docker على المطور إذا كانت هناك حاجة مبررة لتشغيل مكون محلياً خارج الحاويات"** (§10 حرفياً).

## النطاق

المخطط والبنية القائمة (compose بأربع خدمات وDockerfileان) والتقييم الثماني — بلا تعديل بنية (§21) — **Kubernetes خارج النطاق التأسيسي حرفياً** (§9 المرحلة 11).

## التفاصيل التقنية

### المخطط (§10 حرفياً)

```text
LOCAL DEVELOPMENT → DOCKER COMPOSE
→ [FRONTEND Container | BACKEND Container] → POSTGRESQL Container
```

### البنية القائمة (أدلة compose الفعلية — كما هي)

أربع خدمات: postgres (postgres:16-alpine · حجم nexus_pgdata · **healthcheck** pg_isready) · redis (redis:7-alpine · healthcheck) · backend (env_file الجذر · POSTGRES_HOST=postgres · CELERY_BROKER_URL redis://redis:6379/1 · REDIS_URL redis://redis:6379/0 · migrate+runserver · **hot-reload بمجلدات مربوطة**) · web — مع **depends_on condition: service_healthy** لضمان ترتيب الجاهزية، وbackend.Dockerfile وweb.Dockerfile قائمتان مع .dockerignore جذري.

### التقييم الثماني (§10 حرفياً — بنداً بنداً بالأدلة)

| بند التقييم | الأدلة الفعلية |
|---|---|
| Docker Desktop Compatibility | متطلب Windows المشار إليه بworkstation — التحقق الفعلي عند بيئة مفعلة (لا Docker بالبيئة الحالية — موثق) |
| Windows Filesystem Performance | hot-reload بمجلدات مربوطة هو النقطة الحساسة — التقييم الموثق بDEV-DEL-008 |
| Volume Management | nexus_pgdata مفسراً بحاوية القاعدة |
| Port Management | منافذ معلنة بcompose لكل خدمة — بلا تعارض موثق |
| Network Isolation | شبكة compose الافتراضية — الخدمات بالأسماء (postgres · redis) |
| **Health Checks** | healthcheck للقاعدة والكاش + service_healthy للتبعيات — قائمة فعلاً |
| Container Logs | stdout/stderr افتراضي — تجميع مستقبلي بالقرار 1109/1117 |
| Container Security | صور Alpine رسمية + .dockerignore جذري + env_file بلا أسرار ملتزمة |

### المساران المتوازيان (بلا فرض)

المسار المحاوي: `pnpm run docker:up` (docker:up = docker compose -f infrastructure/docker/docker-compose.yml up -d — package.json حرفياً) أو scripts/development/dev-up.ps1 — والمسار الأصلي: backend runserver مباشر (backend:dev) مع قاعدة محلية — كلاهما مشروع، والاختيار للمطور وفق حاجته المبررة (§10 حرفياً).

## الاعتماديات

[DEV-DEL-008 مواصفة Docker التفصيلية](../devops/docker-architecture-specification.md) · ADR-11109 (استراتيجية تبنّي Docker) · ADR-1109 (نطاق التنسيق — Kubernetes خارج النطاق).

## معايير القبول

- **AC-07**: مراجعة Docker Strategy — التقييم الثماني أعلاه بالأدلة.
- compose وDockerfileان و.dockerignore كما هي — صفر تعديل (§21 حرفياً).

## المراجع

1. [معمارية الخدمات المحلية](local-services-architecture.md) — DEA-006.
2. [ADR-11109 Docker Adoption Strategy](../../decisions/ADR-11109-docker-adoption-strategy.md).
