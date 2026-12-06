#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.5 — Backend Foundation Validation
GOVSTACK NEXUS — MVB-PH10.5 (BE-014)
الاستخدام: python scripts/validation/validate-phase-10.5.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + تنفيذ فعلي + فحص معماري + معايير القبول
============================================================================
"""
import subprocess  # تشغيل فاحص الحدود فعلياً
import sys  # رمز الخروج والمسار
from pathlib import Path  # المسارات

ROOT = Path(__file__).resolve().parents[2]  # جذر المستودع

REQUIRED_METADATA = [  # الترويسة الإلزامية (نمط المراحل الموحدة)
    "| **عنوان الوثيقة** |",  # العنوان
    "| **معرف الوثيقة** |",  # المعرف
    "| **الإصدار / الحالة** |",  # الإصدار والحالة
    "| **المالك** |",  # المالك
    "| **تاريخ الإنشاء / آخر تحديث** |",  # التواريخ
    "| **المرحلة** |",  # المرحلة
]
REQUIRED_SECTIONS = ["## الغرض", "## النطاق", "## التفاصيل التقنية", "## الاعتماديات", "## معايير القبول", "## المراجع"]  # الأقسام الست

SPEC_DOCS = [  # الوثائق الثلاث عشرة: (المسار، المعرف، كلمات اتساق)
    ("docs/architecture/backend/backend-architecture.md", "MVB-PH10.5-DOC-01", ["Modular Monolith", "identity_access", "MIGRATION_MODULES"]),
    ("docs/architecture/backend/directory-structure.md", "MVB-PH10.5-DOC-02", ["apps/backend", "C-01", "الإنشاء عند الاعتماد", "Organizations"]),
    ("docs/architecture/backend/clean-architecture-rules.md", "MVB-PH10.5-DOC-03", ["validate-backend-layers", "test_layer_boundaries", "psycopg"]),
    ("docs/architecture/backend/ddd-module-standards.md", "MVB-PH10.5-DOC-04", ["value_objects", "django_password_hasher", "apps.py"]),
    ("docs/architecture/backend/django-configuration.md", "MVB-PH10.5-DOC-05", ["fail-fast", "SQLite", "Rotation", "DEBUG=False"]),
    ("docs/architecture/backend/api-foundation.md", "MVB-PH10.5-DOC-06", ["api/v1", "OpenAPI", "NexusPagination", "Throttling"]),
    ("docs/architecture/backend/database-connection.md", "MVB-PH10.5-DOC-07", ["CONN_MAX_AGE", "SELECT 1", "ERD", "postgres:16-alpine"]),
    ("docs/architecture/backend/error-handling.md", "MVB-PH10.5-DOC-08", ["NexusError", "VALIDATION_ERROR", "422", "Stack Traces"]),
    ("docs/architecture/backend/logging-standards.md", "MVB-PH10.5-DOC-09", ["CorrelationIdMiddleware", "RequestIdFilter", "Sensitive"]),
    ("docs/architecture/backend/security-baseline.md", "MVB-PH10.5-DOC-10", ["HSTS", "CSRF", "Phase 08", "Rate Limiting"]),
    ("docs/architecture/backend/testing-strategy.md", "MVB-PH10.5-DOC-11", ["Architecture Tests", "Coverage", "pytest-django", "D-10"]),
    ("docs/architecture/backend/background-processing.md", "MVB-PH10.5-DOC-12", ["Idempotency", "Retry", "workers.health.ping", "ALWAYS_EAGER"]),
    ("docs/architecture/backend/health-checks.md", "MVB-PH10.5-DOC-13", ["503", "unavailable", "X-Request-ID"]),
]

PASSED: list[str] = []  # الناجحة
FAILED: list[str] = []  # الفاشلة

def check(name: str, ok: bool, detail: str = "") -> None:  # تسجيل فحص
    """إضافة للقائمة وطباعة الرمز."""
    if ok:  # نجاح
        PASSED.append(name)  # للناجحة
        print(f"  ✓ {name}")  # النجاح
    else:  # فشل
        FAILED.append(f"{name} — {detail}".strip())  # للفاشلة
        print(f"  ✗ {name} — {detail}")  # الفشل

def read(rel: str) -> str | None:  # قراءة آمنة
    """محتوى ملف نسبي أو None."""
    target = ROOT / rel  # المسار
    return target.read_text(encoding="utf-8") if target.exists() else None  # قراءة

def section(title: str) -> None:  # عنوان مجموعة
    """فاصل بصري."""
    print(f"\n[{title}]")  # العنوان

def main() -> int:  # الرئيسية
    """تنفيذ مجموعات الفحص وخلاصة AC."""
    print("=" * 64)  # فاصل
    print("تدقيق المرحلة 10.5 — Backend Foundation Engineering (BE-001..014)")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] الوثائق الثلاث عشرة ----------
    section("1) وثائق المواصفات الثلاث عشرة (BE-001..BE-013)")  # عنوان
    for rel, doc_id, keywords in SPEC_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] التنفيذ الفعلي — إعدادات وبنية ----------
    section("2) التنفيذ الفعلي — الإعدادات والبنية")  # عنوان
    backend = "apps/backend"  # الجذر الفعلي
    for env in ("base", "development", "testing", "production"):  # البيئات الأربع
        check(f"settings/{env}.py", (ROOT / f"{backend}/config/settings/{env}.py").exists(), "غائب")  # AC Configuration
    for cfg in ("manage.py", "pyproject.toml", "config/urls.py", "config/celery.py", "config/asgi.py", "config/wsgi.py"):  # الملفات الجوهرية
        check(f"موجود: {cfg}", (ROOT / f"{backend}/{cfg}").exists(), "غائب")  # البنية
    base = read(f"{backend}/config/settings/base.py") or ""  # الأساس
    check("CorrelationIdMiddleware موصول", "shared.presentation.middleware.CorrelationIdMiddleware" in base, "غير موصول")  # BE-009
    check("LOGGING منظّم بفلتر ومعرف", '"request_id"' in base and "structured" in base, "غير منظّم")  # BE-009
    health = read(f"{backend}/shared/api/views.py") or ""  # الصحة
    check("فحص القاعدة الحي SELECT 1", "SELECT 1" in health, "غائب")  # BE-013
    check("503 عند تعذر القاعدة", "503" in health and "DATABASE_UNAVAILABLE" in health, "غائب")  # BE-013
    check("لا تفاصيل داخلية في الاستجابة", "POSTGRES" not in health and "HOST" not in health.replace("HOSTS", ""), "تسريب محتمل")  # الأمان
    workers = read(f"{backend}/workers/tasks/health_tasks.py") or ""  # المهام
    check("مهمة ping المرجعية موجودة", "workers.health.ping" in workers, "غائبة")  # BE-012

    # ---------- [3] الفحص المعماري المزدوج (تشغيل فعلي) ----------
    section("3) الفحص المعماري المزدوج (سكربت CI + اختبارات pytest)")  # عنوان
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # السكربت
    check("فاحص الحدود موجود", script.exists(), "غائب")  # الوجود
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # تشغيل فعلي
    check("فاحص الحدود يمر فعلياً (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # النتيجة
    arch_tests = ROOT / f"{backend}/tests/architecture/test_layer_boundaries.py"  # الاختبار المعماري
    check("اختبارات معمارية pytest موجودة", arch_tests.exists(), "غائبة")  # BE-011
    check("مصفوفة Domain الممنوعة مطابقة", "FORBIDDEN_DOMAIN" in (arch_tests.read_text(encoding="utf-8") if arch_tests.exists() else ""), "غير مطابقة")  # الاتساق

    # ---------- [4] CI والسجلات والتقارير ----------
    section("4) CI والسجلات والتقارير")  # عنوان
    ci = read(".github/workflows/ci.yml") or ""  # خط CI
    check("بوابة Backend في CI", "validate-backend-layers.py" in ci, "غائبة")  # البوابة
    check("pytest Backend في CI", "pytest tests/unit" in ci, "غائبة")  # الاختبارات
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # السجل
    check("التسويات C-10/C-11 موثقة", "C-10" in dec and "C-11" in dec, "ناقصة")  # التوثيق
    check("قرار D-19 موثق", "D-19" in dec, "ناقص")  # Pydantic
    pol = read("docs/architecture/repository/dependency-policy.md") or ""  # السياسة
    check("توافق المكدس §6", "توافق مكدس Backend" in pol and "5.2.20" in pol, "ناقص")  # §20 مراجعة التوافق
    check("تقرير التحقق صادر", (ROOT / "docs/validation/phase-10.5-validation-report.md").exists(), "غائب")  # BE-014
    check("تقرير الإكمال صادر", (ROOT / "docs/reports/phase-10.5-completion-report.md").exists(), "غائب")  # الخرج الأخير

    # ---------- خلاصة معايير القبول (§20 — 17 بنداً) ----------
    section("خلاصة معايير القبول (§20)")  # عنوان
    report = read("docs/validation/phase-10.5-validation-report.md") or ""  # تقرير التحقق
    ac = {  # خريطة البنود السبعة عشر
        "AC-01 اعتماد المعمارية": (ROOT / "docs/architecture/backend/backend-architecture.md").exists(),  # BE-001
        "AC-02 اعتماد المكدس": "توافق مكدس Backend" in pol,  # §6
        "AC-03 توثيق البنية": (ROOT / "docs/architecture/backend/directory-structure.md").exists(),  # BE-002
        "AC-04 قواعد Clean Architecture": result.returncode == 0,  # BE-003 فعلي
        "AC-05 معايير وحدات DDD": (ROOT / "docs/architecture/backend/ddd-module-standards.md").exists(),  # BE-004
        "AC-06 علاقة Apps بالـ Contexts": ("Django App واحداً" in (read("docs/architecture/backend/backend-architecture.md") or "")) and ("Django App واحد" in (read("docs/architecture/backend/ddd-module-standards.md") or "")),  # قرار §8 في الوثيقتين
        "AC-07 استراتيجية الإعدادات": (ROOT / f"{backend}/config/settings/production.py").exists(),  # BE-005
        "AC-08 أساس API": (ROOT / "docs/architecture/backend/api-foundation.md").exists(),  # BE-006
        "AC-09 استراتيجية القاعدة": (ROOT / "docs/architecture/backend/database-connection.md").exists(),  # BE-007
        "AC-10 معالجة الأخطاء": "NexusError" in (read(f"{backend}/shared/exceptions/base.py") or "") if (ROOT / f"{backend}/shared/exceptions/base.py").exists() else False,  # BE-008
        "AC-11 التسجيل": "CorrelationIdMiddleware" in base,  # BE-009
        "AC-12 أساس الأمن": "SECURE_SSL_REDIRECT" in (read(f"{backend}/config/settings/production.py") or ""),  # BE-010
        "AC-13 استراتيجية الاختبار": (ROOT / f"{backend}/tests/architecture").exists(),  # BE-011
        "AC-14 المعالجة الخلفية": (ROOT / "docs/architecture/backend/background-processing.md").exists(),  # BE-012
        "AC-15 مراجعة توافق الاعتماديات": "5.2.20" in pol,  # §6
        "AC-16 لا تعارضات معمارية": "C-10" in dec and "C-11" in dec,  # التسويات الموثقة
        "AC-17 تقرير التحقق": (ROOT / "docs/validation/phase-10.5-validation-report.md").exists(),  # BE-014
    }  # نهاية الخريطة
    for ac_id, ok in ac.items():  # الطباعة
        check(ac_id, bool(ok), "غير محقق")  # سطر لكل بند

    print("\n" + "=" * 64)  # فاصل
    print(f"النتيجة: نجح {len(PASSED)} فحصاً | فشل {len(FAILED)} فحصاً")  # الرقم
    if FAILED:  # الإخفاقات
        print("\nالإخفاقات:")  # عنوان
        for item in FAILED:  # طباعة
            print(f"  - {item}")  # سطر
        return 1  # فشل
    print("✅ خرجات المرحلة 10.5 مكتملة ومتسقة — الحالة: READY FOR APPROVAL (جاهزة للاعتماد)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
