#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة الفرعية 11.1.2 — Workstation Architecture Eng.
GOVSTACK NEXUS — MVB-PH11.1.2 (WSA-001..018 + ADR-11121..11136)
الاستخدام: python scripts/validation/validate-phase-11.1.2.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §23 + معايير القبول 20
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
PENDING = "Proposed — Pending Approval (بوابة §24)"  # حالة كل مخرجات المرحلة

WSA_DOCS = [  # وثائق 11.1.2 الثماني عشرة: (المسار، المعرف، كلمات اتساق)
    ("docs/engineering/development-environment/workstation/workstation-architecture-specification.md", "MVB-PH11.1.2-WSA-001", ["Developer Productivity", "Least Privilege", "AI Engineering لاحقاً", "أسلوب إدارتها", "لا تعتبر الأدوات أو المواصفات الواردة فيها معتمدة أو مثبتة فعلياً", "Docker Desktop — **Conditional**"]),
    ("docs/engineering/development-environment/workstation/operating-system-architecture.md", "MVB-PH11.1.2-WSA-002", ["يجب ألا يصبح المشروع مرتبطاً بنظام Windows فقط", "Supported, subject to setup", "Not assumed", "WSL2 — PENDING EVALUATION", "لا يُفترض أنه ضروري قبل معرفة متطلبات المشروع والجهاز", "Browser-Based Testing"]),
    ("docs/engineering/development-environment/workstation/hardware-requirements-matrix.md", "MVB-PH11.1.2-WSA-003", ["تقديرات تخطيطية أولية وليست قياساً لجهازك أو متطلبات نهائية", "ليس شرطاً لاعتماد المشروع", "يجب إجراء Resource Assessment على الجهاز الحقيقي قبل تحديد المواصفات", "Professional", "غير مطلوب للتطوير الأساسي، وقد يفيد في AI workloads"]),
    ("docs/engineering/development-environment/workstation/software-toolchain-matrix.md", "MVB-PH11.1.2-WSA-004", ["Conditional", "Isolation", "Database Operations", "UI & E2E Testing", "Command Automation"]),
    ("docs/engineering/development-environment/workstation/vscode-configuration-strategy.md", "MVB-PH11.1.2-WSA-005", ["هذه قائمة مرشحة. يجب مراجعة ناشري الإضافات وصلاحياتها وصيانتها قبل اعتمادها", "لا تتم كتابة هذه الملفات أو تعديلها في هذه المرحلة", "Pylance", "GitLens", "Workspace Trust", "عدم وضع Secrets في Workspace Settings"]),
    ("docs/engineering/development-environment/workstation/powershell-automation-strategy.md", "MVB-PH11.1.2-WSA-006", ["هذا هيكل مقترح فقط، ولا يعني إنشاء الملفات", "No Hardcoded Secrets", "No Destructive Default Actions", "Idempotency where appropriate", "وصف واضح ومدخلات ومخرجات وسلوك فشل محدد", "setup-dev.ps1"]),
    ("docs/engineering/development-environment/workstation/git-workstation-strategy.md", "MVB-PH11.1.2-WSA-007", ["عدم حفظ Tokens في ملفات المشروع", "عدم إدراج .env أو ملفات الأسرار في Git", "SSH أو HTTPS وفق سياسة المصادقة المعتمدة", "التحقق من هوية Commit عند الحاجة", "Conflict Resolution", "Tagging"]),
    ("docs/engineering/development-environment/workstation/frontend-toolchain-specification.md", "MVB-PH11.1.2-WSA-008", ["Production Build Validation", "Playwright", "Vitest", "Browser Testing", "Linting"]),
    ("docs/engineering/development-environment/workstation/backend-toolchain-specification.md", "MVB-PH11.1.2-WSA-009", ["Python Dependency Manager", "Isolated Dependencies", "Django System Checks", "Database Connectivity", "Type Checking"]),
    ("docs/engineering/development-environment/workstation/database-tooling-specification.md", "MVB-PH11.1.2-WSA-010", ["دون منح المطور صلاحيات إنتاجية", "psql", "pgAdmin", "DBeaver", "لا يلزم تثبيت جميع هذه الأدوات؛ يتم اختيار ما يلبي احتياجات العمل", "Schema Inspection"]),
    ("docs/engineering/development-environment/workstation/container-tooling-assessment.md", "MVB-PH11.1.2-WSA-011", ["لا يتم تشغيل Docker أو تثبيته قبل الموافقة", "WSL2 Requirements", "License and Usage Terms", "Virtualization Support", "Filesystem Performance", "Should Have"]),
    ("docs/engineering/development-environment/workstation/browser-api-tooling-specification.md", "MVB-PH11.1.2-WSA-012", ["Bruno", "Postman", "curl", "HTTPie", "إدارة API Tokens وعدم وضع Credentials داخل Collections مشتركة دون حماية", "Accessibility Inspection"]),
    ("docs/engineering/development-environment/workstation/workstation-security-baseline.md", "MVB-PH11.1.2-WSA-013", ["عدم تعطيل وسائل حماية Windows لتسهيل التطوير دون سبب موثق ومراجعة أمنية", "Device Encryption", "Trusted Sources", "Controlled Execution", "Encrypted Backup Strategy", "Trusted Connections"]),
    ("docs/engineering/development-environment/workstation/filesystem-storage-strategy.md", "MVB-PH11.1.2-WSA-014", ["govstack-nexus/", "مسارات طويلة بشكل مفرط", "مزامنة ملفات قواعد البيانات المؤقتة مع خدمات Cloud Sync", "تخزين ملفات Secrets داخل Repository", "No Unnecessary Synchronization Conflicts"]),
    ("docs/engineering/development-environment/workstation/resource-management-specification.md", "MVB-PH11.1.2-WSA-015", ["يجب ألا نضيف خدمات تستهلك الموارد دون حاجة مثبتة", "Memory Pressure", "Container Overhead", "Disk I/O", "Network Usage"]),
    ("docs/engineering/development-environment/workstation/backup-recovery-strategy.md", "MVB-PH11.1.2-WSA-016", ["النسخ الاحتياطي للكود لا يغني عن النسخ الاحتياطي لقواعد البيانات أو خدمات التخزين", "Rebuildable Dependencies", "Secrets", "Cache Directories", "Encrypted"]),
    ("docs/engineering/development-environment/workstation/adr-register.md", "MVB-PH11.1.2-WSA-017", ["ADR-11121", "ADR-11136", "Proposed", "C-33", "D-46"]),
    ("docs/engineering/development-environment/workstation/workstation-readiness-report.md", "MVB-PH11.1.2-WSA-018", ["Device Audit: NOT PERFORMED", "System Modifications: NOT AUTHORIZED", "يجب إجراء Device Audit وCompatibility Review والحصول على الموافقات المطلوبة قبل أي تعديل على الجهاز", "لا تعتبر الأدوات أو المواصفات الواردة فيها معتمدة أو مثبتة فعلياً", "بوابة §24"]),
]

