#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة الفرعية 11.1 — Development Environment Architecture
GOVSTACK NEXUS — MVB-PH11.1 (DEA-001..015 + ADR-11101..11115)
الاستخدام: python scripts/validation/validate-phase-11.1.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §21 + معايير القبول 16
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
PENDING = "Proposed — Pending Approval (بوابة §22)"  # حالة كل مخرجات المرحلة

DEA_DOCS = [  # وثائق 11.1 الخمس عشرة: (المسار، المعرف، كلمات اتساق)
    ("docs/engineering/development-environment/development-environment-architecture.md", "MVB-PH11.1-DEA-001", ["Consistent", "Environment-Isolated", "المرحلة لا تنفذ هذه المكونات وإنما تحدد معمارية تشغيلها وتكاملها", "الجدول لا يمثل اعتماداً نهائياً", "Simplicity First", "Configuration as Code", "Pending Decision", "الحوكمة التوثيقية", "Future AI Engineering Components"]),
    ("docs/engineering/development-environment/workstation-architecture.md", "MVB-PH11.1-DEA-002", ["لا يعتمد على خصائص Windows وحدها", "بيانات حكومية حساسة على جهاز المطور", "Docker Desktop (if approved)", "PostgreSQL Client", "تنفيذ أوامر المشروع الموثقة", "PowerShell Core"]),
    ("docs/engineering/development-environment/frontend-environment-specification.md", "MVB-PH11.1-DEA-003", ["لا يتم استيراد Django Modules مباشرة داخل Frontend", "API Contracts هي المرجع المشترك للاتفاقيات", "State Management Library دون حاجة فعلية", "Arabic RTL Support", "English LTR Support", "Provider Portal", "Architect Workspace", "تُدار من خلال pnpm"]),
    ("docs/engineering/development-environment/backend-environment-specification.md", "MVB-PH11.1-DEA-004", ["Domain Layer لا يعتمد على Django ORM", "Application Layer ينفذ Use Cases", "لا يتم تشغيل Database Migrations دون مراجعة وموافقة", "Infrastructure Layer يحتوي تفاصيل التخزين والتكامل", "Presentation Layer يتعامل مع HTTP وDRF", "البيئة الافتراضية المعزولة لكل مستنسخة", "الطبقات الأربع"]),
    ("docs/engineering/development-environment/database-environment-specification.md", "MVB-PH11.1-DEA-005", ["لا يتم إنشاء قواعد بيانات أو مستخدمين أو جداول في هذه المرحلة", "Connection Strings", "Migration Governance", "Backup & Recovery Policy", "Tenant Isolation", "Database Access Strategy", "لا تستخدم Production Database للتطوير", "PostgreSQL هو الخيار المقترح"]),
    ("docs/engineering/development-environment/local-services-architecture.md", "MVB-PH11.1-DEA-006", ["يجب عدم تشغيل خدمات غير مطلوبة", "Future Evaluation", "Optional", "Pending", "TASK_ALWAYS_EAGER"]),
    ("docs/engineering/development-environment/docker-architecture.md", "MVB-PH11.1-DEA-007", ["Windows Filesystem Performance", "Health Checks", "لا يتم فرض Docker على المطور", "Network Isolation", "Container Security", "Kubernetes خارج النطاق"]),
    ("docs/engineering/development-environment/api-development-architecture.md", "MVB-PH11.1-DEA-008", ["غير متناسق بين الطرفين", "API Versioning Policy", "Error Response Standard", "Contract Validation", "OpenAPI", "api-v1.yaml"]),
    ("docs/engineering/development-environment/environment-isolation-model.md", "MVB-PH11.1-DEA-009", ["Independent Credentials", "Controlled Access", "Data Management Policy", "غائبة تصميمياً", "production.py", "يرفض الإقلاع"]),
    ("docs/engineering/development-environment/developer-workflow.md", "MVB-PH11.1-DEA-010", ["Review Development Guide", "Validate Toolchain", "Merge Approval", "المصادر الحية", "Conventional Commits", "dev-commands.ps1"]),
    ("docs/engineering/development-environment/development-security-baseline.md", "MVB-PH11.1-DEA-011", ["No Secrets in Git", "Least Privilege", "Vulnerability Scanning", "Protected Branches", "Sensitive Data Redaction", "Environment Separation", "Controlled Permissions"]),
    ("docs/engineering/development-environment/architecture-boundary-matrix.md", "MVB-PH11.1-DEA-012", ["Direct Database Access", "Frontend Rendering Responsibilities", "Business Policy Ownership", "Unapproved Production Changes", "Replacing Architecture Governance", "Phase 10.8"]),
    ("docs/engineering/development-environment/target-directory-structure.md", "MVB-PH11.1-DEA-013", ["هذا تصور مستهدف", "قبل أي تعديل", "integrations", "غائب (لا حاجة معتمدة)", "لا إعادة هيكلة", "أدغن"]),
    ("docs/engineering/development-environment/adr-register.md", "MVB-PH11.1-DEA-014", ["ADR-11101", "ADR-11115", "Proposed", "C-31", "D-44"]),
    ("docs/engineering/development-environment/architecture-review-report.md", "MVB-PH11.1-DEA-015", ["FINAL GOVERNANCE RULE", "لا تعتبر أي تقنية أو أداة أو خدمة أو إعداد معتمداً", "Repository Inspection", "NOT AUTHORIZED", "بوابة §22"]),
]

