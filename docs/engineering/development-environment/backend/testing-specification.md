# مواصفة بيئة الاختبار — Testing Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة بيئة الاختبار (BE-014 — §16) |
| **معرف الوثيقة** | MVB-PH11.1.4-BE-014 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## الغرض

توثيق بيئة اختبار Backend (§16) — **"يجب اختيار الأدوات بعد Compatibility Review"** (حرفياً) — بلا أدوات جديدة (§25).

## النطاق

الطبقات السبع §16.1 + الأدوات الست §16.2 + العزل §16.3 — بجرد فعلي (pytest 22 حي).

## التفاصيل التقنية

### 1) طبقات الاختبار السبع (§16.1) — الحالة الفعلية

| الطبقة | الغرض | الحالة |
|---|---|---|
| Unit Testing | Domain and Application Logic | **حية** — test_user_entity.py + test_register_user.py |
| Integration Testing | Infrastructure Integration | ضمن الحزمة (repositories Django) — تعميم بقرار ADR-1371 |
| API Testing | REST Endpoint Validation | حية جزئياً — test_observability.py (نقطة الصحة) |
| Database Testing | Persistence Behavior | عبر pytest-django (:memory:) — تعميم بقرار |
| Contract Testing | API Contract Compatibility | **فجوة CI مسجلة** (عقد api-v1.yaml بلا فحص آلي) |
| Security Testing | Security Controls | معلقة — بمراحل Security |
| Acceptance Testing | Business Requirements | معلقة — بعد MVP الوظيفي |

### 2) الأدوات الست المقترحة (§16.2) — الوضع الفعلي

| الأداة | الوضع |
|---|---|
| pytest | **قائمة** — pytest>=8.3,<9 + [tool.pytest.ini_options] (DJANGO_SETTINGS_MODULE=config.settings.testing · pythonpath · testpaths) |
| Django Test Framework | قائمة — أساس TestCase عبر pytest-django |
| pytest-django | **قائمة** — pytest-django>=4.9,<5 (dev trio) |
| Factory Boy | **غير مثبتة** — مرشحة بقرار |
| Coverage Tools | **غير مثبتة** — مرشحة بقرار + فجوة سجل 11.1.1 |
| API Testing Client | Django test client الحالي — Bruno/Postman مرشح ب§4 |

**"22 اختباراً حياً"** (5 ملفات: layer_boundaries · module_graph · observability · register_user · user_entity) — بوابة CI: pytest tests/unit -q + ruff check + ruff format --check.

### 3) عزل الاختبار (§16.3) — الستة

1. إعدادات مستقلة → config.settings.testing (DEBUG=False) **منفذ** · 2. قاعدة بيانات اختبار منفصلة → **SQLite :memory:** (تُنشأ وتُحذف مع كل جلسة) **منفذ** · 3. بيانات اختبار غير حقيقية → MD5PasswordHasher ("للاختبارات فقط وليس الإنتاج") + كائنات اختبارية **منفذ** · 4. عزل التكاملات الخارجية → CELERY_TASK_ALWAYS_EAGER=True ("بدون وسيط") + تعطيل Throttling **منفذ** · 5. تنظيف الحالة بين الاختبارات → pytest-django transactions **منفذ** · 6. اختبار Domain دون HTTP Server → test_user_entity.py يختبر الكيان مباشرة **منفذ**.

## الاعتماديات

[ddd-compatibility-specification.md](ddd-compatibility-specification.md) · pyproject dev trio · قراري ADR-1371/1373 · [../backend-environment-specification.md](../backend-environment-specification.md).

## معايير القبول

AC-15 (استراتيجية الاختبار معرفة) — السبع + الست + العزل الست بجرد فعلي.

## المراجع

- [code-quality-specification.md](code-quality-specification.md) — BE-015 · [compatibility-audit-plan.md](compatibility-audit-plan.md) — BE-019.
