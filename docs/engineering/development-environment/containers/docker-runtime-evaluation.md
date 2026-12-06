# تقييم بيئة تشغيل Docker — Docker Runtime Evaluation

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تقييم الـRuntime (CON-002 — الخرج CON-D02 · §3) |
| **معرف الوثيقة** | MVB-PH11.1.7-CON-002 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## الغرض

توثيق تقييم تقنيات التحويل الثمانية (§3.1) وحالاتها الحرفية — **دون أي تثبيت** (§23: Docker Installation NOT AUTHORIZED) — بمحاذاة معايير التوافق الموحدة (LS-019 · DBE-019).

## النطاق

جدول التقنيات · بدائل الـRuntime على Windows · التوافق العشري · BuildKit · Registry.

## التفاصيل التقنية

### 1) جدول التقنيات (§3.1 — بالحالة الحرفية)

| Technology | Responsibility | Status | الجسد |
|---|---|---|---|
| **Docker Engine** | Container Runtime | **Proposed** | المرشح الأول — غير مثبت (بلا أي أثر تشغيل) |
| **Docker Desktop** | Windows Container Management Option | **Under Evaluation** | الترخيص والمتطلبات بقرار ADR-11172 |
| **Docker Compose** | Multi-Service Orchestration | **Proposed** | الخيار المعلن — جسد قائم (docker-compose.yml — REP-009) |
| **Dockerfile** | Image Build Instructions | **Proposed** | جسدان معلنان (backend · web) يتجمدان (§23) |
| **BuildKit** | Build Optimization | **Proposed** | تقييم cache/ssh mounts مستقبلاً |
| **Docker Volumes** | Persistent Data Storage | **Proposed** | جسد قائم (nexus_pgdata · nexus_redisdata) |
| **Docker Networks** | Container Communication | **Proposed** | شبكة compose الداخلية القائمة |
| **Container Registry** | Image Distribution | **Future Assessment** | لا نشر إطلاقاً (§16 الحرفية) |

### 2) بدائل الـRuntime على Windows (قرار ADR-11172 — التقييم)

Docker Desktop (WSL2 backend — الافتراضي الحديث) · Docker Desktop (Hyper-V backend — للأجهزة بلا WSL2) · Docker Engine داخل WSL2 يدوياً (بلا Desktop) · Podman Desktop / Rancher Desktop (مرشحات توافق — Docker-compatible APIs). معايير الحسم: الترخيص (§14.1 "Installation and Licensing Conditions") · أداء WSL2 · PowerShell Compatibility · تكلفة الملكية — **بلا حسم قبل تقييم فعلي على جهاز المطوّر** (لا Docker مثبت حرفياً).

### 3) التوافق العشري (§1 — مصفوفة المواءمة)

| التقنية | المواءمة | الملاحظة |
|---|---|---|
| Windows Workstation | تقييم — ADR-11172/11173 | Docker Desktop أو WSL2 |
| Visual Studio Code | تقييم — سير Dev Containers | بلا تثبيت إضافات |
| PowerShell | متسق مفاهيمياً | `docker compose` CLI cross-shell — توثيق §18 |
| Next.js Frontend | جسد معلن | web.Dockerfile (node:20-alpine) |
| Python Backend | جسد معلن | backend.Dockerfile (python:3.12-slim) |
| Django REST Framework | ضمن الـBackend | الإنتاج: gunicorn/uvicorn (التعليق الحرفي) |
| PostgreSQL | حاوية معلنة | postgres:16-alpine — ADR-11177 |
| Redis (Optional) | حاوية معلنة | redis:7-alpine — Conditional 11.1.6 |
| Celery (Optional) | حاوية معلنة | nexus-celery — Conditional 11.1.6 |
| Local Supporting Services | Mailpit/MinIO | غائبان — Optional حرفياً |

### 4) BuildKit وRegistry

BuildKit (Proposed): تحسينات البناء المستهدفة عند أول بناء معتمد (cache mounts للاعتماديات · ssh mounts للمستودعات الخاصة) — والتقييم معلن بقرار ADR-11185. Registry (Future Assessment): **"لا يجب نشر Image إلى Registry أو بيئة إنتاج دون موافقة وسياسة Release واضحة"** (§16 حرفياً) — لا Registry محلياً ولا سحابياً الآن (§23).

## الاعتماديات

[windows-wsl2-compatibility.md](windows-wsl2-compatibility.md) — CON-012 · قراري ADR-11171/11172 · [../backend/python-runtime-specification.md](../backend/python-runtime-specification.md) — BE-002.

## معايير القبول

AC-03 (توثيق Docker Runtime Strategy) — الجدول الثماني بالحالات الحرفية + البدائل الأربعة.

## المراجع

- [containerization-architecture.md](containerization-architecture.md) — CON-001 · [image-build-strategy.md](image-build-strategy.md) — CON-013.
