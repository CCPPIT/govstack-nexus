# معمارية الخدمات المحلية — Local Services Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية الخدمات المحلية (LS-001 — الوثيقة الأم للمرحلة 11.1.6) |
| **معرف الوثيقة** | MVB-PH11.1.6-LS-001 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## الغرض

**"تحديد الخدمات المساندة التي يحتاجها المطور لتشغيل واختبار وظائف المنصة محلياً"** — والمبدأ الأساسي الحرفي: **"لا نضيف أي Local Service إلا إذا كانت هناك حاجة وظيفية أو هندسية واضحة تبرر وجودها"** (§2) — تصميم-وثائقي بجرد فعلي — لا تثبيت ولا إنشاء (§24).

## النطاق

نطاق §3 الخمسة عشر (Redis Service · Background Worker Service · Task Scheduling Service · Local Email Testing Service · Object Storage Simulation · External API Mock Services · Webhook Testing Environment · Local Service Networking · Service Health Checks · Service Configuration · Service Lifecycle Management · Service Security · Local Observability · Service Testing · Developer Workflow) — وقيود §24 الثلاثة عشر حصرية (Redis Installation: NOT AUTHORIZED · Worker Setup: NOT AUTHORIZED · Email Service Installation: NOT AUTHORIZED · Object Storage Setup: NOT AUTHORIZED · Docker Compose Creation: NOT AUTHORIZED).

## التفاصيل التقنية

### 1) الصفات التسع مقابل الجسد الفعلي (جرد 2026-12-04)

| الصفة | الدليل الفعلي |
|---|---|
| Modular | compose بخدمات منفصلة (postgres · redis · backend · celery-worker · web) — كل خدمة معزولة قابلة للتشغيل المفرد |
| Reproducible | أمر docker-up واحد + volumes مسماة + env موحد (ROOT-008) |
| Isolated | شبكة compose داخلية (خدمة باسم الخدمة) + testing EAGER بلا وسيط |
| Secure | لا Mailpit/MinIO/Monitoring مثبتة (غياب آلي) — بيانات الخدمات من البيئة |
| Lightweight | testing.py EAGER + MD5 + :memory: — الاختبار بلا أي خدمة مساندة |
| Testable | 22 اختباراً حية (منها 4 observability) — صفر اعتماد خدمات بالاختبار |
| Developer-Friendly | Makefile docker-up/down + مكافئات PowerShell + README بنية كل خدمة |
| Compatible with Windows | الثلاثية .ps1 + dev-up.ps1 |
| Ready for Future CI Integration | depends_on service_healthy جاهز لخط CI القائم |

### 2) تصنيف الخدمات (§4.2) مقابل القائم — الخلاصة

Must: PostgreSQL (قائم) · Conditional: Redis (معلن compose) وCelery Worker (معلن حي بcompose) وObject Storage (STORAGE_BACKEND=local env) · Should: Email Testing وAPI Mock (غياب كامل) · Could: Webhook Testing وMonitoring Stack (غياب + README معلن monitoring) · Celery Beat Conditional (schedules/ معلنة — "التفعيل عند أول مهمة دورية" حرفياً).

**"يجب عدم اعتبار جميع الخدمات مطلوبة في أول إصدار من المنصة"** (§4.2 حرفياً) — والتفصيل: [service-inventory.md](service-inventory.md).

### 3) الملاحظة الجوهرية للجرد

الفعلي **أغنى من التوصية المبدئية**: compose القائم يتضمن Redis وCelery Worker (نمط Conditional معلن من مراحل 10.x) — والمرحلة توثق هذا الإعلان كما هو دون تثبيت جديد (§24) — والتوصية "البدء بتقييم Profile A" (§19) تتقاطع مع الوضع القائم بقرار ADR-1434.

### 4) خطوط الحالة

Status: PROPOSED — PENDING APPROVAL (بوابة §25) · Implementation NOT STARTED · Repository Inspection: **منجز** · **Redis Installation: NOT AUTHORIZED** · **Worker Setup: NOT AUTHORIZED** · **Email Service Installation: NOT AUTHORIZED** · **Object Storage Setup: NOT AUTHORIZED** · **Docker Compose Creation: NOT AUTHORIZED**.

## الاعتماديات

[local-services-architecture.md](../local-services-architecture.md) — الأم (المرحلة 11) · 11.1.2 (محطة العمل) · 11.1.4 (الخلفية) · 11.1.5 (القاعدة) · **11.1.7 القادمة** (Containerization — "لا يتم اعتماد Docker Compose كخيار نهائي قبل مراجعة Phase 11.1.7" — §13.3 حرفياً).

## معايير القبول

AC-01 (نطاق الخدمات معرف) — هذا الملف + §3 الخمسة عشر · AC-20 (المراجعة والاعتماد) — بوابة §25 (LS-020).

## المراجع

- [../local-services-architecture.md](../local-services-architecture.md) — الأم · [service-inventory.md](service-inventory.md) — LS-002.
- [adr-register.md](adr-register.md) — LS-018 · [repository-decisions.md](../../../architecture/repository/repository-decisions.md) — C-37/D-50.
