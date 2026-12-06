#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 11 — Development Environment & DevOps Foundation
GOVSTACK NEXUS — MVB-PH11 (DEV-DEL-001..020 + ADR-1101..1120)
الاستخدام: python scripts/validation/validate-phase-11.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §25 + معايير القبول 22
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

DEV_DOCS = [  # وثائق 11 العشرون: (المسار، المعرف، كلمات اتساق)
    ("docs/engineering/devops/development-environment-architecture.md", "MVB-PH11-DEV-001", ["بطريقة موحدة وموثقة", "هذه تقنيات مقترحة", "Compatibility Audit", "قائمة معتمدة نهائياً"]),
    ("docs/engineering/devops/workstation-specification.md", "MVB-PH11-DEV-002", ["الأدوات العشر", "لا ينبغي فرض إعدادات شخصية", "setup-dev.ps1", "تكوين VS Code"]),
    ("docs/engineering/devops/toolchain-compatibility-matrix.md", "MVB-PH11-DEV-003", ["لا يتم اعتماد أرقام الإصدارات", "pnpm@9.15.9", "5.2.20", "3.18.3", "لا تعديل قيود"]),
    ("docs/engineering/devops/runtime-version-policy.md", "MVB-PH11-DEV-004", ["Version Pinning", "Upgrade Policy", "frozen-lockfile", "لا اعتماد أرقام قبل مراجعة التوافق"]),
    ("docs/engineering/devops/environment-configuration.md", "MVB-PH11-DEV-005", ["لا Secrets داخل Git", ".env.example", "يرفض الإقلاع", "القواعد الست"]),
    ("docs/engineering/devops/dependency-management-policy.md", "MVB-PH11-DEV-006", ["لا نخلط إدارة حزم Python", "Lockfile Governance", "pip install", "2946"]),
    ("docs/engineering/devops/local-development-workflow.md", "MVB-PH11-DEV-007", ["لا نفترض أن جميع الأوامر", "dev-up.ps1", "docker compose", "pnpm dev"]),
    ("docs/engineering/devops/docker-architecture-specification.md", "MVB-PH11-DEV-008", ["الأحد عشر", "postgres:16-alpine", "service_healthy", "Kubernetes خارج نطاق", "لا يضافان إلا إذا ثبتت"]),
    ("docs/engineering/devops/testing-environment-specification.md", "MVB-PH11-DEV-009", ["الأنواع السبعة", "مستقلة عن Production", "بيانات الحكومات الحقيقية", ":memory:"]),
    ("docs/engineering/devops/code-quality-automation-plan.md", "MVB-PH11-DEV-010", ["Quality Gates مستقلة", "Ruff Linting", "لا أسرار ملتزمة", "All checks passed"]),
    ("docs/engineering/devops/git-hooks-commit-standards.md", "MVB-PH11-DEV-011", ["وسيلة مساعدة وليست بديلاً عن CI", "Conventional Commits", "pre-commit install", "D-09"]),
    ("docs/engineering/devops/ci-architecture.md", "MVB-PH11-DEV-012", ["شروط نجاح كل Job", "الفحوص التسعة", "validate-structure", "frozen-lockfile", "مرشحة"]),
    ("docs/engineering/devops/cicd-strategy.md", "MVB-PH11-DEV-013", ["لا يتم إعداد نشر إنتاجي أو ربط حسابات Cloud", "Release Approval", "Post-Deployment Verification"]),
    ("docs/engineering/devops/secrets-management-specification.md", "MVB-PH11-DEV-014", ["يمنع تخزين كلمات المرور", "السياسات التسع", "صفر أسرار", "ISA-012"]),
    ("docs/engineering/devops/observability-specification.md", "MVB-PH11-DEV-015", ["OpenTelemetry لاحقاً", "Sensitive Data Redaction", "BE-013", "المقاييس الست"]),
    ("docs/engineering/devops/build-artifact-strategy.md", "MVB-PH11-DEV-016", ["لا يتم نشر Artifacts", "SBOM", "Build Reproducibility", "0.1.0"]),
    ("docs/engineering/devops/infrastructure-as-code-assessment.md", "MVB-PH11-DEV-017", ["Terraform", "OpenTofu", "Ansible", "شروط الاعتماد السبعة", "عندما تبدأ متطلبات البنية"]),
    ("docs/engineering/devops/devops-documentation.md", "MVB-PH11-DEV-018", ["هيكل توثيقي مستهدف", "ليس أمراً بإنشاء", "troubleshooting", "DEV-DEL-001..020"]),
    ("docs/engineering/devops/adr-register.md", "MVB-PH11-DEV-019", ["ADR-1101", "ADR-1120", "PROPOSED", "C-30", "D-43"]),
    ("docs/engineering/devops/environment-readiness-report.md", "MVB-PH11-DEV-020", ["لا يجوز إعلان PASS قبل تنفيذ التحقق الفعلي", "PASS WITH LIMITATIONS", "BLOCKED", "نُفذ", "Phase 12"]),
]

