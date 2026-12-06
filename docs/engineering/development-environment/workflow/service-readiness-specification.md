# مواصفة جاهزية الخدمات — Service Readiness Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة الجاهزية (LDW-006 — الخرج LDW-D06 · §9) |
| **معرف الوثيقة** | MVB-PH11.1.8-LDW-006 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## الغرض

توثيق مفاهيم الجاهزية الثلاثة ومصفوفة التحقق (§9) — بالتمايز الحرفي بين Liveness وReadiness وDependency Health — بمحاذاة سلاسل الجاهزية السابقة.

## النطاق

المفاهيم الثلاثة · المصفوفة الثمانية · تقرير الحالة.

## التفاصيل التقنية

### 1) المفاهيم الثلاثة (§9 حرفياً)

**Liveness** (هل العملية تعمل؟) · **Readiness** (هل الخدمة جاهزة لاستقبال الطلبات؟) · **Dependency Health** (هل الخدمات التي تعتمد عليها متاحة؟) — والحرفية الأم (11.1.7 §10.2): "وجود depends_on وحده لا يضمن أن الخدمة أصبحت جاهزة" — والحالات الأربع (Started → Running → Ready → Healthy) سلفاً.

### 2) مصفوفة الجاهزية (§9.1 — الثمانية) مقابل الجسد

| Service | Readiness Validation | الجسد |
|---|---|---|
| Frontend | HTTP Response | فجوة موثقة (بلا healthcheck — CON-010) |
| Backend | Health Endpoint | /api/health/ قائم — فجوة فحص الحاوية |
| PostgreSQL | Database Connection | **منفذ** — pg_isready |
| Redis | Ping | **منفذ** — redis-cli ping |
| Celery | Worker Health | فجوة (ping بالكود — بلا فحص compose) |
| MinIO | Storage Health | غائب — Optional |
| Mailpit | Service Availability | غائب — Optional |

### 3) تقرير الحالة (§9.2 — بالحرفية)

مثال توضيحي: Frontend/Backend/PostgreSQL **READY** · Redis **STOPPED** · Celery Worker وMailpit **NOT REQUIRED** · **Development Profile: MINIMAL** · **Overall Status: READY** — والحالات الخماسية للخدمة (READY · STOPPED · NOT REQUIRED · وامتداد FAILED/WARNING بنموذج §6.2) — والحرفية (§8.2): فشل اختيارية لا يوقف البيئة إن لم تطلبت بالملف الحالي — والنمط: حالة كل خدمة مشتقة من الملف المعتمد (Minimal → Redis/Celery/Mailpit/MinIO NOT REQUIRED افتراضياً).

### 4) الاستراتيجية المستهدفة

dev:status/dev:doctor (المقترحتان) تصدران التقرير من فحوص compose الحية والمصفوفة — بقرار ADR-11189 — بلا سكربتات الآن (§24) — ومحاذاة CON-010 (تعميم النمط على الفجوات الثلاث).

## الاعتماديات

[startup-orchestration-design.md](startup-orchestration-design.md) · [../containers/health-check-specification.md](../containers/health-check-specification.md) · [../local-services/observability-specification.md](../local-services/observability-specification.md) — LS-014 · قرار ADR-11189.

## معايير القبول

AC-06 (توثيق Readiness Checks) — الثلاثة والثمانية والتقرير.

## المراجع

- [../backend/logging-specification.md](../backend/logging-specification.md) — BE-013 · [../containers/backend-dockerfile-specification.md](../containers/backend-dockerfile-specification.md) — CON-005.
