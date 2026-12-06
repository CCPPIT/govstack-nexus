# تصميم بيئة التكامل المحلية — Local Integration Environment Design

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | بيئة التكامل المحلية (D-111314 — §16 و§17) |
| **معرف الوثيقة** | MVB-PH11.1.13-D-111314 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## الغرض

توثيق بيئة تشغيل مكونات المشروع محلياً واختبار تكاملها بصورة متناسقة (§16) واستراتيجية Docker Compose (§17) — بجرد فعلي.

## النطاق

البروفايلات الخمسة · الطوبولوجيا · مجموعات الخدمات · قواعد الحاويات.

## التفاصيل التقنية

### 1) بروفايلات البيئة المقترحة (§16.2 — الخمسة)

| Profile | Components | Purpose |
|---|---|---|
| Minimal | Frontend + Backend + Test DB | تطوير واختبار أساسي |
| Standard | Minimal + Mock APIs + Email Testing | اختبار التكامل |
| Extended | Standard + Redis + Workers + Object Storage | اختبارات الخدمات الخلفية |
| Contract | API + Mock Servers + Contract Validation | التحقق من التكاملات |
| E2E | Frontend + Backend + DB + Test Services | اختبار رحلات المستخدم |

— والحرفية الحاكمة: **"يجب ألا يتم تشغيل جميع الخدمات في كل مرة؛ بل اختيار Profile حسب المهمة"** — و**"جميع المكونات الاختيارية تخضع لمراجعة الحاجة الفعلية قبل اعتمادها"** — والقرار ADR-111313.

### 2) الطوبولوجيا المحلية (§16.3)

Developer Workstation → Next.js Frontend + Django Backend → PostgreSQL Test Database → Redis (Optional) → Celery Worker (Optional) → Mock API Gateway → Simulators (Identity · Payment · Messaging) → Object Storage Simulator — والقرن الحي: البنية القائمة تشغَّل فعلاً بلا Docker daemon (dev trio + :memory: + EAGER — نمط Minimal الكامل بلا خدمات محاكاة).

### 3) مجموعات خدمات Compose المقترحة (§17.1 — الخمس)

Application Services (Frontend · Backend) · Data Services (PostgreSQL) · Background Services (Redis · Celery Worker) · Mock Services (Identity · Payments · Messaging · Registry) · Supporting Services (Mailpit · MinIO) — والقواعد التسعة (§17.2): Images موثوقة مثبتة الإصدارات بعد التقييم · فصل Networks عند الحاجة · **"عدم تضمين Secrets في Images"** · Volumes وفق سياسة واضحة · Health Checks · Resource Limits عند الحاجة · **"منع تعريض الخدمات التجريبية للإنترنت دون مبرر"** · Cleanup Strategy · فصل بيانات الاختبار — والحرفية الحاكمة: **"لا يتم إنشاء Docker Compose Files في هذه المرحلة"** — والجسد: **ملف compose واحد فقط** بالجرد (infrastructure/docker/docker-compose.yml — سلف الحاويات، مجمد بلا تعديل — فحص آلي) — والقرار ADR-111314.

## الاعتماديات

[../containers/](../../containers/) — سلف الحاويات · [mock-services-architecture.md](mock-services-architecture.md) — D-111306 · [../database/postgresql-runtime-specification.md](../../database/postgresql-runtime-specification.md) — سلف PG · قرار ADR-111313/111314.

## معايير القبول

AC-15 (تحديد Local Integration Profiles) — الخمسة والطوبولوجيا والحرفيتان الحاكرتان.

## المراجع

- [environment-configuration-policy.md](environment-configuration-policy.md) — D-111315 · [../../../../../infrastructure/docker/docker-compose.yml](../../../../../infrastructure/docker/docker-compose.yml) — الحي المجمد · قرار ADR-111313/111314.
