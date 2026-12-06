#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة الفرعية 11.1.9 — Development Configuration
GOVSTACK NEXUS — MVB-PH11.1.9 (CFG-001..016 + ADR-11198..11210)
الاستخدام: python scripts/validation/validate-phase-11.1.9.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §24 + معايير القبول 18
============================================================================
"""
import subprocess  # تشغيل فاحص 11.1.8 والطبقات وpytest فعلياً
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

CFG_DOCS = [  # وثائق 11.1.9 الست عشرة: (المسار، المعرف، كلمات اتساق)
    ("docs/engineering/development-environment/configuration/configuration-architecture.md", "MVB-PH11.1.9-CFG-001", ["Configuration is externalized, validated, environment-specific, and securely managed", "CFG-001", "CFG-012", "Secret Rotation", "Configuration Drift", "يجب عدم وضع الأسرار ضمن Default Configuration", "Configuration Files: NOT AUTHORIZED", "Secret Store"]),
    ("docs/engineering/development-environment/configuration/environment-separation-specification.md", "MVB-PH11.1.9-CFG-002", ["Development", "Testing", "CI", "Staging", "Production", "يمنع استخدام Production Secrets أو Production Database داخل بيئة التطوير أو الاختبار", "staging.py", "Logging Policy مناسبة"]),
    ("docs/engineering/development-environment/configuration/frontend-configuration-specification.md", "MVB-PH11.1.9-CFG-003", ["NEXT_PUBLIC_", "Server-Only", "عدم اعتبار المتغير العام وسيلة لحماية البيانات", "Private Secrets في Client Bundle", "NEXT_PUBLIC_API_BASE_URL", "api-client"]),
    ("docs/engineering/development-environment/configuration/backend-configuration-specification.md", "MVB-PH11.1.9-CFG-004", ["هذه بنية مقترحة، ويجب مراجعتها مع بنية Django الفعلية قبل إنشائها", "staging.py", "Django Secret Key", "CORS Configuration", "إعدادات ما قبل الإنتاج", "إلزامياً في الإنتاج"]),
    ("docs/engineering/development-environment/configuration/environment-variables-registry.md", "MVB-PH11.1.9-CFG-005", ["UPPER_SNAKE_CASE", "هذه أسماء توضيحية وليست قائمة نهائية معتمدة", "القائمة النهائية يجب أن تُشتق من متطلبات التطبيقات والتكاملات المعتمدة", "DJANGO_SECRET_KEY", "EXTERNAL_API_KEY", "[مطلوب]"]),
    ("docs/engineering/development-environment/configuration/secrets-management-architecture.md", "MVB-PH11.1.9-CFG-006", ["Django Secret Key", "Database Password", "Signing Keys", "External API Keys", "Service Credentials", "Object Storage Credentials", "Revocation", "لا يعني ذكر هذه الخيارات اعتماد مزود معين", "Strong Candidate", "Future Evaluation"]),
    ("docs/engineering/development-environment/configuration/configuration-loading-specification.md", "MVB-PH11.1.9-CFG-007", ["Application Startup", "Load Defaults", "Retrieve Required Secrets", "Validate Schema", "Validate Dependencies", "Build Settings Object", "Application Ready"]),
    ("docs/engineering/development-environment/configuration/configuration-validation-rules.md", "MVB-PH11.1.9-CFG-008", ["منع Debug في Production", "يجب إيقاف بدء التطبيق", "عدم عرض قيمته السرية", "عدم وجود Secrets فارغة", "عدم وجود إعدادات متناقضة"]),
    ("docs/engineering/development-environment/configuration/configuration-precedence-policy.md", "MVB-PH11.1.9-CFG-009", ["Approved Runtime Configuration", "Environment-Specific Values", "Application Defaults", "ألا تُفترض قاعدة عامة تتعارض مع سلوك Next.js أو Django أو Docker", "تجنب وجود مصادر متعددة لنفس القيمة دون سياسة واضحة"]),
    ("docs/engineering/development-environment/configuration/feature-flags-assessment.md", "MVB-PH11.1.9-CFG-010", ["AI Architect", "Building Block Composer", "Government Sandbox", "Advanced Compliance", "Experimental Integrations", "Feature Flags ليست بديلاً عن Authentication أو Authorization", "أي نظام Feature Flags مركزي أو ديناميكي يخضع لتصميم واعتماد مستقل"]),
    ("docs/engineering/development-environment/configuration/external-integration-configuration.md", "MVB-PH11.1.9-CFG-011", ["Government Identity Providers", "Payment Providers", "Messaging Services", "Building Block Implementations", "AI Model Providers", "Object Storage Providers", "Monitoring Services", "Provider ID", "Credentials Reference", "Retry Policy", "Health Check", "يجب عدم وضع جميع التكاملات في إعدادات عامة واحدة دون فصل واضح"]),
    ("docs/engineering/development-environment/configuration/configuration-change-management.md", "MVB-PH11.1.9-CFG-012", ["Change Request", "Impact Analysis", "Security Review", "Configuration Update", "Audit Record", "Rollback", "لا يجب أن يؤدي تغيير Configuration إلى تعديل غير مقصود في بيئات أخرى"]),
    ("docs/engineering/development-environment/configuration/configuration-drift-detection.md", "MVB-PH11.1.9-CFG-013", ["اختلاف إعدادات Staging عن المرجع المعتمد", "تغيير Database Endpoint دون تسجيل", "استخدام Debug في بيئة غير تطويرية", "وجود متغير غير موثق", "Infrastructure as Code", "Deployment Policy Checks"]),
    ("docs/engineering/development-environment/configuration/configuration-documentation-standard.md", "MVB-PH11.1.9-CFG-014", ["يجب أن تكون الوثائق متزامنة مع ملفات الإعدادات الفعلية", "يجب عدم افتراض أن ملف .env واحد مناسب لجميع الخدمات أو البيئات", "Sensitive", "Owner", "هذا هيكل مقترح، ولا يعني إنشاء هذه الملفات حالياً"]),
    ("docs/engineering/development-environment/configuration/configuration-security-checklist.md", "MVB-PH11.1.9-CFG-015", ["Real User Data", "Production Secrets", "External APIs", "Developer Friendly", "Structured", "Least Privilege", "Public Secret Exposure", "معطل إلزامياً"]),
    ("docs/engineering/development-environment/configuration/configuration-readiness-report.md", "MVB-PH11.1.9-CFG-016", ["Configuration Files: NOT AUTHORIZED", "Secrets Management Setup: NOT AUTHORIZED", "Environment Changes: NOT AUTHORIZED", "بوابة §25", "11.1.10 — Dependency Management", "Debug Enabled in Production", "Environment Mixing"]),
]

ADR_STATUS = {n: "PROPOSED" for n in range(11198, 11211)}  # حالة §20 الحرفية (PROPOSED ×13 — بإزاحة +7 عن معرفات §20 المعلنة)

ADR_MAPPING = {  # خريطة القرار → الوثيقة التفصيلية (بالأسماء الفعلية — معرف كامل)
    11198: "configuration-architecture.md", 11199: "environment-separation-specification.md", 11200: "environment-variables-registry.md", 11201: "frontend-configuration-specification.md", 11202: "backend-configuration-specification.md",
    11203: "configuration-validation-rules.md", 11204: "secrets-management-architecture.md", 11205: "configuration-precedence-policy.md", 11206: "feature-flags-assessment.md", 11207: "external-integration-configuration.md",
    11208: "configuration-change-management.md", 11209: "configuration-drift-detection.md", 11210: "configuration-documentation-standard.md",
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
    print("تدقيق المرحلة الفرعية 11.1.9 — Development Configuration & Environment Management")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق CFG الست عشرة ----------
    section("1) وثائق المواصفة الست عشرة (CFG-001..016)")  # عنوان
    for rel, doc_id, keywords in CFG_DOCS:  # المرور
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

    # ---------- [2] سلسلة قرارات ADR-11198..11210 ----------
    section("2) سلسلة قرارات ADR-11198..11210 (الأقسام الأحد عشر + حالة §20 — بإزاحة +7)")  # عنوان
    for num in range(11198, 11211):  # القرارات الثلاثة عشر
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
        check(f"الوثيقة التفصيلية: {name}", f"engineering/development-environment/configuration/{ADR_MAPPING[num]}" in content, "رابط ناقص")  # الربط بCFG
        check(f"الآثار الثلاثة: {name}", "Security Impact" in content and "Operational Impact" in content and "Testing Impact" in content, "أقسام غائبة")  # امتداد السلسلة
    referenced_ids = set(re.findall(r"ADR-(1119[89]|112[01][0-9])(?!\d)", "".join(read(rel) or "" for rel, _, _ in CFG_DOCS)))  # معرفات داخل وثائق CFG
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"ADR-{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-11198..11210 في وثائق CFG يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    register = read("docs/architecture/repository/repository-decisions.md") or ""  # السجل المركزي
    check("الإزاحة +7 موثقة بالسجل المركزي (تعارض معرفات §20 مع سلسلة 11.1.8)", "إزاحة السلسلة +7" in register and "11191..11203" in register, "إزاحة غير موثقة")  # التوثيق
    check("قرارات سلسلة 11.1.7 المسجلة لم تتم (ADR-11181..11185)", all(list((ROOT / "docs/decisions").glob(f"ADR-{n}-*.md")) for n in range(11181, 11186)), "سلف متغير")  # بلا دمج
    check("قرارات سلسلة 11.1.8 المسجلة لم تتم (ADR-11186..11197)", all(list((ROOT / "docs/decisions").glob(f"ADR-{n}-*.md")) for n in range(11186, 11198)), "سلف متغير")  # بلا دمج
    check("التسوية C-40 موثقة (معمارية التكوين بجرد فعلي وإزاحة السلسلة)", "C-40" in register, "ناقصة")  # C-40
    check("المؤجل D-53 موثق (حدود §24 الاثنا عشر وNOT AUTHORIZED الثلاثي)", "D-53" in register, "ناقص")  # D-53

    # ---------- [3] قيود §24 — لا ملفات تكوين ولا أسرار ولا تغيير بيئة ----------
    section("3) قيود §24 — تصميم-وثائقي بجرد فعلي (Configuration Files & Secrets Management Setup & Environment Changes NOT AUTHORIZED)")  # عنوان
    settings_files = sorted(p.name for p in (ROOT / "apps/backend/config/settings").iterdir() if p.is_file())  # البنية الفعلية
    check("settings كما هي (الخمسة — بلا staging.py: الفجوة الموثقة)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"], f"الحالة: {settings_files}")  # §24 (تعديل Django Settings محظور)
    base_src = (ROOT / "apps/backend/config/settings/base.py").read_text(encoding="utf-8")  # الأساس
    check("base.py كما هو (DEBUG=False + ALLOWED_HOSTS فارغ بأمان)", "DEBUG = False" in base_src and "ALLOWED_HOSTS: list[str] = []" in base_src, "أساس متغير")  # §24
    dev_src = (ROOT / "apps/backend/config/settings/development.py").read_text(encoding="utf-8")  # التطوير
    check("development.py كما هو (DEBUG=True محلياً حصراً)", "DEBUG = True" in dev_src and "localhost" in dev_src, "تطوير متغير")  # §24
    test_src = (ROOT / "apps/backend/config/settings/testing.py").read_text(encoding="utf-8")  # الاختبار
    check("testing.py كما هو (DEBUG=False + :memory: + EAGER + MD5)", "DEBUG = False" in test_src and '\":memory:\"' in test_src and "CELERY_TASK_ALWAYS_EAGER = True" in test_src and "MD5PasswordHasher" in test_src, "اختبار متغير")  # §24
    prod_src = (ROOT / "apps/backend/config/settings/production.py").read_text(encoding="utf-8")  # الإنتاج
    check("production.py كما هو (DEBUG=False إلزامياً + ALLOWED_HOSTS من env + os.environ إلزامي يوقف التشغيل)", "DEBUG = False" in prod_src and 'os.environ.get("DJANGO_ALLOWED_HOSTS", "")' in prod_src and 'os.environ["POSTGRES_PASSWORD"]' in prod_src and "أي قيمة ناقصة تُوقف التشغيل فوراً" in prod_src, "إنتاج متغير")  # §24
    env_example = (ROOT / ".env.example").read_text(encoding="utf-8")  # القالب
    check(".env.example كما هو (NEXT_PUBLIC + placeholders + [مطلوب]/[اختياري])", "NEXT_PUBLIC_API_BASE_URL=" in env_example and "DJANGO_SECRET_KEY=change-me-in-local-env-only" in env_example and "[مطلوب]" in env_example and "[اختياري]" in env_example and "لا أسرار حقيقية هنا أبداً" in env_example, "قالب متغير")  # §24 (لا Environment Variables جديدة)
    check(".env.example بلا فئات جديدة (صفر EMAIL_/FEATURE_/ENABLE_)", "EMAIL_" not in env_example and "FEATURE_" not in env_example and "ENABLE_" not in env_example, "متغير جديد")  # §24/§14 (صفر Flags)
    check(".env.example كما هو (STORAGE/AI/EXTERNAL placeholders فارغة)", "STORAGE_BACKEND=local" in env_example and "AI_PROVIDER=none" in env_example and "EXTERNAL_API_TIMEOUT_SECONDS=30" in env_example and "EXTERNAL_EXAMPLE_API_KEY=" in env_example and "AI_API_KEY=" in env_example, "قالب متغير")  # §24 (بلا External API Credentials)
    check("لا .env فعلي بالمستودع (لا أسرار حقيقية)", not (ROOT / ".env").exists(), "ملف .env موجود")  # §24
    api_client_src = (ROOT / "apps/web/src/shared/api/api-client.ts").read_text(encoding="utf-8")  # الحد العام
    check("api-client.ts كما هو (NEXT_PUBLIC_API_BASE_URL بأقواس + افتراضي آمن)", 'process.env["NEXT_PUBLIC_API_BASE_URL"]' in api_client_src and "/api/v1" in api_client_src, "عميل متغير")  # §24 (تعديل Next.js Configuration محظور)
    check("دليل docs/configuration/ غير منشأ (الهيكل المقترح §19)", not (ROOT / "docs/configuration").exists(), "دليل منشأ")  # §24 (لا تعديل Repository)
    flags_hits = [str(p) for p in list((ROOT / "apps/backend/modules").rglob("*.py")) + list((ROOT / "apps/web/src").rglob("*.ts")) for m in [0] if "FEATURE_" in p.read_text(encoding="utf-8")]  # الأعلام
    check("صفر Feature Flags Service بالكود (§14 — تصميم مستقل)", not flags_hits, f"الحالة: {flags_hits[:3]}")  # §24
    compose_src = (ROOT / "infrastructure/docker/docker-compose.yml").read_text(encoding="utf-8")  # القائم
    frozen_compose = ["postgres:16-alpine", "redis:7-alpine", "nexus-postgres", "nexus-redis", "nexus-backend", "nexus-celery", "nexus-web", "nexus_pgdata", "nexus_redisdata", "pg_isready", "service_healthy", "5432:5432", "8000:8000", "3000:3000", "POSTGRES_HOST: postgres"]  # المجمدة
    check("docker-compose.yml كما هو (تعديل Docker Compose محظور)", all(k in compose_src for k in frozen_compose), f"نواقص: {[k for k in frozen_compose if k not in compose_src]}")  # §24
    dockerignore = (ROOT / ".dockerignore").read_text(encoding="utf-8")  # الجسد
    check(".dockerignore كما هو (الأسرار لا تدخل سياق البناء)", "**/.env" in dockerignore and "**/node_modules" in dockerignore, "تجاهل متغير")  # §24
    dockerfiles = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and p.name.lower().endswith("dockerfile") and "node_modules" not in p.parts)  # الصور
    check("Dockerfiles كما هي (المعلنان فقط)", dockerfiles == ["infrastructure/docker/backend.Dockerfile", "infrastructure/docker/web.Dockerfile"], f"الحالة: {dockerfiles}")  # §24
    workflows = sorted(p.name for p in (ROOT / ".github/workflows").iterdir() if p.is_file())  # الخطوط
    check("workflows كما هي (ci.yml وحيداً)", workflows == ["ci.yml"], f"الحالة: {workflows}")  # §24 (لا نشر Staging/Production)
    ci_src = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")  # القائم
    check("ci.yml كما هو (بلا أسرار ولا docker)", 'python-version: "3.12"' in ci_src and "pytest tests/unit -q" in ci_src and "docker" not in ci_src.lower(), "خط متغير")  # §24
    makefile_src = (ROOT / "Makefile").read_text(encoding="utf-8")  # الجسد
    check("Makefile كما هو (بلا أوامر نشر تكوين)", "docker compose -f infrastructure/docker/docker-compose.yml up -d" in makefile_src and "لا يمس الملفات المصدرية أبداً" in makefile_src and "deploy" not in makefile_src.lower(), "Makefile متغير")  # §24 (بلا Configuration Deployment)
    ps1_files = sorted(p.name for p in (ROOT / "scripts/development").glob("*.ps1"))  # السكربتات
    check("سكربتات التطوير الثلاث كما هي", ps1_files == ["dev-commands.ps1", "dev-up.ps1", "setup-dev.ps1"], f"الحالة: {ps1_files}")  # §24 (تعديل Environment Variables بالنظام محظور)
    gitignore_src = (ROOT / ".gitignore").read_text(encoding="utf-8")  # التجاهل
    check(".gitignore كما هو (.env — يمنع الأسرار)", ".venv/" in gitignore_src and "*.sqlite3" in gitignore_src and ".env" in gitignore_src, "تجاهل متغير")  # §24
    pyproject = read("apps/backend/pyproject.toml") or ""  # الاعتماديات
    frozen_deps = ['"Django>=5.1,<5.3"', '"djangorestframework>=3.15,<3.17"', '"celery[redis]>=5.4,<6"', '"redis>=5.0,<7"', '"python-dotenv>=1.0,<2"', '"psycopg[binary]>=3.2,<4"']  # الست
    check("اعتماديات التشغيل الست كما هي", all(d in pyproject for d in frozen_deps), "اعتمادية متغيرة")  # §24
    dev_block = pyproject.split("dev = [", 1)[1].split("]", 1)[0] if "dev = [" in pyproject else ""  # كتلة dev
    dev_packages = [l for l in dev_block.splitlines() if l.strip().startswith('\"')]  # البنود
    check("أدوات التطوير الثلاث كما هي (dev trio)", all(t in dev_block for t in ["pytest>=8.3,<9", "pytest-django>=4.9,<5", "ruff>=0.8,<1"]) and len(dev_packages) == 3, "اعتمادية جديدة")  # §24
    backend_py_count = len([p for p in (ROOT / "apps/backend").rglob("*.py") if "__pycache__" not in p.parts])  # الباك إند
    check("جرد الباك إند كما هو (84 ملفاً)", backend_py_count == 84, f"الحالة: {backend_py_count}")  # §24
    modules_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # الوحدات
    check("صفر Models جديدة (45 ملفاً كما هي)", modules_py_count == 45, f"الحالة: {modules_py_count}")  # §24
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # الوحدات
    check("صفر استيراد redis/celery داخل modules", not any(m in modules_src_all for m in ["import redis", "from redis", "import celery", "from celery"]), "استيراد وسيط")  # §24
    check("صفر أسرار حقيقية بالوحدات (لا مفاتيح فعالة)", not any(m in modules_src_all for m in ["AKIA", "sk-", "PRIVATE KEY", "BEGIN RSA"]), "نمط سر")  # §24 (إدخال أسرار حقيقية محظور)
    mig_files = [p.name for p in (ROOT / "apps/backend/modules/identity_access/infrastructure/persistence/migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §24
    integrations_count = len([p for p in (ROOT / "integrations").rglob("*") if p.is_file()])  # التكاملات
    check("integrations كما هي (27 ملفاً — بلا Credentials فعلية)", integrations_count == 27, f"الحالة: {integrations_count}")  # §24
    package_dirs = sorted(p.name for p in (ROOT / "packages").iterdir() if not p.name.startswith("."))  # الحزم
    check("packages كما هي (تسع حزم)", package_dirs == ["api-client", "api-contracts", "design-system", "eslint-config", "i18n", "shared-types", "typescript-config", "ui", "utilities"], f"الحالة: {package_dirs}")  # §24
    lock = (ROOT / "pnpm-lock.yaml").read_text(encoding="utf-8", errors="ignore")  # القفل
    check("pnpm-lock.yaml كما هو (2946 سطراً)", lock.count("\n") == 2946, f"الحالة: {lock.count(chr(10))} سطر")  # §24
    web_src_files = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/web/src").rglob("*") if p.is_file())  # الواجهة
    check("apps/web/src كما هي (26 ملفاً)", len(web_src_files) == 26, f"الحالة: {len(web_src_files)}")  # §24
    precommit_src = (ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8")  # الخطافات
    check("pre-commit كما هو (v5.0.0/v0.8.4/v3.1.0)", "v5.0.0" in precommit_src and "v0.8.4" in precommit_src and "v3.1.0" in precommit_src, "خطافات متغيرة")  # §24
    sql_files = [p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*.sql") if "node_modules" not in p.parts and "__pycache__" not in p.parts]  # SQL
    check("ملف SQL واحد كما هو", sql_files == ["infrastructure/database/init/01-init.sql"], f"الحالة: {sql_files}")  # §24
    dump_files = [p.name for p in ROOT.rglob("*") if p.suffix in {".dump", ".backup", ".sql.gz"} and "node_modules" not in p.parts]  # النسخ
    check("صفر ملفات نسخ/أسرار جديدة", not dump_files, f"الحالة: {dump_files}")  # §24
    env_template_count = sum(1 for env in ["development", "staging", "production"] for f in [".env.example", "README.md"] if (ROOT / f"infrastructure/environments/{env}/{f}").exists())  # القوالب
    check("قوالب البيئات الثلاثة كما هي (6 ملفات)", env_template_count == 6, f"الحالة: {env_template_count}")  # §24
    workers_root = next((ROOT / "apps/backend").rglob("workers"), None)  # workers الفعلي
    check("READMEs المعلنة كما هي (schedules + monitoring)", workers_root and "سيتم تفعيل الجدولة الفعلية عند إدخال أول مهمة دورية" in (workers_root / "schedules/README.md").read_text(encoding="utf-8") and "الخطة: دمج Flower أو مقاييس Prometheus في مرحلة البنية التحتية المتقدمة" in (workers_root / "monitoring/README.md").read_text(encoding="utf-8"), "README متغير")  # السلسلة
    check("وثائق السلاسل السابقة كما هي (containers 16 + local-services 20 + workflow 15)", len(list((ROOT / "docs/engineering/development-environment/containers").glob("*.md"))) == 16 and len(list((ROOT / "docs/engineering/development-environment/local-services").glob("*.md"))) == 20 and len(list((ROOT / "docs/engineering/development-environment/workflow").glob("*.md"))) == 15, "سلاسل متغيرة")  # السلسلة
    prev = subprocess.run([sys.executable, str(ROOT / "scripts/validation/validate-phase-11.1.8.py")], capture_output=True, text=True, cwd=ROOT)  # سلف المرحلة (يسلسل 11.1.7→11.1.6→11.1.5 والطبقات وpytest)
    check("فاحص المرحلة السابقة 11.1.8 يمر (سلسلة الاعتماديات)", prev.returncode == 0, prev.stdout[-160:] or prev.stderr[-160:])  # السلسلة
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # الحدود
    pytest_run = subprocess.run([sys.executable, "-m", "pytest", "--tb=short", "-q"], capture_output=True, text=True, cwd=ROOT / "apps/backend")  # الحي
    check("حزمة الاختبار المجمدة تمر حياً (22 passed على :memory: + EAGER)", pytest_run.returncode == 0 and "22 passed" in pytest_run.stdout, pytest_run.stdout[-160:] or pytest_run.stderr[-160:])  # §24

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    vreport = read("docs/validation/phase-11.1.9-validation-report.md")  # التحقق
    creport = read("docs/reports/phase-11.1.9-completion-report.md")  # الإكمال
    check("تقرير التحقق صادر (MVB-PH11.1.9-VR)", vreport is not None, "غائب")  # التحقق
    check("تقرير الإكمال صادر (MVB-PH11.1.9-CR)", creport is not None, "غائب")  # الإكمال
    check("التقارير تحمل حالة البوابة (PENDING APPROVAL + NOT AUTHORIZED الثلاثي)", vreport is not None and creport is not None and all(s in vreport for s in ["PENDING APPROVAL", "Configuration Files: NOT AUTHORIZED", "Secrets Management Setup: NOT AUTHORIZED", "Environment Changes: NOT AUTHORIZED"]) and all(s in creport for s in ["PENDING APPROVAL", "Configuration Files: NOT AUTHORIZED", "Secrets Management Setup: NOT AUTHORIZED", "Environment Changes: NOT AUTHORIZED"]), "حالة ناقصة")  # §25

    # ---------- خلاصة معايير القبول (§22 — 18 بنداً) ----------
    section("خلاصة معايير القبول (§22)")  # عنوان
    def doc(rel: str) -> str:  # مساعد
        return read(rel) or ""  # المحتوى
    cfg = "docs/engineering/development-environment/configuration/"  # الدليل
    ac = {  # خريطة البنود الثمانية عشر (§22)
        "AC-01 توثيق Configuration Architecture": "Configuration is externalized, validated, environment-specific, and securely managed" in doc(cfg + "configuration-architecture.md") and "يجب عدم وضع الأسرار ضمن Default Configuration" in doc(cfg + "configuration-architecture.md"),  # CFG-001
        "AC-02 تحديد البيئات التشغيلية": "يمنع استخدام Production Secrets أو Production Database داخل بيئة التطوير أو الاختبار" in doc(cfg + "environment-separation-specification.md") and "Staging" in doc(cfg + "environment-separation-specification.md"),  # CFG-002
        "AC-03 توثيق Frontend Configuration": "Server-Only" in doc(cfg + "frontend-configuration-specification.md") and "NEXT_PUBLIC_API_BASE_URL" in doc(cfg + "frontend-configuration-specification.md"),  # CFG-003
        "AC-04 توثيق Backend Configuration": "هذه بنية مقترحة، ويجب مراجعتها مع بنية Django الفعلية قبل إنشائها" in doc(cfg + "backend-configuration-specification.md") and "CORS Configuration" in doc(cfg + "backend-configuration-specification.md"),  # CFG-004
        "AC-05 اعتماد Naming Convention مقترح": "UPPER_SNAKE_CASE" in doc(cfg + "environment-variables-registry.md") and "هذه أسماء توضيحية وليست قائمة نهائية معتمدة" in doc(cfg + "environment-variables-registry.md"),  # CFG-005
        "AC-06 إعداد Environment Variables Registry": "القائمة النهائية يجب أن تُشتق من متطلبات التطبيقات والتكاملات المعتمدة" in doc(cfg + "environment-variables-registry.md") and "EXTERNAL_API_KEY" in doc(cfg + "environment-variables-registry.md"),  # CFG-005
        "AC-07 تحديد Secret Management Strategy": "لا يعني ذكر هذه الخيارات اعتماد مزود معين" in doc(cfg + "secrets-management-architecture.md") and "Revocation" in doc(cfg + "secrets-management-architecture.md"),  # CFG-006
        "AC-08 تحديد Configuration Loading": "Application Startup" in doc(cfg + "configuration-loading-specification.md") and "Application Ready" in doc(cfg + "configuration-loading-specification.md"),  # CFG-007
        "AC-09 توثيق Validation Rules": "منع Debug في Production" in doc(cfg + "configuration-validation-rules.md") and "عدم عرض قيمته السرية" in doc(cfg + "configuration-validation-rules.md"),  # CFG-008
        "AC-10 تحديد Configuration Precedence": "ألا تُفترض قاعدة عامة تتعارض مع سلوك Next.js أو Django أو Docker" in doc(cfg + "configuration-precedence-policy.md") and "Application Defaults" in doc(cfg + "configuration-precedence-policy.md"),  # CFG-009
        "AC-11 الفصل بين Public وPrivate Variables": "Server-Only" in doc(cfg + "frontend-configuration-specification.md") and "عدم اعتبار المتغير العام وسيلة لحماية البيانات" in doc(cfg + "frontend-configuration-specification.md"),  # CFG-003
        "AC-12 توثيق Environment Security": "Real User Data" in doc(cfg + "configuration-security-checklist.md") and "Least Privilege" in doc(cfg + "configuration-security-checklist.md"),  # CFG-015
        "AC-13 تحديد External Integration Configuration": "Provider ID" in doc(cfg + "external-integration-configuration.md") and "يجب عدم وضع جميع التكاملات في إعدادات عامة واحدة دون فصل واضح" in doc(cfg + "external-integration-configuration.md"),  # CFG-011
        "AC-14 توثيق Configuration Change Management": "Audit Record" in doc(cfg + "configuration-change-management.md") and "لا يجب أن يؤدي تغيير Configuration إلى تعديل غير مقصود في بيئات أخرى" in doc(cfg + "configuration-change-management.md"),  # CFG-012
        "AC-15 تحديد Drift Detection Strategy": "وجود متغير غير موثق" in doc(cfg + "configuration-drift-detection.md") and "Infrastructure as Code" in doc(cfg + "configuration-drift-detection.md"),  # CFG-013
        "AC-16 توثيق Feature Flags Assessment": "Feature Flags ليست بديلاً عن Authentication أو Authorization" in doc(cfg + "feature-flags-assessment.md") and "Government Sandbox" in doc(cfg + "feature-flags-assessment.md"),  # CFG-010
        "AC-17 مراجعة جميع ADRs": all(list((ROOT / "docs/decisions").glob(f"ADR-{n}-*.md")) for n in range(11198, 11211)) and "PROPOSED ×13" in register,  # CFG-014/السجل
        "AC-18 إصدار Readiness Report": creport is not None and "PENDING APPROVAL" in creport and "Configuration Files: NOT AUTHORIZED" in creport,  # CFG-016+CR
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
    print("✅ خرجات المرحلة الفرعية 11.1.9 مكتملة ومتسقة — الحالة: PROPOSED — PENDING APPROVAL (بوابة §25)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
