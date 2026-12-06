# معمارية تحويل الحاويات — Containerization Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية تحويل الحاويات (CON-001 — الخرج CON-D01) |
| **معرف الوثيقة** | MVB-PH11.1.7-CON-001 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## الغرض

توثيق معمارية تحويل الحاويات (§1..§4 · §13) — والحرفية الحاكمة: **"هذه الوثيقة تحدد التصميم المستهدف فقط. لا تعني الموافقة على تثبيت Docker أو إنشاء Dockerfiles أو تشغيل Containers"** (§1 حرفياً) — بجرد فعلي للجسد المعلن.

## النطاق

الأهداف العشرة · المبدأ المفاهيمي · البنية المرجعية · مصفوفة المسؤوليات · السجلات والموارد · الحالة الوضعية.

## التفاصيل التقنية

### 1) الأهداف الأساسية (§2 — CON-001..010 بالمعرفات الحرفية)

CON-001 Environment Consistency (توحيد بيئة المطورين) · CON-002 Service Isolation (عزل كل خدمة) · CON-003 Reproducible Builds (إعادة بناء البيئة) · CON-004 Dependency Isolation (عزل الاعتماديات) · CON-005 Service Networking (تنظيم الاتصال) · CON-006 Data Persistence (حماية البيانات) · CON-007 Development Productivity · CON-008 Testing Consistency · CON-009 Deployment Portability · CON-010 Security (ضوابط الحاويات).

### 2) المبدأ المفاهيمي (§3.2 — الفصل السباعي)

**Image** (قالب التطبيق واعتمادياته) · **Container** (نسخة تشغيلية) · **Dockerfile** (تعليمات البناء) · **Compose** (تعريف الخدمات والعلاقات) · **Volume** (تخزين مستمر) · **Network** (شبكة الحاويات) · **Registry** (مستودع التوزيع — Future Assessment حرفياً).

### 3) البنية المرجعية (§4.1) — الحرفية والجسد

**"هذه بنية مرجعية مقترحة، وليست قراراً بأن جميع الخدمات ستعمل داخل Containers"** — المكونات المقترحة: Frontend Container (Next.js) · Backend Container (Django + DRF) · Database (Optional) · Redis (Optional) · Celery Worker (Optional) · Mailpit (Optional) · MinIO (Optional) فوق Developer Workstation (Windows · VS Code · PowerShell · Git).

**الجسد المعلن المجمد فعلاً** (من مراحل معتمدة): compose الخمس الحاويات (postgres · redis · backend · celery · web — REP-009) + `infrastructure/docker/backend.Dockerfile` و`web.Dockerfile` المعلنان + `.dockerignore` الجذري (الخرج ROOT-006 — تحديث 10.2) + الأم [../docker-architecture.md](../docker-architecture.md) (المرحلة 11).

### 4) مصفوفة مسؤوليات الخدمات (§4.2 — بالحالة الحرفية)

| Service | Responsibility | Container | الجسد الفعلي |
|---|---|---|---|
| Web | User Interface | **Proposed** | حاوية nexus-web معلنة + web.Dockerfile |
| API | Business Logic and REST APIs | **Proposed** | حاوية nexus-backend + backend.Dockerfile |
| PostgreSQL | Persistent Relational Data | **Optional** | حاوية معلنة — قراري ADR-11177/DBE-003 |
| Redis | Cache / Message Broker | **Optional** | حاوية معلنة — Conditional بقرار ADR-1418 |
| Celery Worker | Background Jobs | **Optional** | حاوية معلنة — Conditional بقرار ADR-1420 |
| Mailpit | Local Email Testing | **Optional** | غائب (فحص آلي) — SHOULD بقرار ADR-1422 |
| MinIO | Local Object Storage | **Optional** | غائب (فحص آلي) — CONDITIONAL بقرار ADR-1423 |

### 5) السجلات والموارد (§13)

**السجلات**: Application → **Standard Output / Error** → Container Logging Driver → Developer / Monitoring Tools — والمتطلبات الأربعة: لا ملفات Logs داخل الحاوية وسيلة تخزين وحيدة · لا كلمات مرور أو Tokens · Correlation IDs عند الحاجة · سياسات احتفاظ بالبيئات — والجسد: سجلات JSON بمعرف الطلب (BE-013) → stdout حرفياً.

**الموارد**: تقييم CPU · Memory · Disk Usage · Container Restart Behavior · Log Storage · Database Storage — والحرفية: **"يجب ألا توضع حدود عشوائية قبل قياس احتياجات التطبيقات"** — والقياس معلق ببيئة تشغيل حقيقية (Device Audit — WSA-011.2) — وحدود 11.1.6 (ADR-1432) سلفاً.

### 6) الحالة الوضعية (§24 الحرفية)

**Status: PROPOSED — PENDING APPROVAL** · **Implementation: NOT STARTED** · **Docker Installation: NOT AUTHORIZED** · **Container Configuration: NOT AUTHORIZED** · **Repository Inspection: REQUIRED — منجز** — وقيود §23 السبعة عشر حصراً (لا تثبيت ولا Dockerfiles جديدة ولا compose.yaml ولا Containers ولا Volumes ولا Networks ولا تعديل ملفات المشروع).

## الاعتماديات

[../docker-architecture.md](../docker-architecture.md) — الأم · [../local-services/local-services-architecture.md](../local-services/local-services-architecture.md) — 11.1.6 · [docker-runtime-evaluation.md](docker-runtime-evaluation.md) — CON-002.

## معايير القبول

AC-01 (توثيق Container Architecture) — هذه الوثيقة + §2..§4 · AC-02 (مسؤوليات الخدمات) — المصفوفة السباعية بالجسد · AC-16 (Logging) — §5 أعلاه · AC-17 (Resource Management) — الحرفية والتقييم.

## المراجع

- [docker-runtime-evaluation.md](docker-runtime-evaluation.md) · [compose-design.md](compose-design.md) — CON-002/003.
- [../local-services/local-services-readiness-report.md](../local-services/local-services-readiness-report.md) — بوابة 11.1.6 المعتمدة بلصق.
