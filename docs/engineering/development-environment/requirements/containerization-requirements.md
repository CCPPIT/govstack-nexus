# متطلبات الحاويات (Containerization Requirements)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | متطلبات الحاويات |
| **معرف الوثيقة** | MVB-PH11.1.1-DERA-009 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.1 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

تحديد متطلبات الحاويات **"إذا تم اعتماد Docker"** (§11 حرفياً — الشرطية) والتقييمين الإلزاميين — Docker بحالة **Should Have — Pending Evaluation** (§21).

## النطاق

المتطلبات التسعة والتقييمان — بمطابقة البنية القائمة — بلا تعديل بنية ولا اعتماد Docker (§26 حرفياً).

## التفاصيل التقنية

### المتطلبات التسعة (§11 حرفياً — بالأدلة الفعلية)

| المتطلب | الدليل الفعلي / الحالة |
|---|---|
| Repeatable Local Environment | compose وصف-إعلاني واحد يرفع البيئة بأمر موحد (docker:up) |
| Isolated Services | أربع خدمات معزولة بشبكة compose الافتراضية |
| Persistent Volumes | nexus_pgdata مفسراً للقاعدة |
| Internal Networking | الخدمات بالأسماء (postgres · redis) لا بIP |
| Health Checks | healthcheck للقاعدة (pg_isready) والكاش + service_healthy للتبعيات |
| Container Logging | stdout/stderr افتراضي — تجميع منظم مستقبلي |
| Resource Management | **فجوة مسجلة** — قيود resources بcompose غير معرفة (قرار مستقبلي) |
| Secure Images | صور Alpine رسمية + .dockerignore جذري + env_file بلا أسرار ملتزمة |
| Service Startup Dependencies | depends_on بcondition: service_healthy — ترتيب جاهزية قائم |

### التقييمان الإلزاميان (§11 حرفياً)

1. **تقييم الأداء على Windows**: hot-reload بالمجلدات المربوطة هو النقطة الحساسة (Windows Filesystem Performance — عرف التقييم الثماني DEA-007) — غير مقاس فعلياً في بيئة بلا Docker — سؤال مفتوح.
2. **تكلفة تشغيل Docker Desktop**: ترخيص وموارد واعتبارات Virtualization (§4.1) — **Pending Evaluation** — والقرار بسجل القرارات المفتوحة.

### الشرطية الحاكمة

كل ما سبق **مشروط باعتماد Docker** — "لا يتم فرض Docker على المطور إذا كانت هناك حاجة مبررة لتشغيل مكون محلياً خارج الحاويات" (عرف §10 المرحلة 11/DEA-007) — والبنية القائمة توثق كما هي بلا تعديل.

## الاعتماديات

[معمارية Docker DEA-007](../docker-architecture.md) · [ADR-11109 تبنّي Docker](../../../decisions/ADR-11109-docker-adoption-strategy.md) · [DERA-008 الخدمات المحلية](local-services-requirements.md).

## معايير القبول

- **AC-09**: تحليل Docker Requirements — التسعة والتقييمان أعلاه بالحرفية الشرطية.
- compose وDockerfileان و.dockerignore كما هي — لا اعتماد Docker بلا تقييم معتمد (§26).

## المراجع

1. [DERS الوثيقة الأم](ders-development-environment-requirements.md).
2. [DERA-016 القرارات المفتوحة](open-decisions-register.md).
