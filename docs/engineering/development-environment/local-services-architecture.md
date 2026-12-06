# معمارية الخدمات المحلية (Local Services Architecture)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية الخدمات المحلية |
| **معرف الوثيقة** | MVB-PH11.1-DEA-006 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 (الأب معتمد ببوابة §26) |

## الغرض

تحديد الخدمات المطلوبة محلياً فقط (§9) — **"يجب عدم تشغيل خدمات غير مطلوبة لمجرد أنها شائعة في المشاريع الكبيرة"** (§9 حرفياً) — بجدول القرار الأولي الحرفي.

## النطاق

جدول الخدمات الست وحالتها الفعلية بالمستودع — بلا تشغيل أو إضافة خدمة جديدة (§21 حرفياً).

## التفاصيل التقنية

### جدول الخدمات (§9 حرفياً — مع الأدلة الفعلية)

| الخدمة | الغرض | القرار الأولي | الحالة الفعلية بالمستودع |
|---|---|---|---|
| PostgreSQL | Relational Database | **Proposed** | حاوية قائمة بcompose (postgres:16-alpine — healthcheck pg_isready — حجم nexus_pgdata) |
| Redis | Cache / Broker | **Optional** | حاوية قائمة بcompose (redis:7-alpine — healthcheck) — بلا استهلاك إلزامي |
| Celery Worker | Background Tasks | **Optional** | اعتمادية pyproject قائمة — **بلا خدمة worker بcompose** — الاختبارات بوضع TASK_ALWAYS_EAGER (testing.py) |
| Object Storage | File Storage Provider | **Pending** | غائبة — placeholder هيكلي بinfrastructure/storage/ (README موضعي) |
| Search Engine | Search | **Future Evaluation** | غائبة — امتداد pg_trgm تهيئي فقط بقاعدة التطوير |
| Mail Service | Email Testing | **Future Evaluation** | غائبة |

### قواعد القرار

1. الخدمتان القائمتان (PostgreSQL · Redis) توثقان كما هما — **بلا تعديل compose** (§21: Modifying Existing Repository Files محظور حرفياً).
2. Celery يبقى مرشحاً غير إلزامي (عرف 10.8: "Celery وRedis مرشحان غير إلزاميين") — عامل دائم يتطلب حاجة تشغيلية مثبتة أولاً (§3 المرحلة 11).
3. Object Storage وSearch وMail: كل اعتماد مستقبلي يمر بمراجعة توافق وقرار ADR معتمد (Simplicity First — §2).
4. Placeholder الهيكلية (cache/database/monitoring/security/storage بREADME) هي خريطة مستقبلية — **ليست خدمات مشغلة ولا تنشأ خدمات منها الآن**.

## الاعتماديات

[DEV-DEL-008 مواصفة Docker](../devops/docker-architecture-specification.md) · [معمارية Docker](docker-architecture.md) — DEA-007 · ADR-11110 (اعتماديات الخدمات المحلية).

## معايير القبول

- **AC-06**: توثيق Local Services — الجدول الستي أعلاه بحالته الفعلية.
- صفر خدمة جديدة مشغلة أو معرفة (§21 حرفياً).

## المراجع

1. [مواصفة قاعدة البيانات](database-environment-specification.md) — DEA-005.
2. [ADR-11110 Local Service Dependencies](../../decisions/ADR-11110-local-service-dependencies.md).
