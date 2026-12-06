# مواصفة فحوص الجاهزية والاعتماديات — Health Check Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة الفحوص (CON-010 — الخرج CON-D10 · §10) |
| **معرف الوثيقة** | MVB-PH11.1.7-CON-010 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## الغرض

توثيق متطلبات فحوص الجاهزية (§10.1) واعتماديات البدء (§10.2) — بالحرفية: **"وجود depends_on وحده لا يضمن أن الخدمة أصبحت جاهزة لاستقبال الطلبات"** — بجسد قائم جزئي.

## النطاق

مصفوفة الفحوص الستة · حالات البدء الأربع · آليات الانتظار.

## التفاصيل التقنية

### 1) مصفوفة الفحوص (§10.1) — مقابل الجسد

| Service | Health Check | الجسد |
|---|---|---|
| Frontend | HTTP Readiness Endpoint | **فجوة** — بلا healthcheck للحاوية |
| Backend | Application Health Endpoint | **فجوة حاوية** — /api/health/ قائم بالتطبيق بلا فحص compose |
| PostgreSQL | Database Readiness Check | **منفذ** — pg_isready (5s/3s/10) |
| Redis | Redis Ping | **منفذ** — redis-cli ping (5s/3s/10) |
| Celery | Worker Health Verification | **فجوة** — ping المرجعي بالكود بلا فحص compose |
| MinIO | Storage Health Endpoint | غائب — Optional (ADR-1423) |

### 2) حالات البدء الأربع (§10.2 حرفياً)

**Container Started** → **Process Running** → **Service Ready** → **Application Healthy** — والحرفية الحاكمة: **"يجب ألا يبدأ النظام في تنفيذ عمليات تعتمد على خدمة أخرى قبل التأكد من جاهزيتها"** — **"وجود depends_on وحده لا يضمن أن الخدمة أصبحت جاهزة لاستقبال الطلبات"**.

### 3) آليات الانتظار المقيَّمة (§10.2)

Compose Health Checks (القائم للثنائية: القاعدة وRedis) · Conditional Dependency Behavior (`depends_on: service_healthy` — القائم للbackend وcelery نحو الثنائية) · Application-Level Retry · Connection Retry with Backoff — والحرفية: **"ويجب اختبار السلوك الفعلي مع إصدار Docker Compose المستهدف"** — الاختبار الفعلي معلق ببيئة تشغيل (لا Docker مثبت — §23).

### 4) الاستراتيجية المستهدفة

تعميم النمط القائم (pg_isready نمط معايير: أمر رسمي · interval 5s · timeout 3s · retries 10) على الثلاثة المتبقية (backend: /api/health/ · celery: فحص ping · web: فحص HTTP) — بمواءمة سلفية مع قرار ADR-1430 (11.1.6 — الفجوة ×3 الموثقة) — والتنفيذ بتعديل compose معتمد (§23).

## الاعتماديات

[backend-dockerfile-specification.md](backend-dockerfile-specification.md) · [../local-services/observability-specification.md](../local-services/observability-specification.md) — LS-014 · قرار ADR-1430 (سلف).

## معايير القبول

AC-11 (تحديد Health Checks) — الستة بالجسد والحالات الأربع والآليات.

## المراجع

- [compose-design.md](compose-design.md) — CON-003 · [../backend/logging-specification.md](../backend/logging-specification.md) — BE-013.
