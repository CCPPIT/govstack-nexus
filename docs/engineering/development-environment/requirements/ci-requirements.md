# متطلبات CI والتحكم بالإصدارات (CI & Version Control Requirements)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | متطلبات CI (DER-017) والتحكم بالإصدارات (DER-016) |
| **معرف الوثيقة** | MVB-PH11.1.1-DERA-014 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.1 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

متطلبات التكامل المستمر (§18) ومتطلبات التحكم بالإصدارات (§17 — DER-016) — **"GitHub Actions مرشح، وليس قراراً معتمداً"** (حرفياً).

## النطاق

فحوص CI العشرة ومتطلبات التحكم الثمانية بحالتها الفعلية — **بلا إنشاء CI Workflows جديدة** (§26 حرفياً) وci.yml كما هو.

## التفاصيل التقنية

### فحوص CI العشرة (§18 حرفياً — بحالة ci.yml القائمة)

| الفحص | الحالة |
|---|---|
| Frontend Lint | ✓ قائم (job frontend) |
| Frontend Typecheck | ✓ قائم |
| Frontend Tests | ✓ قائم |
| Frontend Build | ✓ قائم |
| Backend Lint | ✓ قائم (ruff check + format --check) |
| Backend Tests | ✓ قائم (pytest tests/unit) |
| Django Checks | ✓ قائم (manage.py check --settings=testing) |
| API Contract Validation | **فجوة مسجلة** — بقرار معتمد |
| Dependency Security Checks | **فجوة مسجلة** — بقرار معتمد |
| Secret Detection | **فجوة مسجلة** — بقرار معتمد (7/10 قائمة) |

### متطلبات التحكم بالإصدارات (DER-016 — §17 حرفياً — ثمانية)

| المتطلب | الدليل الفعلي / الحالة |
|---|---|
| Git Branching | ✓ REP-004 (الفرعان main/develop — محفزات CI) |
| Feature Branches | ✓ دليل المساهمة (CONTRIBUTING) |
| Pull Requests | ✓ PR إلى main/develop |
| Conventional Commits | ✓ حرفية CONTRIBUTING + عرف DEV-DEL-011 |
| Code Review | ✓ ضمن سير العمل (DEA-010 خطوة 14) |
| Protected Main Branch | إعداد مستوى المستودع الفعلي — **فجوة تهيئة مسجلة** (بلا .git sandbox) |
| Merge Validation | ✓ CI ثلاثي المهام كحارس الدمج |
| Release Tagging | **مرشح** — scripts/release/init-git.ps1 (REP-010) للتهيئة — الوسم بقرار إصدار مستقبلي |

**"يجب أن تكون جميع التغييرات قابلة للتتبع والمراجعة"** — والتحقق: PRs + CI + سجل القرارات المركزي (C/D) + سجلات المراحل.

### الحرفية الحاكمة

**"GitHub Actions مرشح، وليس قراراً معتمداً"** — وci.yml القائم يوثق كما هو بلا تعديل — والفجوات الثلاث تبنى بقرارات معتمدة لاحقة (تبقى بوابات الاعتماد حاكمة — §12 المرحلة 11: الأتمتة لا تغيب البوابة).

## الاعتماديات

[معمارية CI DEV-DEL-012](../../devops/ci-architecture.md) · [سير العمل DEA-010](../developer-workflow.md) · [ADR-1113 منصة CI](../../../decisions/ADR-1113-ci-platform-selection.md) · [ADR-1114 معمارية خط CI](../../../decisions/ADR-1114-ci-pipeline-architecture.md).

## معايير القبول

- **AC-14**: تحديد CI Requirements — العشرة والثمانية أعلاه بالحرفية المرشحة.
- ci.yml وحيداً كما هو — صفر workflow جديد (§26 حرفياً).

## المراجع

1. [DERS الوثيقة الأم](ders-development-environment-requirements.md).
2. [DERA-016 القرارات المفتوحة](open-decisions-register.md).