ADR_MAPPING = {  # خريطة القرار → الوثيقة التفصيلية (بالأسماء الفعلية)
    1: "development-environment-architecture.md", 2: "workstation-architecture.md", 3: "workstation-architecture.md", 4: "frontend-environment-specification.md",
    5: "backend-environment-specification.md", 6: "backend-environment-specification.md", 7: "target-directory-structure.md", 8: "database-environment-specification.md",
    9: "docker-architecture.md", 10: "local-services-architecture.md", 11: "api-development-architecture.md", 12: "environment-isolation-model.md",
    13: "development-security-baseline.md", 14: "developer-workflow.md", 15: "development-environment-architecture.md",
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
    print("تدقيق المرحلة الفرعية 11.1 — Development Environment Architecture")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق DEA الخمس عشرة ----------
    section("1) وثائق المواصفة الخمس عشرة (DEA-001..015)")  # عنوان
    for rel, doc_id, keywords in DEA_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"معرف الوثيقة صحيح: {doc_id}", doc_id in content, "معرف غائب")  # المعرف
        check(f"حالة معلقة: {doc_id}", PENDING in content, "حالة خاطئة")  # البوابة §22
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-11101..11115 ----------
    section("2) سلسلة قرارات ADR-11101..11115 (الأقسام الأحد عشر)")  # عنوان
    for num in range(11101, 11116):  # 15 قراراً
        matches = list((ROOT / "docs/decisions").glob(f"ADR-111{num % 100:02d}-*.md"))  # الملف بالرقم (خمس خانات حصراً)
        check(f"موجد: ADR-{num}", len(matches) == 1, f"الحالة: {len(matches)} ملف")  # الوجود الفريد
        if not matches:  # بلا ملف
            continue  # التالي
        content = matches[0].read_text(encoding="utf-8")  # المحتوى
        name = matches[0].stem  # الاسم
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام أحد عشر: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", PENDING in content, "حالة خاطئة")  # البوابة §22
        check(f"الوثيقة التفصيلية: {name}", f"engineering/development-environment/{ADR_MAPPING[num - 11100]}" in content, "رابط ناقص")  # الربط بDEA
        check(f"الآثار الثلاثة: {name}", "Security Impact" in content and "Operational Impact" in content and "Testing Impact" in content, "أقسام غائبة")  # امتداد السلسلة
    referenced_ids = set(re.findall(r"ADR-111\d{2}(?!\d)", "".join(read(rel) or "" for rel, _, _ in DEA_DOCS)))  # معرفات داخل وثائق DEA
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-111xx في وثائق DEA يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    register = read("docs/engineering/development-environment/adr-register.md") or ""  # سجل القرارات
    check("سجل DEA-014 يغطي القرارات الخمسة عشر", all(f"ADR-{n}" in register for n in range(11101, 11116)), "سجل ناقص")  # الاكتمال
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # سجل القرارات المركزي
    check("التسوية C-31 موثقة (المعمارية الموحدة بجرد فعلي)", "C-31" in dec, "ناقصة")  # C-31
    check("المؤجل D-44 موثق (لا تنفيذ قبل الاعتماد §21)", "D-44" in dec, "ناقص")  # D-44

    # ---------- [3] قيود §21 — لا تثبيت ولا إنشاء ولا تعديل ملفات قائمة ----------
    section("3) قيود §21 — خارج النطاق (تصميم-وثائقي بجرد فعلي)")  # عنوان
    infra_dir = ROOT / "infrastructure/docker"  # مجلد البنية
    infra_files = sorted(p.name for p in infra_dir.iterdir() if not p.name.startswith("."))  # الملفات
    check("infrastructure/docker كما هو (3 ملفات — لا ملفات بنية جديدة)", infra_files == ["backend.Dockerfile", "docker-compose.yml", "web.Dockerfile"], f"الحالة: {infra_files}")  # §21
    compose_src = (infra_dir / "docker-compose.yml").read_text(encoding="utf-8")  # التجميع
    check("docker-compose كما هو (الأوسام والخدمات والصحة)", "govstack-nexus-dev" in compose_src and "postgres:16-alpine" in compose_src and "backend.Dockerfile" in compose_src and "web.Dockerfile" in compose_src and "service_healthy" in compose_src, "تجميع متغير")  # §21
    backend_dockerfile = (infra_dir / "backend.Dockerfile").read_text(encoding="utf-8")  # ملف البناء الخلفي
    web_dockerfile = (infra_dir / "web.Dockerfile").read_text(encoding="utf-8")  # ملف البناء الأمامي
    check("Dockerfileان كما هو (لا بناءات جديدة)", "FROM" in backend_dockerfile and "FROM" in web_dockerfile, "بناء متغير")  # §21
    init_sql = (ROOT / "infrastructure/database/init/01-init.sql").read_text(encoding="utf-8")  # تهيئة التطوير القائمة
    check("init.sql كما هو (pg_trgm وunaccent للتطوير فقط — لا إنشاء جديد)", "pg_trgm" in init_sql and "unaccent" in init_sql, "تهيئة متغيرة")  # §21/§8.3
    env_dirs = sorted(p.name for p in (ROOT / "infrastructure/environments").iterdir())  # بيئات البنية الهيكلية
    check("infrastructure/environments كما هي (ثلاث بيئات placeholder)", env_dirs == ["development", "production", "staging"], f"الحالة: {env_dirs}")  # §21
    infra_dirs = sorted(p.name for p in (ROOT / "infrastructure").iterdir())  # أدلة البنية
    check("أدلة infrastructure كما هي (سبعة — بلا development أو ci جديدين)", infra_dirs == ["cache", "database", "docker", "environments", "monitoring", "security", "storage"], f"الحالة: {infra_dirs}")  # §16/§21
    dev_scripts = sorted(p.name for p in (ROOT / "scripts/development").iterdir())  # سكربتات التطوير
    check("scripts/development كما هي (3 سكربتات)", dev_scripts == ["dev-commands.ps1", "dev-up.ps1", "setup-dev.ps1"], f"الحالة: {dev_scripts}")  # §21
    script_dirs = sorted(p.name for p in (ROOT / "scripts").iterdir())  # أدلة السكربتات
    check("أدلة scripts كما هي (أربعة — بلا سكربت جديد)", script_dirs == ["database", "development", "release", "validation"], f"الحالة: {script_dirs}")  # §21
    package_dirs = sorted(p.name for p in (ROOT / "packages").iterdir() if not p.name.startswith("."))  # الحزم
    check("packages كما هي (تسع حزم — بلا حزمة جديدة)", package_dirs == ["api-client", "api-contracts", "design-system", "eslint-config", "i18n", "shared-types", "typescript-config", "ui", "utilities"], f"الحالة: {package_dirs}")  # §21
    apps_dirs = sorted(p.name for p in (ROOT / "apps").iterdir())  # التطبيقات
    check("apps كما هي (ثلاثة)", apps_dirs == ["backend", "docs-site", "web"], f"الحالة: {apps_dirs}")  # §21
    root_tests = sorted(p.name for p in (ROOT / "tests").iterdir())  # مجلدات الاختبار الجذرية
    check("tests/ الجذرية كما هي (خمسة مجلدات معلنة)", root_tests == ["acceptance", "e2e", "interoperability", "performance", "security"], f"الحالة: {root_tests}")  # §21
    workflows = sorted(p.name for p in (ROOT / ".github/workflows").iterdir())  # ملفات CI
    check("github/workflows كما هي (ci.yml وحيداً)", workflows == ["ci.yml"], f"الحالة: {workflows}")  # §21
    ci_src = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")  # خط CI القائم
    check("ci.yml كما هو (المحفزات والمهام والتثبيت)", "main, develop" in ci_src and "validate-structure" in ci_src and "pnpm install --frozen-lockfile" in ci_src and 'python-version: "3.12"' in ci_src and "node-version: 20" in ci_src, "خط متغير")  # §21
    precommit_src = (ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8")  # الخطافات القائمة
    check("pre-commit كما هو (الإصدارات والخطافات والاستثناء)", "v5.0.0" in precommit_src and "v0.8.4" in precommit_src and "v3.1.0" in precommit_src and "\\.md$" in precommit_src, "خطافات متغيرة")  # §21
    env_example = (ROOT / ".env.example").read_text(encoding="utf-8")  # القالب
    check(".env.example كما هو ([مطلوب] و[اختياري] وبلا أسرار)", "[مطلوب]" in env_example and "[اختياري]" in env_example and "لا أسرار حقيقية هنا أبداً" in env_example, "قالب متغير")  # §14
    gitignore_src = (ROOT / ".gitignore").read_text(encoding="utf-8")  # المجهولات
    check(".gitignore كما هو (.env وحاوياته وnode_modules)", ".env" in gitignore_src and ".env.local" in gitignore_src and "node_modules/" in gitignore_src and ".venv/" in gitignore_src, "مجهولات متغيرة")  # §14
    check("لا .env فعلي بالمستودع", not (ROOT / ".env").exists(), "ملف .env موجود")  # §14
    frozen_absent = [".husky", ".gitlab-ci.yml", "Jenkinsfile", "terraform", "k8s", "staging", "uv.lock", "poetry.lock", "Pipfile", "setup.py", "tox.ini", ".github/workflows/cd.yml"]  # غيابات مجمّدة
    absent_ok = not any((ROOT / p).exists() for p in frozen_absent) and not list(ROOT.rglob("*.tf"))  # صفر ملفات IaC/k8s/CD/قفل بايثون
    check("لا بنية أو تثبيت جديد (k8s · terraform · CD · staging.py · مدير بايثون · Pipfile)", absent_ok, "بنية جديدة")  # §21/D-44
    makefile_src = (ROOT / "Makefile").read_text(encoding="utf-8")  # واجهة الأوامر الموحدة
    check("Makefile كما هو (ROOT-011 وبديل PowerShell)", "ROOT-011" in makefile_src and "dev-commands.ps1" in makefile_src, "واجهة متغيرة")  # §21
    turbo_src = (ROOT / "turbo.json").read_text(encoding="utf-8")  # المهام
    check("turbo.json كما هو (مهام العمل)", '"tasks"' in turbo_src, "مهام متغيرة")  # §21
    workspace_src = (ROOT / "pnpm-workspace.yaml").read_text(encoding="utf-8")  # مساكن pnpm
    check("pnpm-workspace.yaml كما هو (apps/* وpackages/*)", "apps/*" in workspace_src and "packages/*" in workspace_src, "مساكن متغيرة")  # §21
    contract = ROOT / "packages/api-contracts/openapi/api-v1.yaml"  # العقد المشترك القائم
    check("عقد OpenAPI كما هو (api-v1.yaml قائم غير معدل)", contract.exists() and contract.stat().st_size > 0, "عقد مفقود")  # §21
    package_json = (ROOT / "package.json").read_text(encoding="utf-8")  # الجذر
    check("package.json كما هو (pnpm@9.15.9 · engines · السكربتات)", '"packageManager": "pnpm@9.15.9"' in package_json and '">=20.11.0"' in package_json and '"docker:up"' in package_json, "جذر متغير")  # §21
    pyproject = read("apps/backend/pyproject.toml") or ""  # الاعتماديات
    new_tools = ["uv", "poetry", "mypy", "playwright", "coverage", "bandit", "safety", "pip-audit", "semgrep", "drf-spectacular"]  # أدوات ممنوعة الاعتماد
    check("لا أدوات جديدة مثبتة (pyproject كما هو)", not any(t in pyproject for t in new_tools), "أداة مثبتة")  # §21
    dev_block = pyproject.split("dev = [", 1)[1].split("]", 1)[0] if "dev = [" in pyproject else ""  # كتلة أدوات التطوير
    dev_packages = [l for l in dev_block.splitlines() if l.strip().startswith('"')]  # بنود الاعتماديات
    check("أدوات التطوير الثلاث كما هي (pytest · pytest-django · ruff)", all(t in dev_block for t in ["pytest>=8.3,<9", "pytest-django>=4.9,<5", "ruff>=0.8,<1"]) and len(dev_packages) == 3, "اعتمادية جديدة")  # §21
    check("قيود الإصدارات المعلنة كما هي (Django · DRF · psycopg)", "Django>=5.1,<5.3" in pyproject and "djangorestframework>=3.15,<3.17" in pyproject and "psycopg[binary]>=3.2,<4" in pyproject, "قيود متغيرة")  # §21
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    prod_markers = ["postgresql://", "postgres://", "ALTER TABLE", "CREATE TABLE", "INSERT INTO", "DROP TABLE", "AKIA", "PRIVATE KEY"]  # سلاسل ممنوعة
    check("صفر سلاسل قاعدة-إنتاج أو أسرار بالوحدات", not any(m in modules_src_all for m in prod_markers), "سلسلة ممنوعة")  # §14/§21
    module_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # عدد ملفات الوحدات
    check("صفر تعديل كود مصدر (45 ملفاً كما هي)", module_py_count == 45, f"الحالة: {module_py_count}")  # §21
    backend_py_count = len([p for p in (ROOT / "apps/backend").rglob("*.py") if "__pycache__" not in p.parts])  # إجمالي الباك إند
    check("جرد الباك إند كما هو (84 ملفاً)", backend_py_count == 84, f"الحالة: {backend_py_count}")  # §21
    mig_files = [p.name for p in (ROOT / "apps/backend/modules/identity_access/infrastructure/persistence/migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو (لا ORM Models أو Migrations جديدة)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §21/§8.3
    settings_files = sorted(p.name for p in (ROOT / "apps/backend/config/settings").glob("*.py") if p.name != "__pycache__")  # الإعدادات
    check("الإعدادات كما هي (خمسة — staging غائبة تصميمياً)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"], f"الحالة: {settings_files}")  # §21
    testing_src = read("apps/backend/config/settings/testing.py") or ""  # بيئة الاختبار المجمدة
    check("testing.py كما هو (SQLite بالذاكرة · MD5 · EAGER)", ":memory:" in testing_src and "MD5PasswordHasher" in testing_src and "TASK_ALWAYS_EAGER" in testing_src, "بيئة متغيرة")  # §14
    urls_src = read("apps/backend/config/urls.py") or ""  # التوجيه
    check("التوجيه كما هو (/api/v1/identity/ + /api/health/)", "api/v1/identity/" in urls_src and "api/health/" in urls_src, "مسارات متغيرة")  # §21
    test_files_present = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/backend/tests").rglob("*.py") if p.name != "__init__.py" and "__pycache__" not in p.parts)  # ملفات الاختبار
    check("ملفات الاختبار الخمسة كما هي (لا اختبارات جديدة)", test_files_present == sorted(TEST_FILES), f"الحالة: {len(test_files_present)} ملف")  # §21
    test_count = sum((ROOT / rel).read_text(encoding="utf-8").count("def test_") for rel in TEST_FILES if (ROOT / rel).exists())  # عدد الدوال
    check("22 اختباراً كما هي (لا إضافة ولا حذف)", test_count == 22, f"الحالة: {test_count}")  # §21
    raw_sql_absent = ".raw(" not in modules_src_all and "RawSQL" not in modules_src_all  # معلمية ORM حصراً
    check("raw SQL بالوحدات صفر", raw_sql_absent, "أثر SQL خام")  # ISA-005 مستمرة
    domain_files = list((ROOT / "apps/backend/modules/identity_access/domain").rglob("*.py"))  # ملفات المجال
    domain_pure = all(("django" not in f.read_text(encoding="utf-8")) and ("mapper" not in f.read_text(encoding="utf-8").lower()) and ("transaction" not in f.read_text(encoding="utf-8").lower()) and ("unit of work" not in f.read_text(encoding="utf-8").lower()) and ("queryset" not in f.read_text(encoding="utf-8").lower()) for f in domain_files)  # نقاء المجال
    check("استقلالية المجال مستمرة (صفر Django وMapper وTransaction وUoW وQuerySet في domain/)", domain_pure and len(domain_files) > 0, "تسريب محتمل")  # حد §15 الثالث
    check("صفر tenant في الوحدات", "tenant" not in modules_src_all.lower(), "ذكر tenant")  # ISA-007 مستمرة
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص المعماري
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل الفعلي
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # الحدود §15
    pytest_run = subprocess.run([sys.executable, "-m", "pytest", "--tb=short", "-q"], capture_output=True, text=True, cwd=ROOT / "apps/backend")  # التشغيل الحي
    check("حزمة الاختبار المجمدة تمر حياً (22 passed)", pytest_run.returncode == 0 and "22 passed" in pytest_run.stdout, pytest_run.stdout[-160:] or pytest_run.stderr[-160:])  # §21

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    vreport = read("docs/validation/phase-11.1-validation-report.md")  # تقرير التحقق
    creport = read("docs/reports/phase-11.1-completion-report.md")  # تقرير الإكمال
    check("تقرير التحقق صادر (MVB-PH11.1-VR)", vreport is not None, "غائب")  # التحقق
    check("تقرير الإكمال صادر (MVB-PH11.1-CR)", creport is not None, "غائب")  # الإكمال
    check("التقارير تحمل حالة البوابة (PENDING APPROVAL + NOT AUTHORIZED)", vreport is not None and creport is not None and "PENDING APPROVAL" in vreport and "NOT AUTHORIZED" in vreport and "PENDING APPROVAL" in creport and "NOT AUTHORIZED" in creport, "حالة ناقصة")  # بوابة §22

    # ---------- خلاصة معايير القبول (§19 — 16 بنداً) ----------
    section("خلاصة معايير القبول (§19)")  # عنوان
    def doc(rel: str) -> str:  # مساعد قراءة
        return read(rel) or ""  # المحتوى
    ac = {  # خريطة البنود الستة عشر (§19)
        "AC-01 معمارية بيئة التطوير موثقة": "Simplicity First" in doc("docs/engineering/development-environment/development-environment-architecture.md") and "Future AI Engineering Components" in doc("docs/engineering/development-environment/development-environment-architecture.md"),  # DEA-001
        "AC-02 مسؤوليات Workstation محددة": "تنفيذ أوامر المشروع الموثقة" in doc("docs/engineering/development-environment/workstation-architecture.md") and "بيانات حكومية حساسة على جهاز المطور" in doc("docs/engineering/development-environment/workstation-architecture.md"),  # DEA-002
        "AC-03 بيئة الواجهة الأمامية محددة": "تُدار من خلال pnpm" in doc("docs/engineering/development-environment/frontend-environment-specification.md") and "State Management Library دون حاجة فعلية" in doc("docs/engineering/development-environment/frontend-environment-specification.md"),  # DEA-003
        "AC-04 بيئة الواجهة الخلفية محددة": "Application Layer ينفذ Use Cases" in doc("docs/engineering/development-environment/backend-environment-specification.md") and "لا يتم تشغيل Database Migrations دون مراجعة وموافقة" in doc("docs/engineering/development-environment/backend-environment-specification.md"),  # DEA-004
        "AC-05 بيئة قاعدة البيانات محددة": "لا يتم إنشاء قواعد بيانات أو مستخدمين أو جداول في هذه المرحلة" in doc("docs/engineering/development-environment/database-environment-specification.md"),  # DEA-005
        "AC-06 الخدمات المحلية موثقة": "يجب عدم تشغيل خدمات غير مطلوبة" in doc("docs/engineering/development-environment/local-services-architecture.md"),  # DEA-006
        "AC-07 استراتيجية Docker مراجعة": "لا يتم فرض Docker على المطور" in doc("docs/engineering/development-environment/docker-architecture.md") and "Windows Filesystem Performance" in doc("docs/engineering/development-environment/docker-architecture.md"),  # DEA-007
        "AC-08 معمارية تطوير API موثقة": "Contract Validation" in doc("docs/engineering/development-environment/api-development-architecture.md") and "غير متناسق بين الطرفين" in doc("docs/engineering/development-environment/api-development-architecture.md"),  # DEA-008
        "AC-09 عزل البيئات محدد": "Independent Credentials" in doc("docs/engineering/development-environment/environment-isolation-model.md") and "Controlled Access" in doc("docs/engineering/development-environment/environment-isolation-model.md"),  # DEA-009
        "AC-10 سير عمل المطور موثق": "المصادر الحية" in doc("docs/engineering/development-environment/developer-workflow.md") and "Merge Approval" in doc("docs/engineering/development-environment/developer-workflow.md"),  # DEA-010
        "AC-11 الأمن التطويري مراجع": "No Secrets in Git" in doc("docs/engineering/development-environment/development-security-baseline.md") and "Sensitive Data Redaction" in doc("docs/engineering/development-environment/development-security-baseline.md"),  # DEA-011
        "AC-12 الحدود المعمارية محددة": "Replacing Architecture Governance" in doc("docs/engineering/development-environment/architecture-boundary-matrix.md") and "Unapproved Production Changes" in doc("docs/engineering/development-environment/architecture-boundary-matrix.md"),  # DEA-012
        "AC-13 الهيكل المستهدف مراجع": "هذا تصور مستهدف" in doc("docs/engineering/development-environment/target-directory-structure.md") and "قبل أي تعديل" in doc("docs/engineering/development-environment/target-directory-structure.md"),  # DEA-013
        "AC-14 القرارات المعمارية موثقة": all(f"ADR-{n}" in register for n in range(11101, 11116)),  # DEA-014
        "AC-15 التكامل مع Phase 10.8 مراجع": "Phase 10.8" in doc("docs/engineering/development-environment/architecture-boundary-matrix.md") and "BIR" in doc("docs/engineering/development-environment/development-environment-architecture.md"),  # DEA-012+001
        "AC-16 اعتماد القرارات قبل التنفيذ": all(list((ROOT / "docs/decisions").glob(f"ADR-111{n % 100:02d}-*.md")) and PENDING in list((ROOT / "docs/decisions").glob(f"ADR-111{n % 100:02d}-*.md"))[0].read_text(encoding="utf-8") for n in range(11101, 11116)) and "FINAL GOVERNANCE RULE" in doc("docs/engineering/development-environment/architecture-review-report.md"),  # كل القرارات معلقة بالبوابة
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
    print("✅ خرجات المرحلة الفرعية 11.1 مكتملة ومتسقة — الحالة: PROPOSED — PENDING APPROVAL (بوابة §22)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
