# مواصفة معمارية Docker (Docker Architecture Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة معمارية Docker والتجزيء للتطوير المحلي |
| **معرف الوثيقة** | MVB-PH11-DEV-008 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11 |

## الغرض

بيئة تشغيل متناسقة عند الحاجة — **"Docker Compose for local development, if justified"** (حرفياً §3.1) — بالمطلوب الأحد عشر §9.

## النطاق

**المطلوب الأحد عشر حرفياً §9:** استراتيجية Dockerfile · حاوية التطوير · حاوية Backend · حاوية Frontend · خدمة PostgreSQL للتطوير · شبكة الخدمات · وحدات تخزين دائمة · فحوص الصحة · أمن الحاويات · تثبيت أوسام الصور · حدود موارد الحاويات.

## التفاصيل التقنية

**الأدلة الفعلية (فحص فعلي — الأساس من REP-009/10.2):** [backend.Dockerfile](../../../infrastructure/docker/backend.Dockerfile) و[web.Dockerfile](../../../infrastructure/docker/web.Dockerfile) قائمتان بinfrastructure/docker/ · [.dockerignore](../../../.dockerignore) جذري يطبق بسياق البناء (حرفياً compose) · أربع خدمات (postgres:16-alpine مثبت-الوسم · redis · backend · web) بشبكة compose · وحدات تخزين (nexus_pgdata دائمة · ربط كود حي Hot Reload بالbackend وweb) · `depends_on: service_healthy` (فحص صحة postgres قبل backend حرفياً) · env_file (.env المحلي) وتجاوزات الشبكة الداخلية (POSTGRES_HOST: postgres · redis:6379) — **الحرفيتان الحاكمتان**: **"Redis وCelery لا يضافان إلا إذا ثبتت الحاجة التشغيلية"** (الخدمتان قائمتان من REP-009 المعتمد — لا إضافة جديدة ولا تعديل — الخدمات الحالية مجمدة) و**"Kubernetes خارج نطاق التأسيس الأولي ولا يعتمد دون مبرر معماري وتشغيلي"** (حرفياً — صفر بيانات k8s — D-43) — أمن الحاويات وحدود الموارد تصميمياً ([ISA-009/015](../../architecture/security-audit/object-storage-security.md)) عند أول تشغيل معتمد.

## الاعتماديات

[REP-009](../../architecture/repository-implementation/repository-architecture-specification.md) — القرار الجذر · [ISA-015](../../architecture/security-audit/configuration-hardening-baseline.md) · [ADR-1108](../../decisions/ADR-1108-docker-development-strategy.md) · [ADR-1109](../../decisions/ADR-1109-container-orchestration-scope.md) · D-43.

## معايير القبول

- AC-08: استراتيجية Docker مراجعة (الأحد عشر + الأدلة الفعلية + Kubernetes خارج النطاق حرفياً).
- الحالة: Proposed — Pending Approval (بوابة §26).

## المراجع

MVB-PH11 §9 · infrastructure/docker · REP-009 · D-43.
