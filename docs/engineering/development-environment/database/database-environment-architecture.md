# معمارية بيئة قواعد البيانات — Database Environment Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية بيئة قواعد البيانات (DBE-001 — الوثيقة الأم للمرحلة 11.1.5) |
| **معرف الوثيقة** | MVB-PH11.1.5-DBE-001 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## الغرض

**"وضع تصميم هندسي لبيئة قواعد البيانات التي سيستخدمها المطورون أثناء تطوير واختبار المنصة"** — و**"هذه المرحلة لا تصمم جميع جداول النظام أو كياناتها؛ بل تحدد البيئة التي ستسمح بتطوير قاعدة البيانات وإدارتها بأمان"** (§2 حرفياً). تصميم-وثائقي بجرد فعلي — لا تثبيت ولا إنشاء (§25).

## النطاق

نطاق §3 العشرون (PostgreSQL Runtime Architecture · Version Strategy · Local Hosting · Management Tools · Isolation · Development DB · Testing DB · Django Connectivity · Driver Strategy · Connection Management · Configuration · Credentials · Backup · Restore · Migration Environment · Database Testing · Security · Monitoring · Developer Workflow · Readiness Validation) — وقيود §25 الستة عشر حصرية (PostgreSQL Installation: NOT AUTHORIZED · Database Creation: NOT AUTHORIZED · Database Configuration Changes: NOT AUTHORIZED).

## التفاصيل التقنية

### 1) الصفات التسع مقابل الجسد الفعلي (جرد 2026-12-04)

| الصفة | الدليل الفعلي |
|---|---|
| Secure | بيانات الاتصال من البيئة حصراً (os.environ بإنتاج — إلزامي بلا defaults) + كلمات تطوير فقط بcompose |
| Reliable | healthcheck pg_isready (5s/3s/10) + restart unless-stopped + حجم دائم nexus_pgdata |
| Reproducible | compose يعيد بناء البيئة بأمر واحد + init.sql تهيئة موحدة + .env.example موحد |
| Isolated | فصل بيئات حقيقي: development (PostgreSQL) ≠ testing (**SQLite :memory:** منفصلة حصراً) |
| Maintainable | إعدادات قاعدة البيانات بملفاتها الثلاثة المفصولة + تعليق عربي لكل سطر |
| Testable | pytest-django حي — 22 اختباراً على :memory: بلا تلوث |
| Compatible with Django | django.db.backends.postgresql + psycopg[binary]>=3.2,<4 قائمة حية |
| Suitable for DDD and Modular Monolith | طبقة persistence حصراً بالوحدات (فاحص الطبقات exit 0) — Domain بلا ORM |
| Ready for future CI/CD integration | compose يعتمدها CI مستقبلاً + depends_on service_healthy جاهز |

### 2) المكدس المقترح (§4.1) مقابل القائم

| الطبقة | التقنية | الوضع الفعلي |
|---|---|---|
| Database Engine | PostgreSQL | قائم — postgres:16-alpine بcompose |
| ORM | Django ORM | قائم — بطبقة persistence حصراً |
| Database Driver | Psycopg | قائم — psycopg[binary]>=3.2,<4 (قرار نهائي: ADR-1384) |
| Management GUI | pgAdmin / DBeaver | **مرشح — PENDING DECISION (§1)** — لا واحدة مثبتة |
| CLI | psql | Recommended (§10.4) — لا تثبيت الآن |
| Backup | pg_dump | مرشح — لا Backup Jobs (§25) |
| Restore | pg_restore / psql | مرشح — بقرار |
| Migration | Django Migrations | قائم — 0001_initial.py |
| Containerization | Docker (Optional Local Hosting) | **قائم فعلاً بcompose** — الاستراتيجية: ADR-1381/1382 |
| Testing | pytest-django | قائم — dev trio |
| Schema Review | SQL Tools | مرشح — بقرار |

**"هذه قائمة أدوات مرشحة وليست اعتماداً نهائياً"** (§4.1 حرفياً) — ومبادئ الاختيار التسعة (§4.2: Compatibility · Security · Maintenance · Reliability · Developer Experience · Windows Support · Documentation Quality · Operational Complexity · Cost of Ownership) معيار التقييم.

### 3) خريطة الوثائق

DBE-002 التشغيل والإصدار · DBE-003 الاستضافة · DBE-004 الأدوات · DBE-005 العزل · DBE-006 التسمية · DBE-007 الصلاحيات · DBE-008 اتصال Django · DBE-009 إدارة الاتصال · DBE-010 التكوين · DBE-011 الترحيل · DBE-012/013 النسخ والاستعادة · DBE-014 الاختبار · DBE-015 الأمن · DBE-016 المراقبة · DBE-017 سير العمل · DBE-018 القرارات · DBE-019 التدقيق · DBE-020 الجاهزية.

### 4) خطوط الحالة

Status: PROPOSED — PENDING APPROVAL (بوابة §26) · Implementation NOT STARTED · Repository Inspection: **منجز** · **PostgreSQL Installation: NOT AUTHORIZED** · **Database Creation: NOT AUTHORIZED** · **Database Configuration Changes: NOT AUTHORIZED**.

## الاعتماديات

[database-environment-specification.md](../database-environment-specification.md) — الأم (المرحلة 11) · ADR-1107 · BE-011 (11.1.4 — اتصال Django) · 11.1.6 القادمة (الخدمات المحلية المساندة).

## معايير القبول

AC-01 (النطاق معرف) — هذا الملف + §3 العشرون · AC-20 (المراجعة والاعتماد) — بوابة §26 (DBE-020).

## المراجع

- [database-environment-specification.md](../database-environment-specification.md) — الأم · [postgresql-runtime-specification.md](postgresql-runtime-specification.md) — DBE-002.
- [adr-register.md](adr-register.md) — DBE-018 · [repository-decisions.md](../../../architecture/repository/repository-decisions.md) — C-36/D-49.
