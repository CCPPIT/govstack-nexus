# مواصفة استراتيجية اختبار الـ Backend (Backend Testing Strategy)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة استراتيجية اختبار الـ Backend — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.5-DOC-11 |
| **الخرج المرتبط** | BE-011 — Testing Strategy |
| **الإصدار / الحالة** | 1.0 — Proposed (الأساس منفذ) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.5 — هندسة أساس الـ Backend |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

اعتماد الهرم الست أنواع (§15) بحالته الفعلية — ومنها **الاختبارات المعمارية الآلية التي تمنع اعتماد Domain على Django/Infrastructure** (متطلب §15 الصريح، منفذ فعلياً في هذه المرحلة).

## النطاق

- **يشمل:** الأنواع الستة، الأدوات، الاختبارات المنفذة، القيود.
- **لا يشمل:** اختبارات قبول المنتج (مع الوحدات المستقبلية).

## التفاصيل التقنية

### 1) الأنواع الست — الحالة

| النوع | الغرض (§15) | الحالة | الموضع |
|---|---|---|---|
| Unit Tests | منطق Domain | ✅ 11 اختبار (user entity · register command) | tests/unit/domain · application |
| Application Tests | حالات الاستخدام | ✅ ضمن الاختبارات أعلاه (register_user) | tests/unit/application |
| Integration Tests | تكامل المكونات | ✅ أساس منفذ: health + middleware (اختبارات api) | tests/unit/api |
| API Tests | عقود HTTP | ✅ أساس: اختبار نقطة الصحة بالمغلف | tests/unit/api |
| **Architecture Tests** | **حدود الطبقات** | ✅ **منفذة في هذه المرحلة**: منع Domain عن Django/DRF/Celery/psycopg ومنع العبور بين الوحدات | tests/architecture/test_layer_boundaries.py |
| Acceptance Tests | المتطلبات | ⏳ مع أول ميزة فعلية (10.6+) | tests/acceptance |

### 2) الأدوات المعتمدة

pytest + pytest-django (منفذان) · Coverage (إعداد نسبة أساس عند أول وحدة كاملة — قرار) · Ruff ✅ · **mypy مؤجل (D-10)** — سجل اعتماده قبل التفعيل.

### 3) قواعد التشغيل

`pytest tests/ -q` في CI بعد كل تغيير مناسب (§22)؛ بيئة testing (SQLite بالذاكرة + eager Celery) تضمن بلا شبكة ووسيط.

## الاعتماديات

- [clean-architecture-rules.md](clean-architecture-rules.md) · [../workspace/testing-strategy.md](../workspace/testing-strategy.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| اعتماد Testing Strategy | الهرم + الفحص المعماري المنفذ فعلياً |

## المراجع

1. خطة MVB-PH10.5 (§15).
2. [../../validation/phase-10.5-validation-report.md](../../validation/phase-10.5-validation-report.md).
