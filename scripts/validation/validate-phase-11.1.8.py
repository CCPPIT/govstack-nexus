#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة الفرعية 11.1.8 — Local Development Workflow
GOVSTACK NEXUS — MVB-PH11.1.8 (LDW-001..015 + ADR-11186..11197)
الاستخدام: python scripts/validation/validate-phase-11.1.8.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §24 + معايير القبول 18
============================================================================
"""
import subprocess  # تشغيل فاحص 11.1.7 والطبقات وpytest فعلياً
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
PENDING = "Proposed — Pending Approval (بوابة §25)"  # حالة كل مخرجات المرحلة

LDW_DOCS = [  # وثائق 11.1.8 الخمس عشرة: (المسار، المعرف، كلمات اتساق)
    ("docs/engineering/development-environment/workflow/local-development-workflow.md", "MVB-PH11.1.8-LDW-001", ["One Project — One Consistent Development Workflow", "LDW-001", "LDW-012", "Workflow Scripts: NOT AUTHORIZED", "Container Execution: NOT AUTHORIZED", "Safe Shutdown"]),
    ("docs/engineering/development-environment/workflow/developer-command-architecture.md", "MVB-PH11.1.8-LDW-002", ["dev:check", "dev:doctor", "dev:clean", "هذه أسماء منطقية مقترحة، وليست أوامر موجودة حالياً", "pnpm Workspace الخاص بـ JavaScript/TypeScript", "docs-site", "ROOT-011"]),
    ("docs/engineering/development-environment/workflow/development-profiles.md", "MVB-PH11.1.8-LDW-003", ["Minimal Development Profile", "Standard Development Profile", "Extended Development Profile", "لا يفرض تشغيله داخل Docker", "Mailpit", "MinIO", "Decision Drivers" if False else "DBE-003"]),
    ("docs/engineering/development-environment/workflow/environment-validation-design.md", "MVB-PH11.1.8-LDW-004", ["NOT APPLICABLE", "NOT CHECKED", "هذا مثال توضيحي وليس تقرير فحص حقيقي", "منع تشغيل Production Configuration محلياً دون قصد", "Configuration Loading", "Secret Retrieval", "Disk Space"]),
    ("docs/engineering/development-environment/workflow/startup-orchestration-design.md", "MVB-PH11.1.8-LDW-005", ["يجب تعديل الترتيب النهائي وفق الاعتماديات الفعلية للتطبيق", "Backend Readiness", "[1/3]", "Retry محدود ومدروس", "تجنب تعارض المنافذ"]),
    ("docs/engineering/development-environment/workflow/service-readiness-specification.md", "MVB-PH11.1.8-LDW-006", ["Liveness", "Readiness", "Dependency Health", "NOT REQUIRED", "Development Profile: MINIMAL", "Overall Status: READY"]),
    ("docs/engineering/development-environment/workflow/testing-workflow-design.md", "MVB-PH11.1.8-LDW-007", ["جزءاً من Development Workflow", "الثقيلة في كل تعديل صغير", "Contract Tests", "Smoke Tests", "Stop or Keep Environment Running", "format:check"]),
    ("docs/engineering/development-environment/workflow/logging-diagnostics-design.md", "MVB-PH11.1.8-LDW-008", ["Frontend Logs", "Development Tool Logs", "Port Conflict", "Failed Test", "Suggested Resolution", "كلمات المرور أو Tokens أو أي بيانات سرية"]),
    ("docs/engineering/development-environment/workflow/error-recovery-specification.md", "MVB-PH11.1.8-LDW-009", ["لا تنفذ Database Reset دون موافقة", "حفظ تفاصيل الخطأ قبل محاولة الإصلاح", "Inspect Migration State Before Action", "Identify Conflicting Process", "لا تحذف Volumes تلقائياً"]),
    ("docs/engineering/development-environment/workflow/shutdown-cleanup-design.md", "MVB-PH11.1.8-LDW-010", ["Preserve Persistent Data", "Never Automatically Delete", "Preserve by Default", "لا يمس الملفات المصدرية أبداً", "docker compose down"]),
    ("docs/engineering/development-environment/workflow/powershell-automation-specification.md", "MVB-PH11.1.8-LDW-011", ["هذا تصميم مستقبلي، وليس ملفات تم إنشاؤها", "dev-commands.ps1", "setup-dev.ps1", "Idempotency where applicable", "موافقة صريحة وتأكيداً واضحاً", "طبقة معقدة تخفي الأخطاء", "Destructive"]),
    ("docs/engineering/development-environment/workflow/port-management-register.md", "MVB-PH11.1.8-LDW-012", ["8025", "9001", "هذه منافذ افتراضية توضيحية وليست منافذ معتمدة", "Minimal Port Exposure", "Port Conflict Detection", "Host/Container Port Separation"]),
    ("docs/engineering/development-environment/workflow/developer-onboarding-guide.md", "MVB-PH11.1.8-LDW-013", ["تعليمات شفهية غير موثقة", "Data Backup and Restore", "Repository Setup", "Troubleshooting", "دليل موحد"]),
    ("docs/engineering/development-environment/workflow/adr-register.md", "MVB-PH11.1.8-LDW-014", ["ADR-11186", "ADR-11197", "PROPOSED ×12", "إزاحة", "C-39", "جميع القرارات في هذه الوثيقة PROPOSED"]),
    ("docs/engineering/development-environment/workflow/local-workflow-readiness-report.md", "MVB-PH11.1.8-LDW-015", ["Workflow Scripts: NOT AUTHORIZED", "Container Execution: NOT AUTHORIZED", "بوابة §25", "11.1.9 — Development Configuration", "Accidental Data Deletion", "Simple Script Architecture"]),
]

ADR_STATUS = {n: "PROPOSED" for n in range(11186, 11198)}  # حالة §20 الحرفية (PROPOSED ×12 — بإزاحة +5 عن معرفات §20 المعلنة)

ADR_MAPPING = {  # خريطة القرار → الوثيقة التفصيلية (بالأسماء الفعلية — معرف كامل)
    11186: "developer-command-architecture.md", 11187: "development-profiles.md", 11188: "startup-orchestration-design.md", 11189: "service-readiness-specification.md", 11190: "powershell-automation-specification.md",
    11191: "testing-workflow-design.md", 11192: "logging-diagnostics-design.md", 11193: "shutdown-cleanup-design.md", 11194: "port-management-register.md", 11195: "developer-onboarding-guide.md",
    11196: "developer-command-architecture.md", 11197: "error-recovery-specification.md",
}

ADR_SECTIONS = [  # أقسام السلسلة الأحد عشر (الثلاثية-الأثرية كما في المراحل الموحدة)
    "## السياق",  # Context
    "## بيان المشكلة",  # Problem
    "## محددات القرار",  # Decision Drivers
    "## البدائل",  # Options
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
    print("تدقيق المرحلة الفرعية 11.1.8 — Local Development Workflow")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق LDW الخمس عشرة ----------
    section("1) وثائق المواصفة الخمس عشرة (LDW-001..015)")  # عنوان
    for rel, doc_id, keywords in LDW_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"معرف الوثيقة صحيح: {doc_id}", doc_id in content, "معرف غائب")  # المعرف
        check(f"حالة معلقة: {doc_id}", PENDING in content, "حالة خاطئة")  # البوابة §25
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-11186..11197 ----------
    section("2) سلسلة قرارات ADR-11186..11197 (الأقسام الأحد عشر + حالة §20 — بإزاحة +5)")  # عنوان
    for num in range(11186, 11198):  # القرارات الاثنا عشر
        matches = list((ROOT / "docs/decisions").glob(f"ADR-{num}-*.md"))  # الملف بالرقم
        check(f"موجد: ADR-{num}", len(matches) == 1, f"الحالة: {len(matches)} ملف")  # الوجود الفريد
        if not matches:  # بلا ملف
            continue  # التالي
        content = matches[0].read_text(encoding="utf-8")  # المحتوى
        name = matches[0].stem  # الاسم
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام أحد عشر: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", PENDING in content, "حالة خاطئة")  # البوابة §25
        check(f"حالة §20 الحرفية (PROPOSED): {name}", "حالة §20 الحرفية: PROPOSED" in content, "حالة غائبة")  # حالة §20
        check(f"الوثيقة التفصيلية: {name}", f"engineering/development-environment/workflow/{ADR_MAPPING[num]}" in content, "رابط ناقص")  # الربط بLDW
        check(f"الآثار الثلاثة: {name}", "Security Impact" in content and "Operational Impact" in content and "Testing Impact" in content, "أقسام غائبة")  # امتداد السلسلة
    referenced_ids = set(re.findall(r"ADR-(1118[6-9]|1119[0-7])(?!\d)", "".join(read(rel) or "" for rel, _, _ in LDW_DOCS)))  # معرفات داخل وثائق LDW
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"ADR-{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-11186..11197 في وثائق LDW يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    register = read("docs/engineering/development-environment/workflow/adr-register.md") or ""  # سجل القرارات
    check("سجل LDW-014 يغطي القرارات الاثني عشر", all(f"ADR-{n}" in register for n in range(11186, 11198)), "سجل ناقص")  # الاكتمال
    check("توزيع حالة §20 (PROPOSED ×12)", all(ADR_STATUS[n] == "PROPOSED" for n in ADR_STATUS) and "PROPOSED ×12" in register, "توزيع خاطئ")  # §20
    check("الإزاحة +5 موثقة (تعارض معرفات §20 مع سلسلة 11.1.7 المسجلة)", "إزاحة" in register and "ADR-11181" in register, "إزاحة غير موثقة")  # التوثيق
    check("قرارات سلسلة 11.1.7 المسجلة لم تتمس (ADR-11181..11185)", all(list((ROOT / "docs/decisions").glob(f"ADR-{n}-*.md")) for n in range(11181, 11186)), "سلف متغير")  # بلا دمج ولا إعادة ترقيم
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # السجل المركزي
    check("التسوية C-39 موثقة (سير العمل بجرد فعلي وإزاحة السلسلة)", "C-39" in dec, "ناقصة")  # C-39
    check("المؤجل D-52 موثق (حدود §24 الأحد عشر وNOT AUTHORIZED الثنائي)", "D-52" in dec, "ناقص")  # D-52

    # ---------- [3] قيود §24 — لا سكربتات ولا تشغيل ولا تعديل ----------
    section("3) قيود §24 — تصميم-وثائقي بجرد فعلي (Workflow Scripts & Container Execution NOT AUTHORIZED)")  # عنوان
    ps1_all = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*.ps1") if "node_modules" not in p.parts)  # السكربتات
    check("السكربتات الأربعة كما هي (الثلاثة التطويرية + init-git — لا سكربتات جديدة بأي مكان)", ps1_all == ["scripts/development/dev-commands.ps1", "scripts/development/dev-up.ps1", "scripts/development/setup-dev.ps1", "scripts/release/init-git.ps1"], f"الحالة: {ps1_all}")  # §24 (Workflow Scripts NOT AUTHORIZED)
    check("صفر سكربتات الهيكل المقترح (check-environment/doctor/status/logs...)", not any(n in " ".join(ps1_all) for n in ["check-environment", "doctor", "status", "logs", "start.ps1", "stop.ps1", "restart", "validate-config", "test.ps1", "clean.ps1"]), "سكربت مقترح منشأ")  # §24 (§15.1 تصميم مستقبلي)
    dc_src = (ROOT / "scripts/development/dev-commands.ps1").read_text(encoding="utf-8")  # الجسد
    check("dev-commands.ps1 كما هو (ValidateSet الثماني + Stop + التوجيه الموحد)", "ValidateSet(\"install\", \"dev\", \"build\", \"lint\", \"test\", \"typecheck\", \"format\", \"clean\")" in dc_src and "$ErrorActionPreference = \"Stop\"" in dc_src and "switch ($Command)" in dc_src, "سكربت متغير")  # §24
    du_src = (ROOT / "scripts/development/dev-up.ps1").read_text(encoding="utf-8")  # الجسد
    check("dev-up.ps1 كما هو (الخطوات الثلاث الحرفية)", "[1/3] تشغيل خدمات البنية التحتية (PostgreSQL + Redis)" in du_src and "[2/3] تطبيق ترحيلات قاعدة البيانات" in du_src and "[3/3] تشغيل خوادم التطوير عبر Turborepo" in du_src, "سكربت متغير")  # §24
    sd_src = (ROOT / "scripts/development/setup-dev.ps1").read_text(encoding="utf-8")  # الجسد
    check("setup-dev.ps1 كما هو (فحص node/pnpm/python/git)", '@("node", "pnpm", "python", "git")' in sd_src and "exit 1" in sd_src, "سكربت متغير")  # §24
    makefile_src = (ROOT / "Makefile").read_text(encoding="utf-8")  # الجسد
    check("Makefile كما هو (الأهداف بلا dev:* — لا واجهة جديدة)", "docker compose -f infrastructure/docker/docker-compose.yml up -d" in makefile_src and "لا يمس الملفات المصدرية أبداً" in makefile_src and "dev:check" not in makefile_src and "dev:start" not in makefile_src, "Makefile متغير")  # §24 (تعديل Repository محظور)
    workflows = sorted(p.name for p in (ROOT / ".github/workflows").iterdir() if p.is_file())  # الخطوط
    check("workflows كما هي (ci.yml وحيداً — لا CI/CD Pipelines جديدة)", workflows == ["ci.yml"], f"الحالة: {workflows}")  # §24
    ci_src = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")  # القائم
    check("ci.yml كما هو (بلا مرحلة Docker — كما في 11.1.7)", 'python-version: "3.12"' in ci_src and "pytest tests/unit -q" in ci_src and "docker" not in ci_src.lower(), "خط متغير")  # §24
    dockerfiles = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and p.name.lower().endswith("dockerfile") and "node_modules" not in p.parts)  # الصور
    check("Dockerfiles كما هي (المعلنان فقط)", dockerfiles == ["infrastructure/docker/backend.Dockerfile", "infrastructure/docker/web.Dockerfile"], f"الحالة: {dockerfiles}")  # §24 (تشغيل Docker محظور)
    compose_extra = [p.name for p in list(ROOT.rglob("*.yml")) + list(ROOT.rglob("*.yaml")) if p.name.lower().startswith("compose") and "node_modules" not in p.parts]  # الزائد
    check("صفر compose.yaml إضافية (بلا إنشاء)", not compose_extra, f"الحالة: {compose_extra}")  # §24
    check("دليل infrastructure/containers/ غير منشأ", not (ROOT / "infrastructure/containers").exists(), "دليل منشأ")  # §24
    compose_src = (ROOT / "infrastructure/docker/docker-compose.yml").read_text(encoding="utf-8")  # القائم
    frozen_compose = ["postgres:16-alpine", "redis:7-alpine", "nexus-postgres", "nexus-redis", "nexus-backend", "nexus-celery", "nexus-web", "nexus_pgdata", "nexus_redisdata", "pg_isready", "service_healthy", "5432:5432", "6379:6379", "8000:8000", "3000:3000"]  # المجمدة
    check("docker-compose.yml كما هو (الخمس الحاويات — لا إنشاء ولا حذف Containers)", all(k in compose_src for k in frozen_compose) and compose_src.count("healthcheck:") == 2, "compose متغير")  # §24
    env_example = (ROOT / ".env.example").read_text(encoding="utf-8")  # القالب
    check(".env.example كما هو (بلا تعديل Environment Variables)", "STORAGE_BACKEND=local" in env_example and "AI_PROVIDER=none" in env_example and "EMAIL_" not in env_example, "قالب متغير")  # §24
    check("لا .env فعلي بالمستودع", not (ROOT / ".env").exists(), "ملف .env موجود")  # §24
    test_src = (ROOT / "apps/backend/config/settings/testing.py").read_text(encoding="utf-8")  # الاختبار
    check("testing.py كما هو (:memory: + EAGER — بلا تنفيذ Migrations جديدة)", '\":memory:\"' in test_src and "CELERY_TASK_ALWAYS_EAGER = True" in test_src, "إعدادات متغيرة")  # §24
    mig_files = [p.name for p in (ROOT / "apps/backend/modules/identity_access/infrastructure/persistence/migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو (لا تنفيذ Migrations)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §24
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # الوحدات
    check("صفر استيراد redis/celery داخل modules", not any(m in modules_src_all for m in ["import redis", "from redis", "import celery", "from celery"]), "استيراد وسيط")  # §24
    pyproject = read("apps/backend/pyproject.toml") or ""  # الاعتماديات
    frozen_deps = ['"Django>=5.1,<5.3"', '"djangorestframework>=3.15,<3.17"', '"celery[redis]>=5.4,<6"', '"redis>=5.0,<7"', '"python-dotenv>=1.0,<2"', '"psycopg[binary]>=3.2,<4"']  # الست
    check("اعتماديات التشغيل الست كما هي (لا تثبيت أدوات)", all(d in pyproject for d in frozen_deps), "اعتمادية متغيرة")  # §24
    check("لا اعتماديات سير عمل جديدة (بلا docker/testcontainers)", not any(t in pyproject.lower() for t in ["docker", "testcontainers"]), "اعتمادية مثبتة")  # §24
    dev_block = pyproject.split("dev = [", 1)[1].split("]", 1)[0] if "dev = [" in pyproject else ""  # كتلة dev
    dev_packages = [l for l in dev_block.splitlines() if l.strip().startswith('\"')]  # البنود
    check("أدوات التطوير الثلاث كما هي (dev trio)", all(t in dev_block for t in ["pytest>=8.3,<9", "pytest-django>=4.9,<5", "ruff>=0.8,<1"]) and len(dev_packages) == 3, "اعتمادية جديدة")  # §24
    gitignore_src = (ROOT / ".gitignore").read_text(encoding="utf-8")  # التجاهل
    check(".gitignore كما هو (.venv/ و*.sqlite3 و.env)", ".venv/" in gitignore_src and "*.sqlite3" in gitignore_src and ".env" in gitignore_src, "تجاهل متغير")  # §24
    check("لا .vscode/ منشأة", not (ROOT / ".vscode").exists(), "دليل منشأ")  # §24
    backend_py_count = len([p for p in (ROOT / "apps/backend").rglob("*.py") if "__pycache__" not in p.parts])  # الباك إند
    check("جرد الباك إند كما هو (84 ملفاً)", backend_py_count == 84, f"الحالة: {backend_py_count}")  # §24
    modules_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # الوحدات
    check("صفر Models جديدة (45 ملفاً كما هي)", modules_py_count == 45, f"الحالة: {modules_py_count}")  # §24
    integrations_count = len([p for p in (ROOT / "integrations").rglob("*") if p.is_file()])  # التكاملات
    check("integrations كما هي (27 ملفاً)", integrations_count == 27, f"الحالة: {integrations_count}")  # §24
    package_dirs = sorted(p.name for p in (ROOT / "packages").iterdir() if not p.name.startswith("."))  # الحزم
    check("packages كما هي (تسع حزم)", package_dirs == ["api-client", "api-contracts", "design-system", "eslint-config", "i18n", "shared-types", "typescript-config", "ui", "utilities"], f"الحالة: {package_dirs}")  # §24
    lock = (ROOT / "pnpm-lock.yaml").read_text(encoding="utf-8", errors="ignore")  # القفل
    check("pnpm-lock.yaml كما هو (2946 سطراً — Lockfiles ضد Drift)", lock.count("\n") == 2946, f"الحالة: {lock.count(chr(10))} سطر")  # §24
    web_src_files = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/web/src").rglob("*") if p.is_file())  # الواجهة
    check("apps/web/src كما هي (26 ملفاً)", len(web_src_files) == 26, f"الحالة: {len(web_src_files)}")  # §24
    precommit_src = (ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8")  # الخطافات
    check("pre-commit كما هو (v5.0.0/v0.8.4/v3.1.0)", "v5.0.0" in precommit_src and "v0.8.4" in precommit_src and "v3.1.0" in precommit_src, "خطافات متغيرة")  # §24
    sql_files = [p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*.sql") if "node_modules" not in p.parts and "__pycache__" not in p.parts]  # SQL
    check("ملف SQL واحد كما هو (لا إنشاء قواعد بيانات)", sql_files == ["infrastructure/database/init/01-init.sql"], f"الحالة: {sql_files}")  # §24
    dump_files = [p.name for p in ROOT.rglob("*") if p.suffix in {".dump", ".backup", ".sql.gz"} and "node_modules" not in p.parts]  # النسخ
    check("صفر ملفات نسخ جديدة (لا حذف Volumes ولا إنشاء قواعد)", not dump_files, f"الحالة: {dump_files}")  # §24
    check("وثائق المراحل السابقة كما هي (containers ×15 + local-services ×20)", len(list((ROOT / "docs/engineering/development-environment/containers").glob("*.md"))) == 16 and len(list((ROOT / "docs/engineering/development-environment/local-services").glob("*.md"))) == 20, "سلاسل سابقة متغيرة")  # السلسلة
    prev = subprocess.run([sys.executable, str(ROOT / "scripts/validation/validate-phase-11.1.7.py")], capture_output=True, text=True, cwd=ROOT)  # سلف المرحلة (يسلسل 11.1.6 و11.1.5 والطبقات وpytest)
    check("فاحص المرحلة السابقة 11.1.7 يمر (سلسلة الاعتماديات)", prev.returncode == 0, prev.stdout[-160:] or prev.stderr[-160:])  # السلسلة
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # الحدود
    pytest_run = subprocess.run([sys.executable, "-m", "pytest", "--tb=short", "-q"], capture_output=True, text=True, cwd=ROOT / "apps/backend")  # الحي
    check("حزمة الاختبار المجمدة تمر حياً (22 passed على :memory: + EAGER)", pytest_run.returncode == 0 and "22 passed" in pytest_run.stdout, pytest_run.stdout[-160:] or pytest_run.stderr[-160:])  # §24

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    vreport = read("docs/validation/phase-11.1.8-validation-report.md")  # التحقق
    creport = read("docs/reports/phase-11.1.8-completion-report.md")  # الإكمال
    check("تقرير التحقق صادر (MVB-PH11.1.8-VR)", vreport is not None, "غائب")  # التحقق
    check("تقرير الإكمال صادر (MVB-PH11.1.8-CR)", creport is not None, "غائب")  # الإكمال
    check("التقارير تحمل حالة البوابة (PENDING APPROVAL + NOT AUTHORIZED الثنائي)", vreport is not None and creport is not None and all(s in vreport for s in ["PENDING APPROVAL", "Workflow Scripts: NOT AUTHORIZED", "Container Execution: NOT AUTHORIZED"]) and all(s in creport for s in ["PENDING APPROVAL", "Workflow Scripts: NOT AUTHORIZED", "Container Execution: NOT AUTHORIZED"]), "حالة ناقصة")  # §25

    # ---------- خلاصة معايير القبول (§22 — 18 بنداً) ----------
    section("خلاصة معايير القبول (§22)")  # عنوان
    def doc(rel: str) -> str:  # مساعد
        return read(rel) or ""  # المحتوى
    ldw = "docs/engineering/development-environment/workflow/"  # الدليل
    ac = {  # خريطة البنود الثمانية عشر (§22)
        "AC-01 توثيق دورة التطوير المحلية": "One Project — One Consistent Development Workflow" in doc(ldw + "local-development-workflow.md") and "Safe Shutdown" in doc(ldw + "local-development-workflow.md"),  # LDW-001
        "AC-02 تحديد واجهة أوامر موحدة": "هذه أسماء منطقية مقترحة، وليست أوامر موجودة حالياً" in doc(ldw + "developer-command-architecture.md") and "dev:doctor" in doc(ldw + "developer-command-architecture.md"),  # LDW-002
        "AC-03 تحديد Development Profiles": "لا يفرض تشغيله داخل Docker" in doc(ldw + "development-profiles.md") and "Extended Development Profile" in doc(ldw + "development-profiles.md"),  # LDW-003
        "AC-04 تحديد Environment Validation": "NOT APPLICABLE" in doc(ldw + "environment-validation-design.md") and "Configuration Loading" in doc(ldw + "environment-validation-design.md"),  # LDW-004
        "AC-05 تحديد Startup Sequence": "يجب تعديل الترتيب النهائي وفق الاعتماديات الفعلية للتطبيق" in doc(ldw + "startup-orchestration-design.md") and "[1/3]" in doc(ldw + "startup-orchestration-design.md"),  # LDW-005
        "AC-06 توثيق Readiness Checks": "Dependency Health" in doc(ldw + "service-readiness-specification.md") and "Development Profile: MINIMAL" in doc(ldw + "service-readiness-specification.md"),  # LDW-006
        "AC-07 تحديد Testing Workflow": "الثقيلة في كل تعديل صغير" in doc(ldw + "testing-workflow-design.md") and "Smoke Tests" in doc(ldw + "testing-workflow-design.md"),  # LDW-007
        "AC-08 تحديد Logging Strategy": "Frontend Logs" in doc(ldw + "logging-diagnostics-design.md") and "Development Tool Logs" in doc(ldw + "logging-diagnostics-design.md"),  # LDW-008
        "AC-09 تحديد Diagnostics Workflow": "Suggested Resolution" in doc(ldw + "logging-diagnostics-design.md") and "Port Conflict" in doc(ldw + "logging-diagnostics-design.md"),  # LDW-008
        "AC-10 تحديد Error Recovery": "لا تنفذ Database Reset دون موافقة" in doc(ldw + "error-recovery-specification.md") and "Inspect Migration State Before Action" in doc(ldw + "error-recovery-specification.md"),  # LDW-009
        "AC-11 توثيق Safe Shutdown": "Preserve Persistent Data" in doc(ldw + "shutdown-cleanup-design.md") and "docker compose down" in doc(ldw + "shutdown-cleanup-design.md"),  # LDW-010
        "AC-12 حماية Persistent Data": "Never Automatically Delete" in doc(ldw + "shutdown-cleanup-design.md") and "Preserve by Default" in doc(ldw + "shutdown-cleanup-design.md"),  # LDW-010
        "AC-13 توثيق PowerShell Script Standards": "هذا تصميم مستقبلي، وليس ملفات تم إنشاؤها" in doc(ldw + "powershell-automation-specification.md") and "موافقة صريحة وتأكيداً واضحاً" in doc(ldw + "powershell-automation-specification.md"),  # LDW-011
        "AC-14 توثيق Port Management": "هذه منافذ افتراضية توضيحية وليست منافذ معتمدة" in doc(ldw + "port-management-register.md") and "Minimal Port Exposure" in doc(ldw + "port-management-register.md"),  # LDW-012
        "AC-15 ربط Workflow مع Monorepo": "pnpm Workspace الخاص بـ JavaScript/TypeScript" in doc(ldw + "developer-command-architecture.md") and "docs-site" in doc(ldw + "developer-command-architecture.md"),  # LDW-002 §16
        "AC-16 توثيق Developer Onboarding": "تعليمات شفهية غير موثقة" in doc(ldw + "developer-onboarding-guide.md") and "Data Backup and Restore" in doc(ldw + "developer-onboarding-guide.md"),  # LDW-013
        "AC-17 مراجعة جميع ADRs": "PROPOSED ×12" in doc(ldw + "adr-register.md") and "ADR-11197" in doc(ldw + "adr-register.md"),  # LDW-014
        "AC-18 إصدار Readiness Report": creport is not None and "PENDING APPROVAL" in creport and "Workflow Scripts: NOT AUTHORIZED" in creport,  # LDW-015+CR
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
    print("✅ خرجات المرحلة الفرعية 11.1.8 مكتملة ومتسقة — الحالة: PROPOSED — PENDING APPROVAL (بوابة §25)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
