# جرد الخدمات المحلية — Service Inventory

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | جرد الخدمات (LS-002 — §4.2) |
| **معرف الوثيقة** | MVB-PH11.1.6-LS-002 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## الغرض

توثيق كتالوج الخدمات التسع (§4.2) بأولويتها الحرفية مقابل الجسد الفعلي — **"يجب عدم اعتبار جميع الخدمات مطلوبة في أول إصدار"** (حرفياً).

## النطاق

الجدول التسعي مع أولوية كل خدمة وحالتها الفعلية — بجرد آلي.

## التفاصيل التقنية

### 1) كتالوج الخدمات — الأولوية الحرفية والجسد الفعلي

| Service | Purpose | Priority (§4.2) | الجسد الفعلي (جرد) |
|---|---|---|---|
| PostgreSQL | Persistent Database | **Must** | قائم — postgres:16-alpine (نexus-postgres · 5432 · nexus_pgdata) |
| Redis | Cache / Broker Candidate | **Conditional** | معلن — redis:7-alpine (nexus-redis · 6379 · بلا appendonly) + REDIS_URL/CELERY_BROKER_URL ب.env [مطلوب] — قراري ADR-1418/1419 |
| Celery Worker | Background Processing | **Conditional** | معلن حي بcompose — خدمة nexus-celery (celery -A config worker -l info) + workers/tasks/health_tasks.py (ping) — قرار ADR-1420 |
| Celery Beat | Scheduled Tasks | **Conditional** | schedules/ معلنة — "سيتم تفعيل الجدولة الفعلية عند إدخال أول مهمة دورية في مرحلة لاحقة" (README الحرفي) — بلا beat schedule — قرار ADR-1421 |
| Email Testing | Local Email Inspection | **Should** | **غياب كامل** — لا تكوين EMAIL بالإعدادات · لا Mailpit/MailHog بcompose (فحص آلي = 0) — قرار ADR-1422 |
| Object Storage | File Storage Simulation | **Conditional** | STORAGE_BACKEND=local + STORAGE_S3_* فارغة ب.env + infrastructure/storage/ README معلن — بلا MinIO (فحص آلي = 0) — قرار ADR-1423 |
| API Mock Server | External API Simulation | **Should** | integrations/ (27 ملفاً) توثق Building Blocks وAdapters — بلا Mock Server فعلي — قرار ADR-1424 |
| Webhook Testing | Event Callback Testing | **Could** | غياب كامل — لا endpoints ولا أدوات — قرار ADR-1425 |
| Monitoring Stack | Local Observability | **Could** | infrastructure/monitoring/ README معلن — "الخطة: دمج Flower أو مقاييس Prometheus في مرحلة البنية التحتية المتقدمة" (حرفياً) — قرار ADR-1431 |

### 2) قراءة الجرد

- الخدمتان المعنيتان "Should" والاثنتان "Could" **بلا أي جسد** — التوثيق يعزز الحرفية (لا تثبيت دون حاجة).
- الخدمات "Conditional" لها إعلانات قائمة من مراحل معتمدة (compose · env · READMEs) — تتجمد كما هي (§24: Docker Compose Creation NOT AUTHORIZED).
- Must الوحيدة (PostgreSQL) موثقة بمرحلة 11.1.5 كاملة.

### 3) الحدود

لا خدمة جديدة · لا حاوية جديدة · لا ملفات جديدة (§24 حصراً) — الجرد وثيق للتقاطع مع 11.1.7.

## الاعتماديات

[local-services-architecture.md](local-services-architecture.md) · compose · .env.example · [../database/hosting-strategy.md](../database/hosting-strategy.md).

## معايير القبول

AC-02 (جرد الخدمات موثق) — التسع بالأولوية والجسد.

## المراجع

- [redis-architecture.md](redis-architecture.md) · [worker-architecture.md](worker-architecture.md) — التفصيلان المعلنان · [database-readiness-report.md](../database/database-readiness-report.md).
