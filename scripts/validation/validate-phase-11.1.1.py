#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة الفرعية 11.1.1 — Dev Env Requirements Analysis
GOVSTACK NEXUS — MVB-PH11.1.1 (DERA-001..017 + RTM + سجل المفتوح + التقرير)
الاستخدام: python scripts/validation/validate-phase-11.1.1.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + تتبع + قيود §26 + معايير القبول 17
============================================================================
"""
import subprocess  # تشغيل الفاحص المعماري وpytest فعلياً
import sys  # رمز الخروج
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
PENDING = "Proposed — Pending Approval (بوابة §27)"  # حالة كل مخرجات المرحلة

DERA_DOCS = [  # وثائق 11.1.1 السبع عشرة: (المسار، المعرف، كلمات اتساق)
    ("docs/engineering/development-environment/requirements/ders-development-environment-requirements.md", "MVB-PH11.1.1-DERA-001", ["Global Digital Government Engineering Platform", "Pending Architecture Decision", "هذه مجالات المنتج المستهدفة وليست كلها ضمن نطاق التنفيذ الحالي", "Won't Have Now", "No Committed Secrets", "Reproducible Environment Setup", "يجب أن تكون الأوامر موحدة وموثقة"]),
    ("docs/engineering/development-environment/requirements/workstation-requirements.md", "MVB-PH11.1.1-DERA-002", ["لا نحدد مواصفات نهائية قبل معرفة عبء التشغيل الفعلي", "البرامج الضرورية والبرامج الاختيارية", "Docker Desktop", "PostgreSQL Client", "Virtualization"]),
    ("docs/engineering/development-environment/requirements/os-compatibility-requirements.md", "MVB-PH11.1.1-DERA-003", ["Windows Developer Experience مع قابلية تشغيل موثوقة على Linux عند الحاجة", "Line Ending Consistency", ".gitattributes", "end_of_line = lf", "أوامر Windows فقط داخل أدوات البناء والاختبار المشتركة"]),
    ("docs/engineering/development-environment/requirements/frontend-requirements.md", "MVB-PH11.1.1-DERA-004", ["FR-FE-008", "Compatibility Audit", "Production Build Validation", "Design System Development", "Arabic RTL", "English LTR"]),
    ("docs/engineering/development-environment/requirements/backend-requirements.md", "MVB-PH11.1.1-DERA-005", ["FR-BE-010", "Structured Logging", "Type Checking Tool", "يجب فصل اعتماديات Python عن اعتماديات Frontend", "عند الحاجة"]),
    ("docs/engineering/development-environment/requirements/database-requirements.md", "MVB-PH11.1.1-DERA-006", ["FR-DB-010", "Backup & Restore Testing", "Local Native Installation", "الاختيار مؤجل إلى مرحلة Database Environment Engineering بعد دراسة احتياجات الجهاز وسهولة الإدارة والأمان", "Remote Development Service"]),
    ("docs/engineering/development-environment/requirements/dependency-management-requirements.md", "MVB-PH11.1.1-DERA-007", ["Explicit Versioning", "Dependency Locking", "توثيق سبب الاختيار", "2946", "frozen-lockfile"]),
    ("docs/engineering/development-environment/requirements/local-services-requirements.md", "MVB-PH11.1.1-DERA-008", ["لا تتم إضافة Redis أو Celery أو Search Engine تلقائياً", "Future Assessment", "Conditional", "TASK_ALWAYS_EAGER"]),
    ("docs/engineering/development-environment/requirements/containerization-requirements.md", "MVB-PH11.1.1-DERA-009", ["Repeatable Local Environment", "Secure Images", "Service Startup Dependencies", "Pending Evaluation", "إذا تم اعتماد Docker"]),
    ("docs/engineering/development-environment/requirements/api-development-requirements.md", "MVB-PH11.1.1-DERA-010", ["يجب أن يكون OpenAPI هو المرجع التعاقدي بين المكونات", "api-v1.yaml", "API Contract Validation", "Error Response Consistency"]),
    ("docs/engineering/development-environment/requirements/testing-requirements.md", "MVB-PH11.1.1-DERA-011", ["TR-012", "مستقلة عن Production", "Architecture Boundary Tests", ":memory:"]),
    ("docs/engineering/development-environment/requirements/code-quality-requirements.md", "MVB-PH11.1.1-DERA-012", ["لا يتم دمج التغييرات التي تفشل في Quality Gates الإلزامية", "Dependency Scanning", "Secret Scanning", "Build Validation"]),
    ("docs/engineering/development-environment/requirements/security-requirements.md", "MVB-PH11.1.1-DERA-013", ["Credential Leakage", "Sensitive Log Exposure", "بيانات حكومية أو شخصية حقيقية في التطوير", "يجب عدم تسجيل كلمات المرور أو Tokens أو البيانات الحساسة", "Request Correlation"]),
    ("docs/engineering/development-environment/requirements/ci-requirements.md", "MVB-PH11.1.1-DERA-014", ["GitHub Actions مرشح، وليس قراراً معتمداً", "API Contract Validation", "Secret Detection", "Conventional Commits", "Protected Main Branch", "Release Tagging"]),
    ("docs/engineering/development-environment/requirements/requirements-traceability-matrix.md", "MVB-PH11.1.1-DERA-015", ["DER-020", "Developer Workflow Review", "Logging Review", "OpenAPI Validation"]),
    ("docs/engineering/development-environment/requirements/open-decisions-register.md", "MVB-PH11.1.1-DERA-016", ["يجب عدم افتراض الإجابة عن القرارات التالية", "WSL2", "uv أم Poetry", "مواصفات الجهاز المتاحة"]),
    ("docs/engineering/development-environment/requirements/requirements-analysis-report.md", "MVB-PH11.1.1-DERA-017", ["سجل المخاطر", "R-8", "جاهزة للاعتماد عبر بوابة §27", "NOT AUTHORIZED"]),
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
    print("تدقيق المرحلة الفرعية 11.1.1 — Development Environment Requirements Analysis")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق DERA السبع عشرة ----------
    section("1) وثائق المواصفة السبع عشرة (DERA-001..017)")  # عنوان
    for rel, doc_id, keywords in DERA_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"معرف الوثيقة صحيح: {doc_id}", doc_id in content, "معرف غائب")  # المعرف
        check(f"حالة معلقة: {doc_id}", PENDING in content, "حالة خاطئة")  # البوابة §27
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] التتبع والتسجيل (§22 + §21 + §23) ----------
    section("2) التتبع والسجلات (RTM · MoSCoW · القرارات المفتوحة · C-32/D-45)")  # عنوان
    rtm = read("docs/engineering/development-environment/requirements/requirements-traceability-matrix.md") or ""  # المصفوفة
    check("RTM تغطي DER-001..020 كاملة", all(f"DER-{n:03d}" in rtm for n in range(1, 21)), "صفوف ناقصة")  # §22
    ders = read("docs/engineering/development-environment/requirements/ders-development-environment-requirements.md") or ""  # الأم
    check("خريطة تغطية DERS تضم المجالات العشرين", all(f"DER-{n:03d}" in ders for n in range(1, 21)), "خريطة ناقصة")  # §2
    check("تصنيف MoSCoW بالفئات الأربع", all(cat in ders for cat in ["Must Have", "Should Have", "Could Have", "Won't Have Now"]), "فئة ناقصة")  # §21
    register = read("docs/engineering/development-environment/requirements/open-decisions-register.md") or ""  # المفتوح
    check("سجل المفتوح يضم أسئلة §23 العشرة", all(q in register for q in ["PostgreSQL محلياً أم داخل Docker", "Docker Desktop", "uv أم Poetry", "Redis في أول نسخة", "Celery في أول نسخة", "GitHub Actions للـ CI", "WSL2", "مواصفات الجهاز المتاحة", "الخدمات التي يجب تشغيلها محلياً فعلاً"]), "أسئلة ناقصة")  # §23
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # السجل المركزي
    check("التسوية C-32 موثقة (متطلبات البيئة بجرد فعلي)", "C-32" in dec, "ناقصة")  # C-32
    check("المؤجل D-45 موثق (القرارات المفتوحة والحدود §26)", "D-45" in dec, "ناقص")  # D-45

    # ---------- [3] قيود §26 — لا تثبيت ولا إنشاء ولا تعديل ملفات قائمة ----------
    section("3) قيود §26 — تحليلي-وثائقي بجرد فعلي")  # عنوان
    infra_dir = ROOT / "infrastructure/docker"  # مجلد البنية
    infra_files = sorted(p.name for p in infra_dir.iterdir() if not p.name.startswith("."))  # الملفات
    check("infrastructure/docker كما هو (3 ملفات)", infra_files == ["backend.Dockerfile", "docker-compose.yml", "web.Dockerfile"], f"الحالة: {infra_files}")  # §26
    compose_src = (infra_dir / "docker-compose.yml").read_text(encoding="utf-8")  # التجميع
    check("docker-compose كما هو (الأوسام والخدمات والصحة)", "govstack-nexus-dev" in compose_src and "postgres:16-alpine" in compose_src and "service_healthy" in compose_src, "تجميع متغير")  # §26
    init_sql = (ROOT / "infrastructure/database/init/01-init.sql").read_text(encoding="utf-8")  # التهيئة القائمة
    check("init.sql كما هو (pg_trgm وunaccent)", "pg_trgm" in init_sql and "unaccent" in init_sql, "تهيئة متغيرة")  # §26
    env_dirs = sorted(p.name for p in (ROOT / "infrastructure/environments").iterdir())  # البيئات
    check("infrastructure/environments كما هي (ثلاث placeholder)", env_dirs == ["development", "production", "staging"], f"الحالة: {env_dirs}")  # §26
    infra_dirs = sorted(p.name for p in (ROOT / "infrastructure").iterdir())  # أدلة البنية
    check("أدلة infrastructure كما هي (سبعة)", infra_dirs == ["cache", "database", "docker", "environments", "monitoring", "security", "storage"], f"الحالة: {infra_dirs}")  # §26
    dev_scripts = sorted(p.name for p in (ROOT / "scripts/development").iterdir())  # سكربتات التطوير
    check("scripts/development كما هي (3 سكربتات)", dev_scripts == ["dev-commands.ps1", "dev-up.ps1", "setup-dev.ps1"], f"الحالة: {dev_scripts}")  # §26
    script_dirs = sorted(p.name for p in (ROOT / "scripts").iterdir())  # أدلة السكربتات
    check("أدلة scripts كما هي (أربعة)", script_dirs == ["database", "development", "release", "validation"], f"الحالة: {script_dirs}")  # §26
    package_dirs = sorted(p.name for p in (ROOT / "packages").iterdir() if not p.name.startswith("."))  # الحزم
    check("packages كما هي (تسع حزم)", package_dirs == ["api-client", "api-contracts", "design-system", "eslint-config", "i18n", "shared-types", "typescript-config", "ui", "utilities"], f"الحالة: {package_dirs}")  # §26
    apps_dirs = sorted(p.name for p in (ROOT / "apps").iterdir())  # التطبيقات
    check("apps كما هي (ثلاثة)", apps_dirs == ["backend", "docs-site", "web"], f"الحالة: {apps_dirs}")  # §26
    root_tests = sorted(p.name for p in (ROOT / "tests").iterdir())  # مجلدات الجذر
    check("tests/ الجذرية كما هي (خمسة معلنة)", root_tests == ["acceptance", "e2e", "interoperability", "performance", "security"], f"الحالة: {root_tests}")  # §26
    workflows = sorted(p.name for p in (ROOT / ".github/workflows").iterdir())  # CI
    check("github/workflows كما هي (ci.yml وحيداً — لا workflow جديد)", workflows == ["ci.yml"], f"الحالة: {workflows}")  # §26
    ci_src = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")  # الخط القائم
    check("ci.yml كما هو (المحفزات والمهام والتثبيت)", "main, develop" in ci_src and "validate-structure" in ci_src and "pnpm install --frozen-lockfile" in ci_src and 'python-version: "3.12"' in ci_src and "node-version: 20" in ci_src, "خط متغير")  # §26
    precommit_src = (ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8")  # الخطافات
    check("pre-commit كما هو (الإصدارات والخطافات والاستثناء)", "v5.0.0" in precommit_src and "v0.8.4" in precommit_src and "v3.1.0" in precommit_src and "\\.md$" in precommit_src, "خطافات متغيرة")  # §26
    env_example = (ROOT / ".env.example").read_text(encoding="utf-8")  # القالب
    check(".env.example كما هو ([مطلوب] و[اختياري] وبلا أسرار)", "[مطلوب]" in env_example and "[اختياري]" in env_example and "لا أسرار حقيقية هنا أبداً" in env_example, "قالب متغير")  # §26
    gitignore_src = (ROOT / ".gitignore").read_text(encoding="utf-8")  # المجهولات
    check(".gitignore كما هو (.env وحاوياته)", ".env" in gitignore_src and ".env.local" in gitignore_src and "node_modules/" in gitignore_src, "مجهولات متغيرة")  # §26
    check("لا .env فعلي بالمستودع", not (ROOT / ".env").exists(), "ملف .env موجود")  # §16
    check("لا .gitattributes منشأ (فجوة مسجلة — بقرار مستقبلي حصراً)", not (ROOT / ".gitattributes").exists(), "ملف منشأ خلافاً للتسجيل")  # §26/DERA-003
    frozen_absent = [".husky", ".gitlab-ci.yml", "Jenkinsfile", "terraform", "k8s", "staging", "uv.lock", "poetry.lock", "Pipfile", "setup.py", "tox.ini", ".github/workflows/cd.yml"]  # غيابات مجمّدة
    absent_ok = not any((ROOT / p).exists() for p in frozen_absent) and not list(ROOT.rglob("*.tf"))  # صفر ملفات جديدة
    check("لا تثبيت أو بنية جديدة (k8s · terraform · CD · staging.py · مدير بايثون)", absent_ok, "بنية جديدة")  # §26
    makefile_src = (ROOT / "Makefile").read_text(encoding="utf-8")  # الواجهة الموحدة
    check("Makefile كما هو (ROOT-011 وبديل PowerShell)", "ROOT-011" in makefile_src and "dev-commands.ps1" in makefile_src, "واجهة متغيرة")  # §26
    package_json = (ROOT / "package.json").read_text(encoding="utf-8")  # الجذر
    check("package.json كما هو (pnpm@9.15.9 · engines · السكربتات)", '"packageManager": "pnpm@9.15.9"' in package_json and '">=20.11.0"' in package_json and '"docker:up"' in package_json, "جذر متغير")  # §26
    pyproject = read("apps/backend/pyproject.toml") or ""  # الاعتماديات
    new_tools = ["uv", "poetry", "mypy", "playwright", "coverage", "bandit", "safety", "pip-audit", "semgrep", "drf-spectacular"]  # أدوات ممنوعة الاعتماد
    check("لا أدوات جديدة مثبتة (pyproject كما هو)", not any(t in pyproject for t in new_tools), "أداة مثبتة")  # §26
    dev_block = pyproject.split("dev = [", 1)[1].split("]", 1)[0] if "dev = [" in pyproject else ""  # كتلة dev
    dev_packages = [l for l in dev_block.splitlines() if l.strip().startswith('"')]  # البنود
    check("أدوات التطوير الثلاث كما هي (pytest · pytest-django · ruff)", all(t in dev_block for t in ["pytest>=8.3,<9", "pytest-django>=4.9,<5", "ruff>=0.8,<1"]) and len(dev_packages) == 3, "اعتمادية جديدة")  # §26
    check("قيود الإصدارات المعلنة كما هي", "Django>=5.1,<5.3" in pyproject and "djangorestframework>=3.15,<3.17" in pyproject and "psycopg[binary]>=3.2,<4" in pyproject, "قيود متغيرة")  # §26
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    prod_markers = ["postgresql://", "postgres://", "ALTER TABLE", "CREATE TABLE", "INSERT INTO", "DROP TABLE", "AKIA", "PRIVATE KEY"]  # ممنوعات
    check("صفر سلاسل قاعدة-إنتاج أو أسرار بالوحدات", not any(m in modules_src_all for m in prod_markers), "سلسلة ممنوعة")  # §16
    module_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # الوحدات
    check("صفر تعديل كود مصدر (45 ملفاً كما هي)", module_py_count == 45, f"الحالة: {module_py_count}")  # §26
    backend_py_count = len([p for p in (ROOT / "apps/backend").rglob("*.py") if "__pycache__" not in p.parts])  # الباك إند
    check("جرد الباك إند كما هو (84 ملفاً)", backend_py_count == 84, f"الحالة: {backend_py_count}")  # §26
    mig_files = [p.name for p in (ROOT / "apps/backend/modules/identity_access/infrastructure/persistence/migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو (لا ORM Models أو Migrations جديدة)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §26
    settings_files = sorted(p.name for p in (ROOT / "apps/backend/config/settings").glob("*.py") if p.name != "__pycache__")  # الإعدادات
    check("الإعدادات كما هي (خمسة — staging غائبة تصميمياً)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"], f"الحالة: {settings_files}")  # §26
    testing_src = read("apps/backend/config/settings/testing.py") or ""  # بيئة الاختبار
    check("testing.py كما هو (SQLite بالذاكرة · MD5 · EAGER)", ":memory:" in testing_src and "MD5PasswordHasher" in testing_src and "TASK_ALWAYS_EAGER" in testing_src, "بيئة متغيرة")  # §26
    urls_src = read("apps/backend/config/urls.py") or ""  # التوجيه
    check("التوجيه كما هو (/api/v1/identity/ + /api/health/)", "api/v1/identity/" in urls_src and "api/health/" in urls_src, "مسارات متغيرة")  # §26
    test_files_present = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/backend/tests").rglob("*.py") if p.name != "__init__.py" and "__pycache__" not in p.parts)  # الاختبارات
    check("ملفات الاختبار الخمسة كما هي (لا اختبارات جديدة)", test_files_present == sorted(TEST_FILES), f"الحالة: {len(test_files_present)} ملف")  # §26
    test_count = sum((ROOT / rel).read_text(encoding="utf-8").count("def test_") for rel in TEST_FILES if (ROOT / rel).exists())  # الدوال
    check("22 اختباراً كما هي (لا إضافة ولا حذف)", test_count == 22, f"الحالة: {test_count}")  # §26
    raw_sql_absent = ".raw(" not in modules_src_all and "RawSQL" not in modules_src_all  # ORM حصراً
    check("raw SQL بالوحدات صفر", raw_sql_absent, "أثر SQL خام")  # ISA-005
    domain_files = list((ROOT / "apps/backend/modules/identity_access/domain").rglob("*.py"))  # المجال
    domain_pure = all(("django" not in f.read_text(encoding="utf-8")) and ("mapper" not in f.read_text(encoding="utf-8").lower()) and ("transaction" not in f.read_text(encoding="utf-8").lower()) and ("queryset" not in f.read_text(encoding="utf-8").lower()) for f in domain_files)  # النقاء
    check("استقلالية المجال مستمرة", domain_pure and len(domain_files) > 0, "تسريب محتمل")  # حدود DEA-012
    check("صفر tenant في الوحدات", "tenant" not in modules_src_all.lower(), "ذكر tenant")  # ISA-007
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # الحدود
    pytest_run = subprocess.run([sys.executable, "-m", "pytest", "--tb=short", "-q"], capture_output=True, text=True, cwd=ROOT / "apps/backend")  # الحي
    check("حزمة الاختبار المجمدة تمر حياً (22 passed)", pytest_run.returncode == 0 and "22 passed" in pytest_run.stdout, pytest_run.stdout[-160:] or pytest_run.stderr[-160:])  # §26

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    vreport = read("docs/validation/phase-11.1.1-validation-report.md")  # التحقق
    creport = read("docs/reports/phase-11.1.1-completion-report.md")  # الإكمال
    check("تقرير التحقق صادر (MVB-PH11.1.1-VR)", vreport is not None, "غائب")  # التحقق
    check("تقرير الإكمال صادر (MVB-PH11.1.1-CR)", creport is not None, "غائب")  # الإكمال
    check("التقارير تحمل حالة البوابة (PENDING APPROVAL + NOT AUTHORIZED)", vreport is not None and creport is not None and "PENDING APPROVAL" in vreport and "NOT AUTHORIZED" in vreport and "PENDING APPROVAL" in creport and "NOT AUTHORIZED" in creport, "حالة ناقصة")  # §27

    # ---------- خلاصة معايير القبول (§25 — 17 بنداً) ----------
    section("خلاصة معايير القبول (§25)")  # عنوان
    def doc(rel: str) -> str:  # مساعد
        return read(rel) or ""  # المحتوى
    ac = {  # خريطة البنود السبعة عشر (§25)
        "AC-01 متطلبات المشروع التطويرية محددة": "Global Digital Government Engineering Platform" in doc("docs/engineering/development-environment/requirements/ders-development-environment-requirements.md") and "هذه مجالات المنتج المستهدفة وليست كلها ضمن نطاق التنفيذ الحالي" in doc("docs/engineering/development-environment/requirements/ders-development-environment-requirements.md"),  # DERA-001
        "AC-02 Workstation موثقة": "البرامج الضرورية والبرامج الاختيارية" in doc("docs/engineering/development-environment/requirements/workstation-requirements.md"),  # DERA-002
        "AC-03 توافق Windows/Linux محلل": ".gitattributes" in doc("docs/engineering/development-environment/requirements/os-compatibility-requirements.md") and "Linux عند الحاجة" in doc("docs/engineering/development-environment/requirements/os-compatibility-requirements.md"),  # DERA-003
        "AC-04 Frontend موثقة": "Compatibility Audit" in doc("docs/engineering/development-environment/requirements/frontend-requirements.md") and "Design System Development" in doc("docs/engineering/development-environment/requirements/frontend-requirements.md"),  # DERA-004
        "AC-05 Backend موثقة": "يجب فصل اعتماديات Python عن اعتماديات Frontend" in doc("docs/engineering/development-environment/requirements/backend-requirements.md"),  # DERA-005
        "AC-06 Database موثقة": "الاختيار مؤجل إلى مرحلة Database Environment Engineering بعد دراسة احتياجات الجهاز وسهولة الإدارة والأمان" in doc("docs/engineering/development-environment/requirements/database-requirements.md"),  # DERA-006
        "AC-07 إدارة الاعتماديات محددة": "توثيق سبب الاختيار" in doc("docs/engineering/development-environment/requirements/dependency-management-requirements.md"),  # DERA-007
        "AC-08 الخدمات المحلية محددة": "لا تتم إضافة Redis أو Celery أو Search Engine تلقائياً" in doc("docs/engineering/development-environment/requirements/local-services-requirements.md"),  # DERA-008
        "AC-09 متطلبات Docker محللة": "إذا تم اعتماد Docker" in doc("docs/engineering/development-environment/requirements/containerization-requirements.md") and "Pending Evaluation" in doc("docs/engineering/development-environment/requirements/containerization-requirements.md"),  # DERA-009
        "AC-10 تطوير API محدد": "يجب أن يكون OpenAPI هو المرجع التعاقدي بين المكونات" in doc("docs/engineering/development-environment/requirements/api-development-requirements.md"),  # DERA-010
        "AC-11 الاختبار محدد": "TR-012" in doc("docs/engineering/development-environment/requirements/testing-requirements.md") and "مستقلة عن Production" in doc("docs/engineering/development-environment/requirements/testing-requirements.md"),  # DERA-011
        "AC-12 الجودة محددة": "لا يتم دمج التغييرات التي تفشل في Quality Gates الإلزامية" in doc("docs/engineering/development-environment/requirements/code-quality-requirements.md"),  # DERA-012
        "AC-13 الأمن محدد": "Credential Leakage" in doc("docs/engineering/development-environment/requirements/security-requirements.md") and "يجب عدم تسجيل كلمات المرور أو Tokens أو البيانات الحساسة" in doc("docs/engineering/development-environment/requirements/security-requirements.md"),  # DERA-013
        "AC-14 CI محددة": "GitHub Actions مرشح، وليس قراراً معتمداً" in doc("docs/engineering/development-environment/requirements/ci-requirements.md") and "Protected Main Branch" in doc("docs/engineering/development-environment/requirements/ci-requirements.md"),  # DERA-014
        "AC-15 مصفوفة التتبع معدة": all(f"DER-{n:03d}" in rtm for n in range(1, 21)) and "Logging Review" in rtm,  # DERA-015
        "AC-16 القرارات المفتوحة مسجلة": "يجب عدم افتراض الإجابة عن القرارات التالية" in register and "WSL2" in register,  # DERA-016
        "AC-17 مراجعة المتطلبات واعتمادها": "جاهزة للاعتماد عبر بوابة §27" in doc("docs/engineering/development-environment/requirements/requirements-analysis-report.md") and creport is not None and "PENDING APPROVAL" in creport,  # DERA-017+CR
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
    print("✅ خرجات المرحلة الفرعية 11.1.1 مكتملة ومتسقة — الحالة: PROPOSED — PENDING APPROVAL (بوابة §27)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
