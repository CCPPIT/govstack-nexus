# متطلبات تطوير الواجهة الخلفية (Backend Requirements)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | متطلبات تطوير الواجهة الخلفية |
| **معرف الوثيقة** | MVB-PH11.1.1-DERA-005 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.1 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

تحديد المتطلبات الوظيفية الخلفية (§7 — FR-BE-001..010) ومتطلبات الأدوات (§7.2) — **"يجب فصل اعتماديات Python عن اعتماديات Frontend"** (حرفياً).

## النطاق

المتطلبات العشرة بمقابلة الأدلة الفعلية — بلا اعتمادية جديدة ولا ترحيل جديد (§26 حرفياً).

## التفاصيل التقنية

### المتطلبات الوظيفية (§7.1 حرفياً — FR-BE-001..010)

| المعرف | المتطلب الحرفي | الدليل الفعلي / الحالة |
|---|---|---|
| FR-BE-001 | يجب تشغيل Django Application | backend:dev = manage.py runserver 0.0.0.0:8000 — قائم |
| FR-BE-002 | يجب دعم Django REST Framework | djangorestframework>=3.15,<3.17 — قائم |
| FR-BE-003 | يجب دعم Modular Monolith | ADR-0002/adr-0003 + 45 وحدة بأربع طبقات — قائم |
| FR-BE-004 | يجب دعم DDD Boundaries | حدود Bounded Contexts (adr-0004) + اختبارا المعمارية — قائم حي |
| FR-BE-005 | يجب دعم Clean Architecture | domain/application/infrastructure/presentation + فاحص طبقات صفر مخالفات — قائم حي |
| FR-BE-006 | يجب دعم API Development | /api/v1/identity/ + serializers/views — قائم |
| FR-BE-007 | يجب دعم Database Integration | psycopg[binary]>=3.2,<4 + ORM معلمي — قائم |
| FR-BE-008 | يجب دعم Automated Testing | pytest + pytest-django — **22 اختباراً حياً** |
| FR-BE-009 | يجب دعم Background Jobs **عند الحاجة** | celery[redis]>=5.4,<6 قائمة الاعتمادية — TASK_ALWAYS_EAGER بالاختبار — عامل دائم بحاجة مثبتة (Could Have) |
| FR-BE-010 | يجب دعم Structured Logging | BE-013 + ISA-017 (سجلات 10.8/11) — قائمة التصميم |

### متطلبات الأدوات (§7.2 حرفياً — تسعة)

Python Runtime (≥3.12 — CI 3.12) · Virtual Environment (venv + pip install -e ".[dev]") · **Python Dependency Manager (Pending Decision — uv / Poetry)** · Django (>=5.1,<5.3 — LTS 5.2) · Django REST Framework · Ruff (>=0.8,<1 — lint/format حي "All checks passed!") · pytest · pytest-django · **Type Checking Tool (فجوة مسجلة — mypy غير مثبت وغير معتمد — قرار مفتوح [DERA-016](open-decisions-register.md))**.

### قواعد العزل المرتبطة

قواعد العزل الست (§7.3 DEA-004) قاهرة: فصل اعتماديات Python عن JS حرفياً · Domain بلا Django ORM (نقاء مدقق) · Application Use Cases · Infrastructure التخزين والتكامل · Presentation HTTP/DRF · **لا تشغيل Migrations دون مراجعة وموافقة**.

## الاعتماديات

[بيئة الخلفية DEA-004](../backend-environment-specification.md) · [ADR-11105/11106](../../../decisions/ADR-11105-backend-runtime-strategy.md) · [DERA-007 الاعتماديات](dependency-management-requirements.md).

## معايير القبول

- **AC-05**: توثيق Backend Requirements — العشرة والأدوات التسع أعلاه.
- pyproject كما هو — الأدوات الثلاث حصراً (§26 حرفياً).

## المراجع

1. [DERS الوثيقة الأم](ders-development-environment-requirements.md).
2. [مصفوفة التوافق DEV-003](../../devops/toolchain-compatibility-matrix.md).