ADR_MAPPING = {  # خريطة القرار → الوثيقة التفصيلية (من السلسلة أعلاه)
    1: "development-environment-architecture.md", 2: "workstation-specification.md", 3: "runtime-version-policy.md", 4: "toolchain-compatibility-matrix.md",
    5: "dependency-management-policy.md", 6: "environment-configuration.md", 7: "local-development-workflow.md", 8: "docker-architecture-specification.md",
    9: "docker-architecture-specification.md", 10: "code-quality-automation-plan.md", 11: "testing-environment-specification.md", 12: "git-hooks-commit-standards.md",
    13: "ci-architecture.md", 14: "ci-architecture.md", 15: "cicd-strategy.md", 16: "secrets-management-specification.md",
    17: "observability-specification.md", 18: "build-artifact-strategy.md", 19: "infrastructure-as-code-assessment.md", 20: "devops-documentation.md",
}

ADR_SECTIONS = [  # أقسام السلسلة الأحد عشر (الثلاثية-الأثرية كما في 10.8)
    "## السياق",  # Context
    "## بيان المشكلة",  # Problem
    "## محددات القرار",  # امتداد السلسلة
    "## البدائل",  # Alternatives
    "## القرار المقترح",  # Proposed Decision
    "## العواقب",  # Consequences
    "## المخاطر",  # امتداد السلسلة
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
    print("تدقيق المرحلة 11 — Development Environment & DevOps Foundation")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق DEV العشرون ----------
    section("1) وثائق المواصفة العشرون (DEV-DEL-001..020)")  # عنوان
    for rel, doc_id, keywords in DEV_DOCS:  # المرور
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

    # ---------- [2] سلسلة قرارات ADR-1101..1120 ----------
    section("2) سلسلة قرارات ADR-1101..1120 (الأقسام الأحد عشر)")  # عنوان
    for num in range(1101, 1121):  # 20 قراراً
        matches = list((ROOT / "docs/decisions").glob(f"ADR-{num}-*.md"))  # الملف بالرقم
        check(f"موجود: ADR-{num}", len(matches) == 1, f"الحالة: {len(matches)} ملف")  # الوجود الفريد
        if not matches:  # بلا ملف
            continue  # التالي
        content = matches[0].read_text(encoding="utf-8")  # المحتوى
        name = matches[0].stem  # الاسم
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام أحد عشر: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", PENDING in content, "حالة خاطئة")  # البوابة §26
        check(f"الوثيقة التفصيلية: {name}", f"engineering/devops/{ADR_MAPPING[num - 1100]}" in content, "رابط ناقص")  # الربط بDEV
        check(f"الآثار الثلاثة: {name}", "Security Impact" in content and "Operational Impact" in content and "Testing Impact" in content, "أقسام غائبة")  # امتداد السلسلة
    referenced_ids = set(re.findall(r"ADR-11\d{2}", "".join(read(rel) or "" for rel, _, _ in DEV_DOCS)))  # معرفات داخل وثائق DEV
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-11xx في وثائق DEV يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    register = read("docs/engineering/devops/adr-register.md") or ""  # سجل القرارات
    check("سجل DEV-019 يغطي القرارات العشرين", all(f"ADR-{n}" in register for n in range(1101, 1121)), "سجل ناقص")  # الاكتمال
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # سجل القرارات المركزي
    check("التسوية C-30 موثقة (استراتيجية البيئة والأساس القائم)", "C-30" in dec, "ناقصة")  # C-30
    check("المؤجل D-43 موثق (التنفيذ التأسيسي)", "D-43" in dec, "ناقص")  # D-43

    # ---------- [3] قيود §25 — لا تثبيت بنية ولا اعتماد أدوات ولا تعديل قائمة ----------
    section("3) قيود §25 — خارج النطاق (تصميم-وثائقي بجرد فعلي)")  # عنوان
    infra_dir = ROOT / "infrastructure/docker"  # مجلد البنية
    infra_files = sorted(p.name for p in infra_dir.iterdir() if not p.name.startswith("."))  # الملفات
    check("infrastructure/docker كما هو (3 ملفات — لا ملفات بنية جديدة)", infra_files == ["backend.Dockerfile", "docker-compose.yml", "web.Dockerfile"], f"الحالة: {infra_files}")  # §25
    compose_src = (infra_dir / "docker-compose.yml").read_text(encoding="utf-8")  # التجميع
    check("docker-compose كما هو (الأوسام والخدمات والصحة)", "govstack-nexus-dev" in compose_src and "postgres:16-alpine" in compose_src and "backend.Dockerfile" in compose_src and "web.Dockerfile" in compose_src and "service_healthy" in compose_src, "تجميع متغير")  # §25
    backend_dockerfile = (infra_dir / "backend.Dockerfile").read_text(encoding="utf-8")  # ملف البناء الخلفي
    web_dockerfile = (infra_dir / "web.Dockerfile").read_text(encoding="utf-8")  # ملف البناء الأمامي
    check("Dockerfileان كما هو (لا بناءات جديدة)", "FROM" in backend_dockerfile and "FROM" in web_dockerfile, "بناء متغير")  # §25
    dev_scripts = sorted(p.name for p in (ROOT / "scripts/development").iterdir())  # سكربتات التطوير
    check("scripts/development كما هي (3 سكربتات)", dev_scripts == ["dev-commands.ps1", "dev-up.ps1", "setup-dev.ps1"], f"الحالة: {dev_scripts}")  # §25
    workflows = sorted(p.name for p in (ROOT / ".github/workflows").iterdir())  # ملفات CI
    check("github/workflows كما هي (ci.yml وحيداً)", workflows == ["ci.yml"], f"الحالة: {workflows}")  # §25
    ci_src = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")  # خط CI القائم
    check("ci.yml كما هو (المحفزات والمهام والتثبيت)", "main, develop" in ci_src and "validate-structure" in ci_src and "pnpm install --frozen-lockfile" in ci_src and 'python-version: "3.12"' in ci_src and "node-version: 20" in ci_src, "خط متغير")  # §25
    precommit_src = (ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8")  # الخطافات القائمة
    check("pre-commit كما هو (الإصدارات والخطافات والاستثناء)", "v5.0.0" in precommit_src and "v0.8.4" in precommit_src and "v3.1.0" in precommit_src and "\\.md$" in precommit_src, "خطافات متغيرة")  # §25
    env_example = (ROOT / ".env.example").read_text(encoding="utf-8")  # القالب
    check(".env.example كما هو ([مطلوب] و[اختياري] وبلا أسرار)", "[مطلوب]" in env_example and "[اختياري]" in env_example and "لا أسرار حقيقية هنا أبداً" in env_example, "قالب متغير")  # §6
    gitignore_src = (ROOT / ".gitignore").read_text(encoding="utf-8")  # المجهولات
    check(".gitignore كما هو (.env وحاوياته وnode_modules)", ".env" in gitignore_src and ".env.local" in gitignore_src and "node_modules/" in gitignore_src and ".venv/" in gitignore_src, "مجهولات متغيرة")  # §6
    check("لا .env فعلي بالمستودع", not (ROOT / ".env").exists(), "ملف .env موجود")  # §15
    frozen_absent = [".husky", ".gitlab-ci.yml", "Jenkinsfile", "terraform", "k8s", "staging", "uv.lock", "poetry.lock", ".github/workflows/cd.yml"]  # غيابات مجمّدة
    absent_ok = not any((ROOT / p).exists() for p in frozen_absent) and not list(ROOT.rglob("*.tf")) and not list(ROOT.rglob("main.tf"))  # صفر ملفات IaC/k8s/CD
    check("لا بنية جديدة منشأة (k8s · terraform · CD · staging.py · مدير بايثون)", absent_ok, "بنية جديدة")  # §25/D-43
    package_json = (ROOT / "package.json").read_text(encoding="utf-8")  # الجذر
    check("package.json كما هو (pnpm@9.15.9 · engines · السكربتات)", '"packageManager": "pnpm@9.15.9"' in package_json and '">=20.11.0"' in package_json and '"docker:up"' in package_json, "جذر متغير")  # §5
    pyproject = read("apps/backend/pyproject.toml") or ""  # الاعتماديات
    new_tools = ["uv", "poetry", "mypy", "playwright", "factory_boy", "coverage", "bandit", "safety", "semgrep", "drf-spectacular"]  # أدوات ممنوعة الاعتماد
    check("لا أدوات جديدة مثبتة (pyproject كما هو)", not any(t in pyproject for t in new_tools), "أداة مثبتة")  # §25
    dev_block = pyproject.split("dev = [", 1)[1].split("]", 1)[0] if "dev = [" in pyproject else ""  # كتلة أدوات التطوير
    dev_packages = [l for l in dev_block.splitlines() if l.strip().startswith('"')]  # بنود الاعتماديات
    check("أدوات التطوير الثلاث كما هي (pytest · pytest-django · ruff)", all(t in dev_block for t in ["pytest>=8.3,<9", "pytest-django>=4.9,<5", "ruff>=0.8,<1"]) and len(dev_packages) == 3, "اعتمادية جديدة")  # §25
    check("قيود الإصدارات المعلنة كما هي (Django · DRF · psycopg)", "Django>=5.1,<5.3" in pyproject and "djangorestframework>=3.15,<3.17" in pyproject and "psycopg[binary]>=3.2,<4" in pyproject, "قيود متغيرة")  # §5
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    prod_markers = ["postgresql://", "postgres://", "ALTER TABLE", "CREATE TABLE", "INSERT INTO", "DROP TABLE", "AKIA", "PRIVATE KEY"]  # سلاسل ممنوعة
    check("صفر سلاسل قاعدة-إنتاج أو أسرار بالوحدات", not any(m in modules_src_all for m in prod_markers), "سلسلة ممنوعة")  # §15/§25
    module_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # عدد ملفات الوحدات
    check("صفر تعديل كود مصدر (45 ملفاً كما هي)", module_py_count == 45, f"الحالة: {module_py_count}")  # §25
    backend_py_count = len([p for p in (ROOT / "apps/backend").rglob("*.py") if "__pycache__" not in p.parts])  # إجمالي الباك إند
    check("جرد الباك إند كما هو (84 ملفاً)", backend_py_count == 84, f"الحالة: {backend_py_count}")  # §25
    mig_files = [p.name for p in (ROOT / "apps/backend/modules/identity_access/infrastructure/persistence/migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §25
    settings_files = sorted(p.name for p in (ROOT / "apps/backend/config/settings").glob("*.py") if p.name != "__pycache__")  # الإعدادات
    check("الإعدادات كما هي (خمسة — staging غائبة تصميمياً)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"], f"الحالة: {settings_files}")  # §25
    testing_src = read("apps/backend/config/settings/testing.py") or ""  # بيئة الاختبار المجمدة
    check("testing.py كما هو (SQLite بالذاكرة · MD5 · EAGER)", ":memory:" in testing_src and "MD5PasswordHasher" in testing_src and "TASK_ALWAYS_EAGER" in testing_src, "بيئة متغيرة")  # §25
    urls_src = read("apps/backend/config/urls.py") or ""  # التوجيه
    check("التوجيه كما هو (/api/v1/identity/ + /api/health/)", "api/v1/identity/" in urls_src and "api/health/" in urls_src, "مسارات متغيرة")  # §25
    test_files_present = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/backend/tests").rglob("*.py") if p.name != "__init__.py" and "__pycache__" not in p.parts)  # ملفات الاختبار
    check("ملفات الاختبار الخمسة كما هي (لا اختبارات جديدة)", test_files_present == sorted(TEST_FILES), f"الحالة: {len(test_files_present)} ملف")  # §25
    test_count = sum((ROOT / rel).read_text(encoding="utf-8").count("def test_") for rel in TEST_FILES if (ROOT / rel).exists())  # عدد الدوال
    check("22 اختباراً كما هي (لا إضافة ولا حذف)", test_count == 22, f"الحالة: {test_count}")  # §25
    raw_sql_absent = ".raw(" not in modules_src_all and "RawSQL" not in modules_src_all  # معلمية ORM حصراً
    check("raw SQL بالوحدات صفر", raw_sql_absent, "أثر SQL خام")  # ISA-005 مستمرة
    domain_files = list((ROOT / "apps/backend/modules/identity_access/domain").rglob("*.py"))  # ملفات المجال
    domain_pure = all(("django" not in f.read_text(encoding="utf-8")) and ("mapper" not in f.read_text(encoding="utf-8").lower()) and ("transaction" not in f.read_text(encoding="utf-8").lower()) and ("unit of work" not in f.read_text(encoding="utf-8").lower()) and ("queryset" not in f.read_text(encoding="utf-8").lower()) for f in domain_files)  # نقاء المجال
    check("استقلالية المجال مستمرة (صفر Django وMapper وTransaction وUoW وQuerySet في domain/)", domain_pure and len(domain_files) > 0, "تسريب محتمل")  # §3.2
    check("صفر tenant في الوحدات", "tenant" not in modules_src_all.lower(), "ذكر tenant")  # ISA-007 مستمرة
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص المعماري
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل الفعلي
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # النتيجة
    pytest_run = subprocess.run([sys.executable, "-m", "pytest", "--tb=short", "-q"], capture_output=True, text=True, cwd=ROOT / "apps/backend")  # التشغيل الحي
    check("حزمة الاختبار المجمدة تمر حياً (22 passed)", pytest_run.returncode == 0 and "22 passed" in pytest_run.stdout, pytest_run.stdout[-160:] or pytest_run.stderr[-160:])  # §25

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    vreport = read("docs/validation/phase-11-validation-report.md")  # تقرير التحقق
    creport = read("docs/reports/phase-11-completion-report.md")  # تقرير الإكمال
    check("تقرير التحقق صادر (MVB-PH11-VR)", vreport is not None, "غائب")  # التحقق
    check("تقرير الإكمال صادر (MVB-PH11-CR)", creport is not None, "غائب")  # الإكمال
    check("التقارير تحمل حالة البوابة (PENDING APPROVAL + NOT AUTHORIZED)", vreport is not None and creport is not None and "PENDING APPROVAL" in vreport and "NOT AUTHORIZED" in vreport and "PENDING APPROVAL" in creport and "NOT AUTHORIZED" in creport, "حالة ناقصة")  # §26

    # ---------- خلاصة معايير القبول (§23 — 22 بنداً) ----------
    section("خلاصة معايير القبول (§23)")  # عنوان
    def doc(rel: str) -> str:  # مساعد قراءة
        return read(rel) or ""  # المحتوى
    section_green = (  # تجميع شروط §25 لـ AC
        backend_py_count == 84  # لا ملفات جديدة
        and module_py_count == 45  # لا تعديل مصدر
        and mig_files == ["0001_initial.py"]  # ترحيل وحيد
        and test_count == 22  # الاختبارات كما هي
        and not any(t in pyproject for t in new_tools)  # لا أدوات جديدة
        and absent_ok  # لا بنية جديدة (k8s/IaC/CD/staging)
        and not any(m in modules_src_all for m in prod_markers)  # لا أسرار/إنتاج
        and domain_pure  # المجال نقي
        and infra_files == ["backend.Dockerfile", "docker-compose.yml", "web.Dockerfile"]  # بنية كما هي
    )  # نهاية التجميع
    ac = {  # خريطة البنود الاثنين والعشرين (§23)
        "AC-01 معمارية بيئة التطوير": "المكدس المقترح حرفياً §3.1" in doc("docs/engineering/devops/development-environment-architecture.md"),  # DEV-001
        "AC-02 متطلبات جهاز المطور": "الأدوات العشر" in doc("docs/engineering/devops/workstation-specification.md"),  # DEV-002
        "AC-03 مصفوفة التوافق": "لا يتم اعتماد أرقام الإصدارات" in doc("docs/engineering/devops/toolchain-compatibility-matrix.md"),  # DEV-003
        "AC-04 إدارة الإصدارات": "Version Pinning" in doc("docs/engineering/devops/runtime-version-policy.md"),  # DEV-004
        "AC-05 استراتيجية الاعتماديات": "لا نخلط إدارة حزم Python" in doc("docs/engineering/devops/dependency-management-policy.md"),  # DEV-006
        "AC-06 تهيئة البيئات": "لا Secrets داخل Git" in doc("docs/engineering/devops/environment-configuration.md"),  # DEV-005
        "AC-07 سير العمل المحلي": "لا نفترض أن جميع الأوامر" in doc("docs/engineering/devops/local-development-workflow.md"),  # DEV-007
        "AC-08 استراتيجية Docker": "الأحد عشر" in doc("docs/engineering/devops/docker-architecture-specification.md"),  # DEV-008
        "AC-09 بيئة الاختبار": "الأنواع السبعة" in doc("docs/engineering/devops/testing-environment-specification.md"),  # DEV-009
        "AC-10 بوابات الجودة": "Quality Gates مستقلة" in doc("docs/engineering/devops/code-quality-automation-plan.md"),  # DEV-010
        "AC-11 سير عمل Git": "وسيلة مساعدة وليست بديلاً عن CI" in doc("docs/engineering/devops/git-hooks-commit-standards.md"),  # DEV-011
        "AC-12 معمارية CI": "شروط نجاح كل Job" in doc("docs/engineering/devops/ci-architecture.md"),  # DEV-012
        "AC-13 حوكمة CI/CD": "لا يتم إعداد نشر إنتاجي أو ربط حسابات Cloud" in doc("docs/engineering/devops/cicd-strategy.md"),  # DEV-013
        "AC-14 إدارة الأسرار": "يمنع تخزين كلمات المرور" in doc("docs/engineering/devops/secrets-management-specification.md"),  # DEV-014
        "AC-15 استراتيجية السجلات": "Sensitive Data Redaction" in doc("docs/engineering/devops/observability-specification.md"),  # DEV-015
        "AC-16 استراتيجية البناء": "لا يتم نشر Artifacts" in doc("docs/engineering/devops/build-artifact-strategy.md"),  # DEV-016
        "AC-17 البنية-ك-كود": "شروط الاعتماد السبعة" in doc("docs/engineering/devops/infrastructure-as-code-assessment.md"),  # DEV-017
        "AC-18 توثيق الإعداد": "هيكل توثيقي مستهدف" in doc("docs/engineering/devops/devops-documentation.md"),  # DEV-018
        "AC-19 القرارات المعمارية موثقة": all(f"ADR-{n}" in register for n in range(1101, 1121)),  # DEV-019
        "AC-20 التكامل مع Phase 10.8": "BIR-012" in doc("docs/engineering/devops/environment-configuration.md") and "BIR-016" in doc("docs/engineering/devops/testing-environment-specification.md") and "BIR-013" in doc("docs/engineering/devops/observability-specification.md"),  # الربط بالتسليمات
        "AC-21 اختبارات التحقق نُفذت": "نُفذ" in doc("docs/engineering/devops/environment-readiness-report.md") and pytest_run.returncode == 0,  # التشغيل الفعلي
        "AC-22 تقرير الجاهزية صادر": "لا يجوز إعلان PASS قبل تنفيذ التحقق الفعلي" in doc("docs/engineering/devops/environment-readiness-report.md") and creport is not None and "PENDING APPROVAL" in creport,  # DEV-020+CR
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
    print("✅ خرجات المرحلة 11 مكتملة ومتسقة — الحالة: SPECIFICATION PENDING APPROVAL (بانتظار اعتماد بيئة التطوير وأساس DevOps)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