ADR_MAPPING = {  # خريطة القرار → الوثيقة التفصيلية (بالأسماء الفعلية)
    21: "operating-system-architecture.md", 22: "operating-system-architecture.md", 23: "operating-system-architecture.md", 24: "hardware-requirements-matrix.md",
    25: "vscode-configuration-strategy.md", 26: "vscode-configuration-strategy.md", 27: "powershell-automation-strategy.md", 28: "git-workstation-strategy.md",
    29: "frontend-toolchain-specification.md", 30: "backend-toolchain-specification.md", 31: "database-tooling-specification.md", 32: "container-tooling-assessment.md",
    33: "browser-api-tooling-specification.md", 34: "workstation-security-baseline.md", 35: "filesystem-storage-strategy.md", 36: "backup-recovery-strategy.md",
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
    print("تدقيق المرحلة الفرعية 11.1.2 — Workstation Architecture Engineering")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق WSA الثماني عشرة ----------
    section("1) وثائق المواصفة الثماني عشرة (WSA-001..018)")  # عنوان
    for rel, doc_id, keywords in WSA_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"معرف الوثيقة صحيح: {doc_id}", doc_id in content, "معرف غائب")  # المعرف
        check(f"حالة معلقة: {doc_id}", PENDING in content, "حالة خاطئة")  # البوابة §24
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-11121..11136 ----------
    section("2) سلسلة قرارات ADR-11121..11136 (الأقسام الأحد عشر)")  # عنوان
    for num in range(11121, 11137):  # 16 قراراً
        matches = list((ROOT / "docs/decisions").glob(f"ADR-{num}-*.md"))  # الملف بالرقم الخماسي الكامل
        check(f"موجد: ADR-{num}", len(matches) == 1, f"الحالة: {len(matches)} ملف")  # الوجود الفريد
        if not matches:  # بلا ملف
            continue  # التالي
        content = matches[0].read_text(encoding="utf-8")  # المحتوى
        name = matches[0].stem  # الاسم
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام أحد عشر: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", PENDING in content, "حالة خاطئة")  # البوابة §24
        check(f"الوثيقة التفصيلية: {name}", f"engineering/development-environment/workstation/{ADR_MAPPING[num - 11100]}" in content, "رابط ناقص")  # الربط بWSA
        check(f"الآثار الثلاثة: {name}", "Security Impact" in content and "Operational Impact" in content and "Testing Impact" in content, "أقسام غائبة")  # امتداد السلسلة
    referenced_ids = set(re.findall(r"ADR-111[2-3]\d(?!\d)", "".join(read(rel) or "" for rel, _, _ in WSA_DOCS)))  # معرفات داخل وثائق WSA
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-1112x/1113x في وثائق WSA يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    register = read("docs/engineering/development-environment/workstation/adr-register.md") or ""  # سجل القرارات
    check("سجل WSA-017 يغطي القرارات الستة عشر", all(f"ADR-{n}" in register for n in range(11121, 11137)), "سجل ناقص")  # الاكتمال
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # السجل المركزي
    check("التسوية C-33 موثقة (معمارية المحطة الموحدة)", "C-33" in dec, "ناقصة")  # C-33
    check("المؤجل D-46 موثق (حدود §23 وDevice Audit)", "D-46" in dec, "ناقص")  # D-46

    # ---------- [3] قيود §23 — لا تثبيت ولا تمكين ولا تعديل جهاز ولا ملفات ----------
    section("3) قيود §23 — تصميم-وثائقي بجرد فعلي (Device Audit NOT PERFORMED)")  # عنوان
    check("لا .vscode/ منشأة (§7.3 حرفياً — يتجمّد غائباً)", not (ROOT / ".vscode").exists(), "دليل تهيئة منشأ")  # §23
    dev_scripts = sorted(p.name for p in (ROOT / "scripts/development").iterdir())  # السكربتات الفعلية
    check("scripts/development كما هي (3 سكربتات — لا setup.ps1 أو start.ps1 المقترحين)", dev_scripts == ["dev-commands.ps1", "dev-up.ps1", "setup-dev.ps1"], f"الحالة: {dev_scripts}")  # §23/§8.2
    script_dirs = sorted(p.name for p in (ROOT / "scripts").iterdir())  # أدلة السكربتات
    check("أدلة scripts كما هي (أربعة — بلا maintenance/validation جديدين)", script_dirs == ["database", "development", "release", "validation"], f"الحالة: {script_dirs}")  # §23
    infra_dir = ROOT / "infrastructure/docker"  # مجلد البنية
    infra_files = sorted(p.name for p in infra_dir.iterdir() if not p.name.startswith("."))  # الملفات
    check("infrastructure/docker كما هو (3 ملفات)", infra_files == ["backend.Dockerfile", "docker-compose.yml", "web.Dockerfile"], f"الحالة: {infra_files}")  # §23
    compose_src = (infra_dir / "docker-compose.yml").read_text(encoding="utf-8")  # التجميع
    check("docker-compose كما هو (الأوسام والخدمات والصحة — بلا قيود resources)", "govstack-nexus-dev" in compose_src and "postgres:16-alpine" in compose_src and "service_healthy" in compose_src and "resources:" not in compose_src, "تجميع متغير")  # §23/WSA-011
    init_sql = (ROOT / "infrastructure/database/init/01-init.sql").read_text(encoding="utf-8")  # التهيئة القائمة
    check("init.sql كما هو (pg_trgm وunaccent)", "pg_trgm" in init_sql and "unaccent" in init_sql, "تهيئة متغيرة")  # §23
    env_dirs = sorted(p.name for p in (ROOT / "infrastructure/environments").iterdir())  # البيئات
    check("infrastructure/environments كما هي (ثلاث placeholder)", env_dirs == ["development", "production", "staging"], f"الحالة: {env_dirs}")  # §23
    infra_dirs = sorted(p.name for p in (ROOT / "infrastructure").iterdir())  # أدلة البنية
    check("أدلة infrastructure كما هي (سبعة)", infra_dirs == ["cache", "database", "docker", "environments", "monitoring", "security", "storage"], f"الحالة: {infra_dirs}")  # §23
    package_dirs = sorted(p.name for p in (ROOT / "packages").iterdir() if not p.name.startswith("."))  # الحزم
    check("packages كما هي (تسع حزم)", package_dirs == ["api-client", "api-contracts", "design-system", "eslint-config", "i18n", "shared-types", "typescript-config", "ui", "utilities"], f"الحالة: {package_dirs}")  # §23
    apps_dirs = sorted(p.name for p in (ROOT / "apps").iterdir())  # التطبيقات
    check("apps كما هي (ثلاثة)", apps_dirs == ["backend", "docs-site", "web"], f"الحالة: {apps_dirs}")  # §23
    root_tests = sorted(p.name for p in (ROOT / "tests").iterdir())  # مجلدات الجذر
    check("tests/ الجذرية كما هي (خمسة معلنة)", root_tests == ["acceptance", "e2e", "interoperability", "performance", "security"], f"الحالة: {root_tests}")  # §23
    workflows = sorted(p.name for p in (ROOT / ".github/workflows").iterdir())  # CI
    check("github/workflows كما هي (ci.yml وحيداً)", workflows == ["ci.yml"], f"الحالة: {workflows}")  # §23
    ci_src = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")  # الخط القائم
    check("ci.yml كما هو (المحفزات والمهام والتثبيت)", "main, develop" in ci_src and "validate-structure" in ci_src and "pnpm install --frozen-lockfile" in ci_src and 'python-version: "3.12"' in ci_src and "node-version: 20" in ci_src, "خط متغير")  # §23
    precommit_src = (ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8")  # الخطافات
    check("pre-commit كما هو (الإصدارات والخطافات والاستثناء)", "v5.0.0" in precommit_src and "v0.8.4" in precommit_src and "v3.1.0" in precommit_src and "\\.md$" in precommit_src, "خطافات متغيرة")  # §23
    env_example = (ROOT / ".env.example").read_text(encoding="utf-8")  # القالب
    check(".env.example كما هو ([مطلوب] و[اختياري] وبلا أسرار)", "[مطلوب]" in env_example and "[اختياري]" in env_example and "لا أسرار حقيقية هنا أبداً" in env_example, "قالب متغير")  # §23
    gitignore_src = (ROOT / ".gitignore").read_text(encoding="utf-8")  # المجهولات
    check(".gitignore كما هو (.env وحاوياته وnode_modules)", ".env" in gitignore_src and ".env.local" in gitignore_src and "node_modules/" in gitignore_src, "مجهولات متغيرة")  # §23
    check("لا .env فعلي بالمستودع", not (ROOT / ".env").exists(), "ملف .env موجود")  # §9
    check("لا .gitattributes منشأ (فجوة مسجلة — بقرار مستقبلي حصراً)", not (ROOT / ".gitattributes").exists(), "ملف منشأ خلافاً للتسجيل")  # §23
    frozen_absent = [".husky", ".gitlab-ci.yml", "Jenkinsfile", "terraform", "k8s", "staging", "uv.lock", "poetry.lock", "Pipfile", "setup.py", "tox.ini", "Development", ".github/workflows/cd.yml"]  # غيابات مجمّدة
    absent_ok = not any((ROOT / p).exists() for p in frozen_absent) and not list(ROOT.rglob("*.tf"))  # صفر ملفات أو أدلة جديدة
    check("لا تثبيت أو بنية أو أدلة جديدة (k8s · terraform · CD · staging · Development/)", absent_ok, "بنية جديدة")  # §23
    makefile_src = (ROOT / "Makefile").read_text(encoding="utf-8")  # الواجهة الموحدة
    check("Makefile كما هو (ROOT-011 وبديل PowerShell)", "ROOT-011" in makefile_src and "dev-commands.ps1" in makefile_src, "واجهة متغيرة")  # §23
    editorconfig_src = (ROOT / ".editorconfig").read_text(encoding="utf-8")  # توحيد المحرر القائم
    check(".editorconfig كما هو (LF وUTF-8 والمسافات)", "end_of_line = lf" in editorconfig_src and "charset = utf-8" in editorconfig_src, "توحيد متغير")  # §23
    package_json = (ROOT / "package.json").read_text(encoding="utf-8")  # الجذر
    check("package.json كما هو (pnpm@9.15.9 · engines · السكربتات)", '"packageManager": "pnpm@9.15.9"' in package_json and '">=20.11.0"' in package_json and '"docker:up"' in package_json, "جذر متغير")  # §23
    pyproject = read("apps/backend/pyproject.toml") or ""  # الاعتماديات
    new_tools = ["uv", "poetry", "mypy", "playwright", "coverage", "bandit", "safety", "pip-audit", "semgrep", "drf-spectacular"]  # أدوات ممنوعة الاعتماد
    check("لا أدوات جديدة مثبتة (pyproject كما هو)", not any(t in pyproject for t in new_tools), "أداة مثبتة")  # §23
    dev_block = pyproject.split("dev = [", 1)[1].split("]", 1)[0] if "dev = [" in pyproject else ""  # كتلة dev
    dev_packages = [l for l in dev_block.splitlines() if l.strip().startswith('"')]  # البنود
    check("أدوات التطوير الثلاث كما هي (pytest · pytest-django · ruff)", all(t in dev_block for t in ["pytest>=8.3,<9", "pytest-django>=4.9,<5", "ruff>=0.8,<1"]) and len(dev_packages) == 3, "اعتمادية جديدة")  # §23
    check("قيود الإصدارات المعلنة كما هي", "Django>=5.1,<5.3" in pyproject and "djangorestframework>=3.15,<3.17" in pyproject and "psycopg[binary]>=3.2,<4" in pyproject, "قيود متغيرة")  # §23
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    prod_markers = ["postgresql://", "postgres://", "ALTER TABLE", "CREATE TABLE", "INSERT INTO", "DROP TABLE", "AKIA", "PRIVATE KEY"]  # ممنوعات
    check("صفر سلاسل قاعدة-إنتاج أو أسرار بالوحدات", not any(m in modules_src_all for m in prod_markers), "سلسلة ممنوعة")  # §15
    module_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # الوحدات
    check("صفر تعديل كود مصدر (45 ملفاً كما هي)", module_py_count == 45, f"الحالة: {module_py_count}")  # §23
    backend_py_count = len([p for p in (ROOT / "apps/backend").rglob("*.py") if "__pycache__" not in p.parts])  # الباك إند
    check("جرد الباك إند كما هو (84 ملفاً)", backend_py_count == 84, f"الحالة: {backend_py_count}")  # §23
    mig_files = [p.name for p in (ROOT / "apps/backend/modules/identity_access/infrastructure/persistence/migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §23
    settings_files = sorted(p.name for p in (ROOT / "apps/backend/config/settings").glob("*.py") if p.name != "__pycache__")  # الإعدادات
    check("الإعدادات كما هي (خمسة — staging غائبة تصميمياً)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"], f"الحالة: {settings_files}")  # §23
    testing_src = read("apps/backend/config/settings/testing.py") or ""  # بيئة الاختبار
    check("testing.py كما هو (SQLite بالذاكرة · MD5 · EAGER)", ":memory:" in testing_src and "MD5PasswordHasher" in testing_src and "TASK_ALWAYS_EAGER" in testing_src, "بيئة متغيرة")  # §23
    urls_src = read("apps/backend/config/urls.py") or ""  # التوجيه
    check("التوجيه كما هو (/api/v1/identity/ + /api/health/)", "api/v1/identity/" in urls_src and "api/health/" in urls_src, "مسارات متغيرة")  # §23
    test_files_present = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/backend/tests").rglob("*.py") if p.name != "__init__.py" and "__pycache__" not in p.parts)  # الاختبارات
    check("ملفات الاختبار الخمسة كما هي (لا اختبارات جديدة)", test_files_present == sorted(TEST_FILES), f"الحالة: {len(test_files_present)} ملف")  # §23
    test_count = sum((ROOT / rel).read_text(encoding="utf-8").count("def test_") for rel in TEST_FILES if (ROOT / rel).exists())  # الدوال
    check("22 اختباراً كما هي (لا إضافة ولا حذف)", test_count == 22, f"الحالة: {test_count}")  # §23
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
    check("حزمة الاختبار المجمدة تمر حياً (22 passed)", pytest_run.returncode == 0 and "22 passed" in pytest_run.stdout, pytest_run.stdout[-160:] or pytest_run.stderr[-160:])  # §23

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    vreport = read("docs/validation/phase-11.1.2-validation-report.md")  # التحقق
    creport = read("docs/reports/phase-11.1.2-completion-report.md")  # الإكمال
    check("تقرير التحقق صادر (MVB-PH11.1.2-VR)", vreport is not None, "غائب")  # التحقق
    check("تقرير الإكمال صادر (MVB-PH11.1.2-CR)", creport is not None, "غائب")  # الإكمال
    check("التقارير تحمل حالة البوابة (PENDING APPROVAL + NOT AUTHORIZED + NOT PERFORMED)", vreport is not None and creport is not None and "PENDING APPROVAL" in vreport and "NOT AUTHORIZED" in vreport and "NOT PERFORMED" in vreport and "PENDING APPROVAL" in creport and "NOT AUTHORIZED" in creport and "NOT PERFORMED" in creport, "حالة ناقصة")  # §24

    # ---------- خلاصة معايير القبول (§22 — 20 بنداً) ----------
    section("خلاصة معايير القبول (§22)")  # عنوان
    def doc(rel: str) -> str:  # مساعد
        return read(rel) or ""  # المحتوى
    ac = {  # خريطة البنود العشرين (§22)
        "AC-01 معمارية المحطة موثقة": "أسلوب إدارتها" in doc("docs/engineering/development-environment/workstation/workstation-architecture-specification.md") and "Least Privilege" in doc("docs/engineering/development-environment/workstation/workstation-architecture-specification.md"),  # WSA-001
        "AC-02 متطلبات OS محددة": "WSL2 — PENDING EVALUATION" in doc("docs/engineering/development-environment/workstation/operating-system-architecture.md") and "Browser-Based Testing" in doc("docs/engineering/development-environment/workstation/operating-system-architecture.md"),  # WSA-002
        "AC-03 ملفات العتاد محددة": "ليس شرطاً لاعتماد المشروع" in doc("docs/engineering/development-environment/workstation/hardware-requirements-matrix.md") and "يجب إجراء Resource Assessment على الجهاز الحقيقي قبل تحديد المواصفات" in doc("docs/engineering/development-environment/workstation/hardware-requirements-matrix.md"),  # WSA-003
        "AC-04 عتاد البرمجيات موثق": "Conditional" in doc("docs/engineering/development-environment/workstation/software-toolchain-matrix.md") and "Isolation" in doc("docs/engineering/development-environment/workstation/software-toolchain-matrix.md"),  # WSA-004
        "AC-05 استراتيجية VS Code محددة": "لا تتم كتابة هذه الملفات أو تعديلها في هذه المرحلة" in doc("docs/engineering/development-environment/workstation/vscode-configuration-strategy.md") and "Terminal Integration" in doc("docs/engineering/development-environment/workstation/vscode-configuration-strategy.md"),  # WSA-005
        "AC-06 حوكمة الإضافات محددة": "مراجعة ناشري الإضافات وصلاحياتها وصيانتها قبل اعتمادها" in doc("docs/engineering/development-environment/workstation/vscode-configuration-strategy.md") and "Pylance" in doc("docs/engineering/development-environment/workstation/vscode-configuration-strategy.md"),  # WSA-005
        "AC-07 معمارية PowerShell موثقة": "وصف واضح ومدخلات ومخرجات وسلوك فشل محدد" in doc("docs/engineering/development-environment/workstation/powershell-automation-strategy.md") and "هذا هيكل مقترح فقط، ولا يعني إنشاء الملفات" in doc("docs/engineering/development-environment/workstation/powershell-automation-strategy.md"),  # WSA-006
        "AC-08 متطلبات Git محددة": "عدم حفظ Tokens في ملفات المشروع" in doc("docs/engineering/development-environment/workstation/git-workstation-strategy.md") and "التحقق من هوية Commit عند الحاجة" in doc("docs/engineering/development-environment/workstation/git-workstation-strategy.md"),  # WSA-007
        "AC-09 عتاد الواجهة محدد": "Playwright" in doc("docs/engineering/development-environment/workstation/frontend-toolchain-specification.md") and "Production Build Validation" in doc("docs/engineering/development-environment/workstation/frontend-toolchain-specification.md"),  # WSA-008
        "AC-10 عتاد الخلفية محدد": "Python Dependency Manager" in doc("docs/engineering/development-environment/workstation/backend-toolchain-specification.md") and "Django System Checks" in doc("docs/engineering/development-environment/workstation/backend-toolchain-specification.md"),  # WSA-009
        "AC-11 أدوات القاعدة مراجعة": "دون منح المطور صلاحيات إنتاجية" in doc("docs/engineering/development-environment/workstation/database-tooling-specification.md") and "DBeaver" in doc("docs/engineering/development-environment/workstation/database-tooling-specification.md"),  # WSA-010
        "AC-12 Docker Desktop مقيّم": "لا يتم تشغيل Docker أو تثبيته قبل الموافقة" in doc("docs/engineering/development-environment/workstation/container-tooling-assessment.md") and "License and Usage Terms" in doc("docs/engineering/development-environment/workstation/container-tooling-assessment.md"),  # WSA-011
        "AC-13 أدوات المتصفح وAPI محددة": "إدارة API Tokens وعدم وضع Credentials داخل Collections مشتركة دون حماية" in doc("docs/engineering/development-environment/workstation/browser-api-tooling-specification.md") and "Bruno" in doc("docs/engineering/development-environment/workstation/browser-api-tooling-specification.md"),  # WSA-012
        "AC-14 خط الأساس الأمني موثق": "عدم تعطيل وسائل حماية Windows لتسهيل التطوير دون سبب موثق ومراجعة أمنية" in doc("docs/engineering/development-environment/workstation/workstation-security-baseline.md") and "Device Encryption" in doc("docs/engineering/development-environment/workstation/workstation-security-baseline.md"),  # WSA-013
        "AC-15 استراتيجية الملفات محددة": "govstack-nexus/" in doc("docs/engineering/development-environment/workstation/filesystem-storage-strategy.md") and "تخزين ملفات Secrets داخل Repository" in doc("docs/engineering/development-environment/workstation/filesystem-storage-strategy.md"),  # WSA-014
        "AC-16 إدارة الموارد موثقة": "يجب ألا نضيف خدمات تستهلك الموارد دون حاجة مثبتة" in doc("docs/engineering/development-environment/workstation/resource-management-specification.md") and "Container Overhead" in doc("docs/engineering/development-environment/workstation/resource-management-specification.md"),  # WSA-015
        "AC-17 استراتيجية النسخ محددة": "النسخ الاحتياطي للكود لا يغني عن النسخ الاحتياطي لقواعد البيانات أو خدمات التخزين" in doc("docs/engineering/development-environment/workstation/backup-recovery-strategy.md") and "Rebuildable Dependencies" in doc("docs/engineering/development-environment/workstation/backup-recovery-strategy.md"),  # WSA-016
        "AC-18 القرارات موثقة": all(f"ADR-{n}" in register for n in range(11121, 11137)),  # WSA-017
        "AC-19 التوافق مراجع": "Supported, subject to setup" in doc("docs/engineering/development-environment/workstation/operating-system-architecture.md") and "Not assumed" in doc("docs/engineering/development-environment/workstation/operating-system-architecture.md"),  # WSA-002 §4.2
        "AC-20 اعتماد خط الأساس معلق بالبوابة": "Device Audit: NOT PERFORMED" in doc("docs/engineering/development-environment/workstation/workstation-readiness-report.md") and creport is not None and "PENDING APPROVAL" in creport,  # WSA-018+CR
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
    print("✅ خرجات المرحلة الفرعية 11.1.2 مكتملة ومتسقة — الحالة: PROPOSED — PENDING APPROVAL (بوابة §24)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
