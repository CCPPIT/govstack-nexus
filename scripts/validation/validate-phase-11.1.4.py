#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة الفرعية 11.1.4 — Backend Environment Architecture
GOVSTACK NEXUS — MVB-PH11.1.4 (BE-001..020 + ADR-1360..1379)
الاستخدام: python scripts/validation/validate-phase-11.1.4.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §25 + معايير القبول 20
============================================================================
"""
import subprocess  # تشغيل الفاحص المعماري وpytest فعلياً
import sys  # رمز الخروج
from pathlib import Path  # المسارات
import re  # استخراج معرفات ADR من الوثائق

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
PENDING = "Proposed — Pending Approval (بوابة §26)"  # حالة كل مخرجات المرحلة

BE_DOCS = [  # وثائق 11.1.4 العشرون: (المسار، المعرف، كلمات اتساق)
    ("docs/engineering/development-environment/backend/backend-environment-architecture.md", "MVB-PH11.1.4-BE-001", ["دون ربط منطق الأعمال بتفاصيل Django أو PostgreSQL", "هذه التقنيات مقترحة", "Modular", "Domain-Oriented", "Python Installation: NOT AUTHORIZED", "Repository Inspection: **منجز**"]),
    ("docs/engineering/development-environment/backend/python-runtime-specification.md", "MVB-PH11.1.4-BE-002", ["لا يتم تثبيت إصدار محدد قبل إجراء Compatibility Audit", "PENDING TECHNICAL REVIEW", "pyenv-win", "requires-python", ">=3.12", "py Launcher"]),
    ("docs/engineering/development-environment/backend/virtual-environment-specification.md", "MVB-PH11.1.4-BE-003", ["عدم رفع `.venv` إلى Repository", "لا يتم تغيير Execution Policy تلقائياً", "Activate.ps1", "python -m venv", "منع تعارض الحزم"]),
    ("docs/engineering/development-environment/backend/dependency-management-specification.md", "MVB-PH11.1.4-BE-004", ["يجب إجراء مقارنة قبل الاختيار", "pip-tools", "Reproducible Installation", "Dependency Locking", "pyproject.toml", "لا تتم إضافة مكتبة لمجرد أنها شائعة"]),
    ("docs/engineering/development-environment/backend/django-environment-specification.md", "MVB-PH11.1.4-BE-005", ["هذه بنية مقترحة وليست ملفات منفذة", "هذه Bounded Contexts مرشحة للنقاش وليست جميعها ضمن MVP المعتمد", "identity_access", "audit_governance", "CsrfViewMiddleware"]),
    ("docs/engineering/development-environment/backend/drf-environment-specification.md", "MVB-PH11.1.4-BE-006", ["يجب أن تظل API Layer رقيقة", "api-v1.yaml", "Serializers", "Throttling", "API Versioning", "NexusPagination"]),
    ("docs/engineering/development-environment/backend/backend-structure-specification.md", "MVB-PH11.1.4-BE-007", ["هذه Bounded Contexts مرشحة للنقاش", "16 وحدة", "shared", "workers", "identity_access"]),
    ("docs/engineering/development-environment/backend/ddd-compatibility-specification.md", "MVB-PH11.1.4-BE-008", ["Django هو Framework، وليس هو Domain Model", "يجب أن يبقى Domain Layer مستقلاً عن Django قدر الإمكان", "لا يتم وضع Business Rules داخل Views أو Serializers", "لا ينبغي إنشاء طبقات شكلية دون قيمة حقيقية", "test_layer_boundaries"]),
    ("docs/engineering/development-environment/backend/configuration-specification.md", "MVB-PH11.1.4-BE-009", ["Centralized Configuration", "Configuration Validation", "Secure Defaults", "DJANGO_SETTINGS_MODULE", "Documented Configuration Keys"]),
    ("docs/engineering/development-environment/backend/secrets-management-policy.md", "MVB-PH11.1.4-BE-010", ["أسماء أمثلة فقط، وليست إعدادات فعلية", "منع وضع Secrets في Git", "تدوير المفاتيح وفق سياسة أمنية", "لا أسرار حقيقية هنا أبداً", "Secret Manager"]),
    ("docs/engineering/development-environment/backend/database-connectivity-specification.md", "MVB-PH11.1.4-BE-011", ["لن يتم تصميم أو إنشاء Database Models في هذه المرحلة", "psycopg", "Connection Pooling Assessment", ":memory:", "postgres:16-alpine"]),
    ("docs/engineering/development-environment/backend/background-processing-assessment.md", "MVB-PH11.1.4-BE-012", ["لا يتم إدخال Celery وRedis إلى MVP إلا عند إثبات الحاجة", "CELERY_TASK_ALWAYS_EAGER", "Periodic Tasks", "health_tasks", "autodiscover_tasks"]),
    ("docs/engineering/development-environment/backend/logging-specification.md", "MVB-PH11.1.4-BE-013", ["Request Correlation IDs", "Sensitive Personal Data", "Confidential Government Data", "LOG_FORMAT", "RequestIdFilter"]),
    ("docs/engineering/development-environment/backend/testing-specification.md", "MVB-PH11.1.4-BE-014", ["يجب اختيار الأدوات بعد Compatibility Review", "Factory Boy", "pytest-django", "قاعدة بيانات اختبار منفصلة", "22 اختباراً حياً"]),
    ("docs/engineering/development-environment/backend/code-quality-specification.md", "MVB-PH11.1.4-BE-015", ["Naming Conventions", "Test Coverage Policy", "line-length", "v0.8.4", "per-file-ignores"]),
    ("docs/engineering/development-environment/backend/backend-security-specification.md", "MVB-PH11.1.4-BE-016", ["Backend هو مصدر الحقيقة النهائية للصلاحيات", "لا يجوز الاعتماد على Frontend لإثبات أن المستخدم يملك صلاحية تنفيذ عملية حكومية حساسة", "SQL Injection Prevention", "SECURE_HSTS_SECONDS", "IsAuthenticated"]),
    ("docs/engineering/development-environment/backend/developer-workflow.md", "MVB-PH11.1.4-BE-017", ["يجب توثيق الأوامر النهائية بعد اعتماد Python Runtime وDependency Manager", "ألا تعتمد على Bash فقط", "أي إعداد أمني أو تغيير في PowerShell يحتاج موافقة منفصلة", "setup-dev.ps1", "Activate.ps1"]),
    ("docs/engineering/development-environment/backend/adr-register.md", "MVB-PH11.1.4-BE-018", ["ADR-1360", "ADR-1379", "C-35", "D-48", "Proposed"]),
    ("docs/engineering/development-environment/backend/compatibility-audit-plan.md", "MVB-PH11.1.4-BE-019", ["Compatibility Audit", "Lockfile Support", "CI Compatibility", "لا تثبيت", "pip-tools"]),
    ("docs/engineering/development-environment/backend/backend-readiness-report.md", "MVB-PH11.1.4-BE-020", ["Python Installation: NOT AUTHORIZED", "Dependency Installation: NOT AUTHORIZED", "Configuration Changes: NOT AUTHORIZED", "بوابة §26", "Python Version Conflict", "Insecure Configuration"]),
]

ADR_STATUS = {  # حالة §21 الحرفية لكل قرار (Pending ×14 · Proposed ×6)
    1360: "Pending", 1361: "Pending", 1362: "Proposed", 1363: "Pending", 1364: "Pending", 1365: "Pending", 1366: "Proposed", 1367: "Proposed", 1368: "Pending", 1369: "Pending",
    1370: "Pending", 1371: "Pending", 1372: "Proposed", 1373: "Pending", 1374: "Proposed", 1375: "Pending", 1376: "Pending", 1377: "Pending", 1378: "Pending", 1379: "Proposed",
}

ADR_MAPPING = {  # خريطة القرار → الوثيقة التفصيلية (بالأسماء الفعلية — معرف كامل)
    1360: "python-runtime-specification.md", 1361: "python-runtime-specification.md", 1362: "virtual-environment-specification.md", 1363: "dependency-management-specification.md", 1364: "django-environment-specification.md",
    1365: "drf-environment-specification.md", 1366: "django-environment-specification.md", 1367: "backend-structure-specification.md", 1368: "ddd-compatibility-specification.md", 1369: "drf-environment-specification.md",
    1370: "database-connectivity-specification.md", 1371: "testing-specification.md", 1372: "code-quality-specification.md", 1373: "code-quality-specification.md", 1374: "configuration-specification.md",
    1375: "logging-specification.md", 1376: "background-processing-assessment.md", 1377: "background-processing-assessment.md", 1378: "backend-security-specification.md", 1379: "developer-workflow.md",
}

ADR_SECTIONS = [  # أقسام السلسلة الأحد عشر (الثلاثية-الأثرية كما في المراحل الموحدة)
    "## السياق",  # Context
    "## بيان المشكلة",  # Problem
    "## محددات القرار",  # Decision Drivers
    "## البدائل",  # Alternatives
    "## القرار المقترح",  # Proposed Decision
    "## العواقب",  # Consequences
    "## المخاطر",  # Risks
    "## الأثر الأمني",  # Security Impact
    "## الأثر التشغيلي",  # Operational Impact
    "## الأثر على الاختبار",  # Testing Impact
    "## حالة الاعتماد",  # Approval Status
]

TEST_FILES = [  # ملفات الاختبار الخمسة المجمدة
    "apps/backend/tests/architecture/test_layer_boundaries.py",
    "apps/backend/tests/architecture/test_module_graph.py",
    "apps/backend/tests/unit/api/test_observability.py",
    "apps/backend/tests/unit/application/test_register_user.py",
    "apps/backend/tests/unit/domain/test_user_entity.py",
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
    """طباعة عنوان مجموعة فحوص."""
    print(f"\n[{title}]")  # العنوان

def main() -> int:  # الرئيسية
    """تنفيذ مجموعات الفحص وخلاصة AC."""
    print("=" * 64)  # فاصل
    print("تدقيق المرحلة الفرعية 11.1.4 — Backend Environment Architecture")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق BE العشرون ----------
    section("1) وثائق المواصفة العشرون (BE-001..020)")  # عنوان
    for rel, doc_id, keywords in BE_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"معرف الوثيقة صحيح: {doc_id}", doc_id in content, "معرف غائب")  # المعرف
        check(f"حالة معلقة: {doc_id}", PENDING in content, "حالة خاطئة")  # البوابة §26
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-1360..1379 ----------
    section("2) سلسلة قرارات ADR-1360..1379 (الأقسام الأحد عشر + حالة §21)")  # عنوان
    for num in range(1360, 1380):  # القرارات العشرون
        matches = list((ROOT / "docs/decisions").glob(f"ADR-{num}-*.md"))  # الملف بالرقم
        check(f"موجد: ADR-{num}", len(matches) == 1, f"الحالة: {len(matches)} ملف")  # الوجود الفريد
        if not matches:  # بلا ملف
            continue  # التالي
        content = matches[0].read_text(encoding="utf-8")  # المحتوى
        name = matches[0].stem  # الاسم
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام أحد عشر: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", PENDING in content, "حالة خاطئة")  # البوابة §26
        check(f"حالة §21 الحرفية ({ADR_STATUS[num]}): {name}", f"حالة §21 الحرفية: {ADR_STATUS[num]}" in content, "حالة غائبة")  # حالة §21
        check(f"الوثيقة التفصيلية: {name}", f"engineering/development-environment/backend/{ADR_MAPPING[num]}" in content, "رابط ناقص")  # الربط بBE
        check(f"الآثار الثلاثة: {name}", "Security Impact" in content and "Operational Impact" in content and "Testing Impact" in content, "أقسام غائبة")  # امتداد السلسلة
    referenced_ids = set(re.findall(r"ADR-(136[0-9]|137[0-9])(?!\d)", "".join(read(rel) or "" for rel, _, _ in BE_DOCS)))  # معرفات داخل وثائق BE
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"ADR-{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-136x/137x في وثائق BE يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    register = read("docs/engineering/development-environment/backend/adr-register.md") or ""  # سجل القرارات
    check("سجل BE-018 يغطي القرارات العشرين", all(f"ADR-{n}" in register for n in range(1360, 1380)), "سجل ناقص")  # الاكتمال
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # السجل المركزي
    check("التسوية C-35 موثقة (معمارية الخلفية بجرد فعلي)", "C-35" in dec, "ناقصة")  # C-35
    check("المؤجل D-48 موثق (حدود §25 وNOT AUTHORIZED الثلاثي)", "D-48" in dec, "ناقص")  # D-48

    # ---------- [3] قيود §25 — لا تثبيت ولا إنشاء ولا تكوين ولا تعديل ----------
    section("3) قيود §25 — تصميم-وثائقي بجرد فعلي (Python/Dependency Installation NOT AUTHORIZED)")  # عنوان
    backend_py_count = len([p for p in (ROOT / "apps/backend").rglob("*.py") if "__pycache__" not in p.parts])  # الباك إند
    check("جرد الباك إند كما هو (84 ملفاً)", backend_py_count == 84, f"الحالة: {backend_py_count}")  # §25
    modules_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # الوحدات
    check("صفر تعديل كود مصدر (45 ملفاً كما هي)", modules_py_count == 45, f"الحالة: {modules_py_count}")  # §25
    modules_dirs = sorted(p.name for p in (ROOT / "apps/backend/modules").iterdir() if p.is_dir() and p.name != "__pycache__")  # الوحدات الست عشرة
    expected_modules = ["audit_governance", "block_composition", "building_blocks", "compliance", "country_profiles", "deployments", "identity_access", "interoperability", "marketplace_catalog", "notifications", "organizations", "providers", "sandbox", "service_design", "software_products", "workflows"]  # القائمة الفعلية
    check("الوحدات الست عشرة كما هي (بلا Django Apps جديدة)", modules_dirs == expected_modules, f"الحالة: {modules_dirs}")  # §25
    settings_files = sorted(p.name for p in (ROOT / "apps/backend/config/settings").glob("*.py") if p.name != "__pycache__")  # الإعدادات
    check("الإعدادات كما هي (خمسة مطابقة §8.2)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"], f"الحالة: {settings_files}")  # §25
    config_files = sorted(p.name for p in (ROOT / "apps/backend/config").iterdir() if p.name != "__pycache__")  # config القائم
    check("config كما هو (celery.py وurls.py وwsgi/asgi قائمة)", config_files == ["__init__.py", "asgi.py", "celery.py", "settings", "urls.py", "wsgi.py"], f"الحالة: {config_files}")  # §25
    workers_files = sorted(str(p.relative_to(ROOT / "apps/backend")) for p in (ROOT / "apps/backend/workers").rglob("*") if p.is_file() and "__pycache__" not in p.parts)  # workers القائمة
    check("workers كما هي (tasks/health_tasks + schedules/monitoring README)", workers_files == ["workers/__init__.py", "workers/monitoring/README.md", "workers/schedules/README.md", "workers/tasks/__init__.py", "workers/tasks/health_tasks.py"], f"الحالة: {workers_files}")  # §25
    shared_files = sorted(str(p.relative_to(ROOT / "apps/backend")) for p in (ROOT / "apps/backend/shared").rglob("*") if p.is_file() and "__pycache__" not in p.parts)  # shared القائم
    check("shared kernel كما هو (19 ملفاً)", len(shared_files) == 19, f"الحالة: {len(shared_files)} ملفاً")  # §25
    mig_files = [p.name for p in (ROOT / "apps/backend/modules/identity_access/infrastructure/persistence/migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو (لا Migrations جديدة)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §25
    test_files_present = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/backend/tests").rglob("*.py") if p.name != "__init__.py" and "__pycache__" not in p.parts)  # الاختبارات
    check("ملفات الاختبار الخمسة كما هي (لا API Endpoints جديدة)", test_files_present == sorted(TEST_FILES), f"الحالة: {len(test_files_present)} ملف")  # §25
    test_count = sum((ROOT / rel).read_text(encoding="utf-8").count("def test_") for rel in TEST_FILES if (ROOT / rel).exists())  # الدوال
    check("22 اختباراً كما هي", test_count == 22, f"الحالة: {test_count}")  # §25
    manage_src = (ROOT / "apps/backend/manage.py").read_text(encoding="utf-8")  # manage.py
    check("manage.py كما هو (DJANGO_SETTINGS_MODULE=development)", 'DJANGO_SETTINGS_MODULE", "config.settings.development' in manage_src, "manage.py متغير")  # §25
    pyproject = read("apps/backend/pyproject.toml") or ""  # pyproject القائم
    frozen_deps = ['requires-python = ">=3.12"', '"Django>=5.1,<5.3"', '"djangorestframework>=3.15,<3.17"', '"celery[redis]>=5.4,<6"', '"redis>=5.0,<7"', '"python-dotenv>=1.0,<2"', '"psycopg[binary]>=3.2,<4"']  # الست القائمة
    check("اعتماديات التشغيل الست كما هي (بلا تثبيت جديد)", all(d in pyproject for d in frozen_deps), "اعتمادية متغيرة")  # §25
    dev_block = pyproject.split("dev = [", 1)[1].split("]", 1)[0] if "dev = [" in pyproject else ""  # كتلة dev
    dev_packages = [l for l in dev_block.splitlines() if l.strip().startswith('"')]  # البنود
    check("أدوات التطوير الثلاث كما هي (dev trio)", all(t in dev_block for t in ["pytest>=8.3,<9", "pytest-django>=4.9,<5", "ruff>=0.8,<1"]) and len(dev_packages) == 3, "اعتمادية جديدة")  # §25
    new_tools = ["mypy", "pyright", "poetry", "pip-tools", "factory", "coverage", "pydantic", "safety", "bandit"]  # أدوات ممنوعة الاعتماد
    check("لا أدوات جديدة بpyproject (mypy/Pyright/uv/Poetry/pip-tools/Factory Boy/Coverage)", not any(t in pyproject for t in new_tools), "أداة مثبتة")  # §25
    ruff_cfg_ok = 'line-length = 160' in pyproject and 'select = ["E", "F", "I", "N", "W"]' in pyproject and 'DJANGO_SETTINGS_MODULE = "config.settings.testing"' in pyproject  # تكوين القائم
    check("تكوين pyproject كما هو (ruff 160 + pytest testing)", ruff_cfg_ok, "تكوين متغير")  # §25
    gitignore_src = (ROOT / ".gitignore").read_text(encoding="utf-8")  # التجاهل القائم
    check(".gitignore كما هو (.venv/ و.env مستثناة)", ".venv/" in gitignore_src and ".env" in gitignore_src and "*.sqlite3" in gitignore_src, "تجاهل متغير")  # §25
    check("لا .venv داخل apps/backend (§25 — إنشاء Virtual Environment محظور)", not list((ROOT / "apps/backend").glob(".venv")), "بيئة منشأة")  # §25
    env_example = (ROOT / ".env.example").read_text(encoding="utf-8")  # القالب
    check(".env.example كما هو (9 مجموعات وبلا أسرار)", "[مطلوب]" in env_example and "لا أسرار حقيقية هنا أبداً" in env_example and "REDIS_URL" in env_example and "CELERY_BROKER_URL" in env_example and "AI_API_KEY" in env_example, "قالب متغير")  # §25
    check("لا .env فعلي بالمستودع", not (ROOT / ".env").exists(), "ملف .env موجود")  # §25
    check("لا .vscode/ منشأة (§20 — بلا تكوين)", not (ROOT / ".vscode").exists(), "دليل منشأ")  # §25
    ps1_files = sorted(p.name for p in (ROOT / "scripts/development").glob("*.ps1"))  # السكربتات
    check("سكربتات PowerShell الثلاث كما هي (لا Execution Policy)", ps1_files == ["dev-commands.ps1", "dev-up.ps1", "setup-dev.ps1"], f"الحالة: {ps1_files}")  # §25
    setup_dev = (ROOT / "scripts/development/setup-dev.ps1").read_text(encoding="utf-8")  # السكربت
    check("setup-dev.ps1 كما هو (venv + Activate.ps1)", "python -m venv .venv" in setup_dev and "Activate.ps1" in setup_dev, "سكربت متغير")  # §25
    makefile_src = (ROOT / "Makefile").read_text(encoding="utf-8")  # الملف
    check("Makefile كما هو (docker-up/down + pip install -e + pytest)", "docker-up" in makefile_src and 'pip install -e ".[dev]"' in makefile_src and "python -m pytest tests/unit -q" in makefile_src, "Makefile متغير")  # §25
    compose_src = (ROOT / "infrastructure/docker/docker-compose.yml").read_text(encoding="utf-8")  # الخدمات
    check("compose كما هو (postgres:16-alpine + redis:7-alpine)", "postgres:16-alpine" in compose_src and "redis:7-alpine" in compose_src, "خدمات متغيرة")  # §25
    ci_src = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")  # الخط القائم
    check("ci.yml كما هو (backend job: 3.12 + ruff + pytest)", 'python-version: "3.12"' in ci_src and "ruff check ." in ci_src and "ruff format --check ." in ci_src and "pytest tests/unit -q" in ci_src and "validate-backend-layers.py" in ci_src, "خط متغير")  # §25
    precommit_src = (ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8")  # الخطافات
    check("pre-commit كما هو (v5.0.0/v0.8.4/v3.1.0)", "v5.0.0" in precommit_src and "v0.8.4" in precommit_src and "v3.1.0" in precommit_src, "خطافات متغيرة")  # §25
    integrations_count = len([p for p in (ROOT / "integrations").rglob("*") if p.is_file()])  # التكاملات
    check("integrations كما هي (27 ملفاً)", integrations_count == 27, f"الحالة: {integrations_count}")  # §25
    package_dirs = sorted(p.name for p in (ROOT / "packages").iterdir() if not p.name.startswith("."))  # الحزم
    check("packages كما هي (تسع حزم)", package_dirs == ["api-client", "api-contracts", "design-system", "eslint-config", "i18n", "shared-types", "typescript-config", "ui", "utilities"], f"الحالة: {package_dirs}")  # §25
    apps_dirs = sorted(p.name for p in (ROOT / "apps").iterdir())  # التطبيقات
    check("apps كما هي (ثلاثة)", apps_dirs == ["backend", "docs-site", "web"], f"الحالة: {apps_dirs}")  # §25
    lock = (ROOT / "pnpm-lock.yaml").read_text(encoding="utf-8", errors="ignore")  # القفل
    check("pnpm-lock.yaml كما هو (2946 سطراً)", lock.count("\n") == 2946, f"الحالة: {lock.count(chr(10))} سطر")  # §25
    web_src_files = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/web/src").rglob("*") if p.is_file())  # الواجهة
    check("apps/web/src كما هي (26 ملفاً)", len(web_src_files) == 26, f"الحالة: {len(web_src_files)}")  # §25
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    prod_markers = ["postgresql://", "postgres://", "ALTER TABLE", "CREATE TABLE", "AKIA", "PRIVATE KEY"]  # ممنوعات
    check("صفر سلاسل قاعدة-إنتاج أو أسرار بالوحدات", not any(m in modules_src_all for m in prod_markers), "سلسلة ممنوعة")  # §12
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # الحدود
    pytest_run = subprocess.run([sys.executable, "-m", "pytest", "--tb=short", "-q"], capture_output=True, text=True, cwd=ROOT / "apps/backend")  # الحي
    check("حزمة الاختبار المجمدة تمر حياً (22 passed)", pytest_run.returncode == 0 and "22 passed" in pytest_run.stdout, pytest_run.stdout[-160:] or pytest_run.stderr[-160:])  # §25

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    vreport = read("docs/validation/phase-11.1.4-validation-report.md")  # التحقق
    creport = read("docs/reports/phase-11.1.4-completion-report.md")  # الإكمال
    check("تقرير التحقق صادر (MVB-PH11.1.4-VR)", vreport is not None, "غائب")  # التحقق
    check("تقرير الإكمال صادر (MVB-PH11.1.4-CR)", creport is not None, "غائب")  # الإكمال
    check("التقارير تحمل حالة البوابة (PENDING APPROVAL + NOT AUTHORIZED)", vreport is not None and creport is not None and "PENDING APPROVAL" in vreport and "NOT AUTHORIZED" in vreport and "PENDING APPROVAL" in creport and "NOT AUTHORIZED" in creport, "حالة ناقصة")  # §26

    # ---------- خلاصة معايير القبول (§23 — 20 بنداً) ----------
    section("خلاصة معايير القبول (§23)")  # عنوان
    def doc(rel: str) -> str:  # مساعد
        return read(rel) or ""  # المحتوى
    be = "docs/engineering/development-environment/backend/"  # الدليل
    ac = {  # خريطة البنود العشرين (§23)
        "AC-01 نطاق الخلفية معرف": "دون ربط منطق الأعمال بتفاصيل Django أو PostgreSQL" in doc(be + "backend-environment-architecture.md") and "Python Installation: NOT AUTHORIZED" in doc(be + "backend-environment-architecture.md"),  # BE-001
        "AC-02 استراتيجية التشغيل موثقة": "لا يتم تثبيت إصدار محدد قبل إجراء Compatibility Audit" in doc(be + "python-runtime-specification.md") and "requires-python" in doc(be + "python-runtime-specification.md"),  # BE-002
        "AC-03 إدارة الإصدار مقيَّمة": "PENDING TECHNICAL REVIEW" in doc(be + "python-runtime-specification.md") and "pyenv-win" in doc(be + "python-runtime-specification.md"),  # BE-002/§5.3
        "AC-04 البيئة الافتراضية معرفة": "عدم رفع `.venv` إلى Repository" in doc(be + "virtual-environment-specification.md") and "Activate.ps1" in doc(be + "virtual-environment-specification.md"),  # BE-003
        "AC-05 الاعتماديات مقيَّمة": "يجب إجراء مقارنة قبل الاختيار" in doc(be + "dependency-management-specification.md") and "Dependency Locking" in doc(be + "dependency-management-specification.md"),  # BE-004
        "AC-06 معمارية Django موثقة": "هذه بنية مقترحة وليست ملفات منفذة" in doc(be + "django-environment-specification.md") and "CsrfViewMiddleware" in doc(be + "django-environment-specification.md"),  # BE-005
        "AC-07 معمارية DRF موثقة": "يجب أن تظل API Layer رقيقة" in doc(be + "drf-environment-specification.md") and "NexusPagination" in doc(be + "drf-environment-specification.md"),  # BE-006
        "AC-08 الهيكل مراجع": "هذه Bounded Contexts مرشحة للنقاش" in doc(be + "backend-structure-specification.md") and "16 وحدة" in doc(be + "backend-structure-specification.md"),  # BE-007
        "AC-09 توافق DDD مقيَّم": "Django هو Framework، وليس هو Domain Model" in doc(be + "ddd-compatibility-specification.md") and "لا ينبغي إنشاء طبقات شكلية دون قيمة حقيقية" in doc(be + "ddd-compatibility-specification.md"),  # BE-008
        "AC-10 استراتيجية التكوين معرفة": "Centralized Configuration" in doc(be + "configuration-specification.md") and "DJANGO_SETTINGS_MODULE" in doc(be + "configuration-specification.md"),  # BE-009
        "AC-11 سياسة الأسرار موثقة": "منع وضع Secrets في Git" in doc(be + "secrets-management-policy.md") and "تدوير المفاتيح وفق سياسة أمنية" in doc(be + "secrets-management-policy.md"),  # BE-010
        "AC-12 متطلبات PostgreSQL معرفة": "لن يتم تصميم أو إنشاء Database Models في هذه المرحلة" in doc(be + "database-connectivity-specification.md") and "Connection Pooling Assessment" in doc(be + "database-connectivity-specification.md"),  # BE-011
        "AC-13 حاجة المعالجة الخلفية مقيَّمة": "لا يتم إدخال Celery وRedis إلى MVP إلا عند إثبات الحاجة" in doc(be + "background-processing-assessment.md") and "Periodic Tasks" in doc(be + "background-processing-assessment.md"),  # BE-012
        "AC-14 متطلبات السجلات موثقة": "Request Correlation IDs" in doc(be + "logging-specification.md") and "Confidential Government Data" in doc(be + "logging-specification.md"),  # BE-013
        "AC-15 استراتيجية الاختبار معرفة": "يجب اختيار الأدوات بعد Compatibility Review" in doc(be + "testing-specification.md") and "قاعدة بيانات اختبار منفصلة" in doc(be + "testing-specification.md"),  # BE-014
        "AC-16 استراتيجية الجودة معرفة": "Naming Conventions" in doc(be + "code-quality-specification.md") and "Test Coverage Policy" in doc(be + "code-quality-specification.md"),  # BE-015
        "AC-17 متطلبات الأمن موثقة": "Backend هو مصدر الحقيقة النهائية للصلاحيات" in doc(be + "backend-security-specification.md") and "SQL Injection Prevention" in doc(be + "backend-security-specification.md"),  # BE-016
        "AC-18 توافق Windows وPowerShell عولج": "ألا تعتمد على Bash فقط" in doc(be + "developer-workflow.md") and "أي إعداد أمني أو تغيير في PowerShell يحتاج موافقة منفصلة" in doc(be + "developer-workflow.md"),  # BE-017
        "AC-19 القرارات المعمارية مسجلة": all(f"ADR-{n}" in register for n in range(1360, 1380)),  # BE-018
        "AC-20 المراجعة والاعتماد مسجلان": creport is not None and "PENDING APPROVAL" in creport,  # BE-020+CR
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
    print("✅ خرجات المرحلة الفرعية 11.1.4 مكتملة ومتسقة — الحالة: PROPOSED — PENDING APPROVAL (بوابة §26)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
