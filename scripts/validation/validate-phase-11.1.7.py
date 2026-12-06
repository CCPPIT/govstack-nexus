#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة الفرعية 11.1.7 — Containerization Architecture
GOVSTACK NEXUS — MVB-PH11.1.7 (CON-001..016 + ADR-11171..11185)
الاستخدام: python scripts/validation/validate-phase-11.1.7.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §23 + معايير القبول 20
============================================================================
"""
import subprocess  # تشغيل فاحص 11.1.6 والطبقات وpytest فعلياً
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

CON_DOCS = [  # وثائق 11.1.7 الست عشرة: (المسار، المعرف، كلمات اتساق)
    ("docs/engineering/development-environment/containers/containerization-architecture.md", "MVB-PH11.1.7-CON-001", ["CON-001", "CON-010", "هذه الوثيقة تحدد التصميم المستهدف فقط. لا تعني الموافقة على تثبيت Docker", "هذه بنية مرجعية مقترحة، وليست قراراً بأن جميع الخدمات ستعمل داخل Containers", "Docker Installation: NOT AUTHORIZED", "Container Configuration: NOT AUTHORIZED", "يجب ألا توضع حدود عشوائية قبل قياس احتياجات التطبيقات", "Standard Output / Error"]),
    ("docs/engineering/development-environment/containers/docker-runtime-evaluation.md", "MVB-PH11.1.7-CON-002", ["Docker Engine", "Under Evaluation", "Future Assessment", "BuildKit", "Installation and Licensing Conditions", "Podman Desktop"]),
    ("docs/engineering/development-environment/containers/compose-design.md", "MVB-PH11.1.7-CON-003", ["compose.dev.yaml", "compose.test.yaml", "compose.prod.yaml", "يجب ألا تُنشأ هذه الملفات قبل اعتماد التصميم ومراجعة Repository Architecture", "core أو external-db", "Minimal Profile", "لا يعني وجود Profile أن الخدمات المرتبطة به أصبحت متطلبات أساسية", "لا يتم اعتماد Docker Compose كخيار نهائي قبل مراجعة Phase 11.1.7"]),
    ("docs/engineering/development-environment/containers/frontend-dockerfile-specification.md", "MVB-PH11.1.7-CON-004", ["Multi-Stage Build", "Stage 1: Dependencies", "Stage 3: Runner", "Non-Root", "يجب تقييم Next.js standalone output ومدى ملاءمته للمشروع قبل اعتماده", "--no-frozen-lockfile"]),
    ("docs/engineering/development-environment/containers/backend-dockerfile-specification.md", "MVB-PH11.1.7-CON-005", ["Stage 1: Builder", "Stage 2: Runtime", "Non-Root", "runserver", "gunicorn", "migrate --noinput", "Compatibility Audit"]),
    ("docs/engineering/development-environment/containers/network-design.md", "MVB-PH11.1.7-CON-006", ["Developer Browser", "أسماء الخدمات في الاتصال الداخلي", "يجب عدم ربط الاتصال الداخلي بعنوان IP ثابت", "عدم نشر PostgreSQL أو Redis للعامة", "5432", "SEC-CON-008"]),
    ("docs/engineering/development-environment/containers/volume-persistence-design.md", "MVB-PH11.1.7-CON-007", ["Bind Mount", "Named Volume", "Anonymous Volume", "Temporary Filesystem", "حذف Container لا ينبغي أن يؤدي تلقائياً إلى حذف بيانات PostgreSQL", "nexus_pgdata", "docker compose down -v"]),
    ("docs/engineering/development-environment/containers/environment-configuration-strategy.md", "MVB-PH11.1.7-CON-008", ["Application Configuration", "Runtime Secrets", "هذه أسماء توضيحية فقط، ولا تمثل ملف إعدادات معتمداً", "DJANGO_SECRET_KEY", ".env.example", "Secret Manager"]),
    ("docs/engineering/development-environment/containers/security-checklist.md", "MVB-PH11.1.7-CON-009", ["SEC-CON-001", "SEC-CON-012", "privileged", "Docker Socket", "عدم اعتبار Container Isolation بديلاً عن Security Architecture", "latest"]),
    ("docs/engineering/development-environment/containers/health-check-specification.md", "MVB-PH11.1.7-CON-010", ["Container Started", "Process Running", "Service Ready", "Application Healthy", "وجود depends_on وحده لا يضمن أن الخدمة أصبحت جاهزة لاستقبال الطلبات", "pg_isready", "Backoff"]),
    ("docs/engineering/development-environment/containers/environment-separation.md", "MVB-PH11.1.7-CON-011", ["Hot Reload", "Production Containerization ليست ضمن تنفيذ هذه المرحلة", "Staging", "قواعد بيانات مستقلة", ":memory:"]),
    ("docs/engineering/development-environment/containers/windows-wsl2-compatibility.md", "MVB-PH11.1.7-CON-012", ["Installation and Licensing Conditions", "File Watching", "لا يُفترض أن WSL2 مفعّل أو أن Docker Desktop مثبت", "ولا يجوز تفعيل WSL2 أو تغيير إعدادات النظام دون موافقة صريحة", "PENDING DECISION"]),
    ("docs/engineering/development-environment/containers/image-build-strategy.md", "MVB-PH11.1.7-CON-013", [".dockerignore", "govstack-nexus-web", "govstack-nexus-api", "govstack-nexus-worker", "هذه أسماء مقترحة وليست أسماء Images تم إنشاؤها", "Build Context"]),
    ("docs/engineering/development-environment/containers/ci-integration-proposal.md", "MVB-PH11.1.7-CON-014", ["Docker Build", "Image Scan", "لا يجب نشر Image إلى Registry أو بيئة إنتاج دون موافقة وسياسة Release واضحة", "ci.yml", "Git Push"]),
    ("docs/engineering/development-environment/containers/adr-register.md", "MVB-PH11.1.7-CON-015", ["ADR-11171", "ADR-11185", "C-38", "D-51", "PROPOSED ×15", "الحالة الأولية لجميع القرارات: PROPOSED"]),
    ("docs/engineering/development-environment/containers/containerization-readiness-report.md", "MVB-PH11.1.7-CON-016", ["Docker Installation: NOT AUTHORIZED", "Container Configuration: NOT AUTHORIZED", "بوابة §24", "11.1.8 — Local Development Workflow & Container Orchestration Engineering", "Data Loss", "لا تعتبر المعايير الخاصة بالتشغيل والاختبار محققة بمجرد كتابة هذه الوثيقة"]),
]

ADR_STATUS = {n: "PROPOSED" for n in range(11171, 11186)}  # حالة §19 الحرفية (PROPOSED ×15)

ADR_MAPPING = {  # خريطة القرار → الوثيقة التفصيلية (بالأسماء الفعلية — معرف كامل)
    11171: "docker-runtime-evaluation.md", 11172: "docker-runtime-evaluation.md", 11173: "windows-wsl2-compatibility.md", 11174: "compose-design.md", 11175: "frontend-dockerfile-specification.md",
    11176: "backend-dockerfile-specification.md", 11177: "containerization-architecture.md", 11178: "compose-design.md", 11179: "volume-persistence-design.md", 11180: "network-design.md",
    11181: "environment-configuration-strategy.md", 11182: "security-checklist.md", 11183: "security-checklist.md", 11184: "containerization-architecture.md", 11185: "ci-integration-proposal.md",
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
    print("تدقيق المرحلة الفرعية 11.1.7 — Containerization Architecture")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق CON الست عشرة ----------
    section("1) وثائق المواصفة الست عشرة (CON-001..016)")  # عنوان
    for rel, doc_id, keywords in CON_DOCS:  # المرور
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

    # ---------- [2] سلسلة قرارات ADR-11171..11185 ----------
    section("2) سلسلة قرارات ADR-11171..11185 (الأقسام الأحد عشر + حالة §19)")  # عنوان
    for num in range(11171, 11186):  # القرارات الخمسة عشر
        matches = list((ROOT / "docs/decisions").glob(f"ADR-{num}-*.md"))  # الملف بالرقم
        check(f"موجد: ADR-{num}", len(matches) == 1, f"الحالة: {len(matches)} ملف")  # الوجود الفريد
        if not matches:  # بلا ملف
            continue  # التالي
        content = matches[0].read_text(encoding="utf-8")  # المحتوى
        name = matches[0].stem  # الاسم
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام أحد عشر: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", PENDING in content, "حالة خاطئة")  # البوابة §24
        check(f"حالة §19 الحرفية (PROPOSED): {name}", "حالة §19 الحرفية: PROPOSED" in content, "حالة غائبة")  # حالة §19
        check(f"الوثيقة التفصيلية: {name}", f"engineering/development-environment/containers/{ADR_MAPPING[num]}" in content, "رابط ناقص")  # الربط بCON
        check(f"الآثار الثلاثة: {name}", "Security Impact" in content and "Operational Impact" in content and "Testing Impact" in content, "أقسام غائبة")  # امتداد السلسلة
    referenced_ids = set(re.findall(r"ADR-(1117[1-9]|1118[0-5])(?!\d)", "".join(read(rel) or "" for rel, _, _ in CON_DOCS)))  # معرفات داخل وثائق CON
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"ADR-{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-11171..11185 في وثائق CON يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    register = read("docs/engineering/development-environment/containers/adr-register.md") or ""  # سجل القرارات
    check("سجل CON-015 يغطي القرارات الخمسة عشر", all(f"ADR-{n}" in register for n in range(11171, 11186)), "سجل ناقص")  # الاكتمال
    check("توزيع حالة §19 (PROPOSED ×15)", all(ADR_STATUS[n] == "PROPOSED" for n in ADR_STATUS) and "PROPOSED ×15" in register, "توزيع خاطئ")  # §19
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # السجل المركزي
    check("التسوية C-38 موثقة (معمارية التحويل بجرد فعلي)", "C-38" in dec, "ناقصة")  # C-38
    check("المؤجل D-51 موثق (حدود §23 السبعة عشر وNOT AUTHORIZED الثنائي)", "D-51" in dec, "ناقص")  # D-51

    # ---------- [3] قيود §23 — لا تثبيت ولا إنشاء ولا تعديل ----------
    section("3) قيود §23 — تصميم-وثائقي بجرد فعلي (Docker Installation & Container Configuration NOT AUTHORIZED)")  # عنوان
    dockerfiles = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and p.name.lower().endswith("dockerfile") and "node_modules" not in p.parts)  # القائم بأي صيغة (لاحقة حصراً)
    check("Dockerfiles كما هي (المعلنان فقط — لا Dockerfiles جديدة بأي صيغة)", dockerfiles == ["infrastructure/docker/backend.Dockerfile", "infrastructure/docker/web.Dockerfile"], f"الحالة: {dockerfiles}")  # §23
    compose_extra = sorted(p.relative_to(ROOT).as_posix() for p in list(ROOT.rglob("*.yml")) + list(ROOT.rglob("*.yaml")) if p.name.lower().startswith("compose") and "node_modules" not in p.parts)  # الزائد
    check("صفر compose.yaml أو compose.dev/test/prod (بلا إنشاء)", not compose_extra, f"الحالة: {compose_extra}")  # §23 (الهيكل المقترح غير منشأ)
    check("دليل infrastructure/containers/ غير منشأ (الهيكل المقترح)", not (ROOT / "infrastructure/containers").exists(), "دليل منشأ")  # §23
    dockerignore = (ROOT / ".dockerignore").read_text(encoding="utf-8")  # القائم
    check(".dockerignore كما هو (ROOT-006 — الأسرار والتجاوزات)", "**/.env" in dockerignore and "docker-compose.override.yml" in dockerignore and "**/node_modules" in dockerignore, "تجاهل متغير")  # §23
    k8s_dirs = [p.name for p in ROOT.rglob("*") if p.is_dir() and p.name in {"k8s", "kubernetes", "helm", "charts"} and "node_modules" not in p.parts]  # الكلاستر
    check("صفر أدلة Kubernetes/Helm (لا Cluster)", not k8s_dirs, f"الحالة: {k8s_dirs}")  # §23
    compose_src = (ROOT / "infrastructure/docker/docker-compose.yml").read_text(encoding="utf-8")  # القائم
    frozen_compose = ["postgres:16-alpine", "redis:7-alpine", "nexus-postgres", "nexus-redis", "nexus-backend", "nexus-celery", "nexus-web", "nexus_pgdata", "nexus_redisdata", "pg_isready", "redis-cli\", \"ping", "5432:5432", "6379:6379", "8000:8000", "3000:3000", "service_healthy", "govstack-nexus-dev", "celery -A config worker -l info", "migrate --noinput"]  # العناصر المجمدة
    check("docker-compose.yml كما هو (الخمس الحاويات والأحجام والفحوص)", all(k in compose_src for k in frozen_compose), f"نواقص: {[k for k in frozen_compose if k not in compose_src]}")  # §23 (تعديل ملفات المشروع محظور)
    check("compose بلا healthchecks جديدة (فحصان فقط)", compose_src.count("healthcheck:") == 2, f"الحالة: {compose_src.count('healthcheck:')}")  # §23
    backend_df = (ROOT / "infrastructure/docker/backend.Dockerfile").read_text(encoding="utf-8")  # المعلن
    check("backend.Dockerfile كما هو (python:3.12-slim · runserver · بلا تعديل)", "python:3.12-slim" in backend_df and "runserver" in backend_df and "PYTHONDONTWRITEBYTECODE" in backend_df and "البناء من جذر المستودع" in backend_df, "Dockerfile متغير")  # §23
    web_df = (ROOT / "infrastructure/docker/web.Dockerfile").read_text(encoding="utf-8")  # المعلن
    check("web.Dockerfile كما هو (node:20-alpine · corepack · بلا تعديل)", "node:20-alpine" in web_df and "corepack" in web_df and "--no-frozen-lockfile" in web_df and "البناء من جذر المستودع" in web_df, "Dockerfile متغير")  # §23
    settings_all = "".join((ROOT / "apps/backend/config/settings" / f).read_text(encoding="utf-8") for f in ["base.py", "development.py", "testing.py", "production.py"] if (ROOT / "apps/backend/config/settings" / f).exists())  # الإعدادات الأربع
    check("صفر EMAIL_ بالإعدادات (بلا خدمات جديدة)", "EMAIL_" not in settings_all, "متغير بريد موجود")  # §23
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    check("صفر استيراد redis/celery داخل modules (العزل البنيوي المستمر)", not any(m in modules_src_all for m in ["import redis", "from redis", "import celery", "from celery"]), "استيراد وسيط")  # §23
    workers_root = next((ROOT / "apps/backend").rglob("workers"), None)  # دليل workers الفعلي
    schedules_readme = (workers_root / "schedules/README.md") if workers_root else None  # README الجدولة
    check("schedules/README.md كما هو (التفعيل عند أول مهمة دورية)", schedules_readme and schedules_readme.exists() and "سيتم تفعيل الجدولة الفعلية عند إدخال أول مهمة دورية" in schedules_readme.read_text(encoding="utf-8"), "README متغير")  # §23 (تشغيل Celery محظور)
    env_example = (ROOT / ".env.example").read_text(encoding="utf-8")  # القالب
    check(".env.example كما هو (STORAGE/AI — بلا متغيرات حاويات جديدة)", "STORAGE_BACKEND=local" in env_example and "AI_PROVIDER=none" in env_example and "EMAIL_" not in env_example and "SMTP" not in env_example and "MOCK" not in env_example, "قالب متغير")  # §23
    test_src = (ROOT / "apps/backend/config/settings/testing.py").read_text(encoding="utf-8")  # الاختبار
    check("testing.py كما هو (:memory: + MD5 + EAGER — الفصل الحاسم)", '\":memory:\"' in test_src and "MD5PasswordHasher" in test_src and "CELERY_TASK_ALWAYS_EAGER = True" in test_src, "إعدادات متغيرة")  # §23
    pyproject = read("apps/backend/pyproject.toml") or ""  # الاعتماديات
    frozen_deps = ['"Django>=5.1,<5.3"', '"djangorestframework>=3.15,<3.17"', '"celery[redis]>=5.4,<6"', '"redis>=5.0,<7"', '"python-dotenv>=1.0,<2"', '"psycopg[binary]>=3.2,<4"']  # الست
    check("اعتماديات التشغيل الست كما هي", all(d in pyproject for d in frozen_deps), "اعتمادية متغيرة")  # §23
    check("لا اعتماديات حاويات جديدة بpyproject (لا docker/compose/testcontainers)", not any(t in pyproject.lower() for t in ["docker", "compose", "testcontainers"]), "اعتمادية مثبتة")  # §23
    dev_block = pyproject.split("dev = [", 1)[1].split("]", 1)[0] if "dev = [" in pyproject else ""  # كتلة dev
    dev_packages = [l for l in dev_block.splitlines() if l.strip().startswith('\"')]  # البنود
    check("أدوات التطوير الثلاث كما هي (dev trio)", all(t in dev_block for t in ["pytest>=8.3,<9", "pytest-django>=4.9,<5", "ruff>=0.8,<1"]) and len(dev_packages) == 3, "اعتمادية جديدة")  # §23
    makefile_src = (ROOT / "Makefile").read_text(encoding="utf-8")  # الملف
    check("Makefile كما هو (docker-up/down — بلا أوامر بناء)", "docker compose -f infrastructure/docker/docker-compose.yml up -d" in makefile_src and "docker compose -f infrastructure/docker/docker-compose.yml down" in makefile_src and "docker build" not in makefile_src and "compose build" not in makefile_src, "Makefile متغير")  # §23 (أوامر §18 توثيقية حصراً)
    ps1_files = sorted(p.name for p in (ROOT / "scripts/development").glob("*.ps1"))  # السكربتات
    check("سكربتات PowerShell الثلاث كما هي", ps1_files == ["dev-commands.ps1", "dev-up.ps1", "setup-dev.ps1"], f"الحالة: {ps1_files}")  # §23 (تعديل Windows محظور)
    gitignore_src = (ROOT / ".gitignore").read_text(encoding="utf-8")  # التجاهل
    check(".gitignore كما هو (.venv/ و*.sqlite3 و.env)", ".venv/" in gitignore_src and "*.sqlite3" in gitignore_src and ".env" in gitignore_src, "تجاهل متغير")  # §23
    check("لا .env فعلي بالمستودع", not (ROOT / ".env").exists(), "ملف .env موجود")  # §23 (لا أسرار)
    check("لا .vscode/ منشأة", not (ROOT / ".vscode").exists(), "دليل منشأ")  # §23
    ci_src = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")  # الخط القائم
    check("ci.yml كما هو (بلا مرحلة Docker — المقترح توثيقي)", 'python-version: "3.12"' in ci_src and "pytest tests/unit -q" in ci_src and "validate-backend-layers.py" in ci_src and "docker" not in ci_src.lower(), "خط متغير")  # §23/§16
    env_template_count = sum(1 for env in ["development", "staging", "production"] for f in [".env.example", "README.md"] if (ROOT / f"infrastructure/environments/{env}/{f}").exists())  # القوالب
    check("قوالب البيئات الثلاثة كما هي (6 ملفات)", env_template_count == 6, f"الحالة: {env_template_count}")  # §23
    backend_py_count = len([p for p in (ROOT / "apps/backend").rglob("*.py") if "__pycache__" not in p.parts])  # الباك إند
    check("جرد الباك إند كما هو (84 ملفاً)", backend_py_count == 84, f"الحالة: {backend_py_count}")  # §23
    modules_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # الوحدات
    check("صفر Models جديدة (45 ملفاً كما هي)", modules_py_count == 45, f"الحالة: {modules_py_count}")  # §23
    mig_files = [p.name for p in (ROOT / "apps/backend/modules/identity_access/infrastructure/persistence/migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §23
    integrations_count = len([p for p in (ROOT / "integrations").rglob("*") if p.is_file()])  # التكاملات
    check("integrations كما هي (27 ملفاً)", integrations_count == 27, f"الحالة: {integrations_count}")  # §23
    package_dirs = sorted(p.name for p in (ROOT / "packages").iterdir() if not p.name.startswith("."))  # الحزم
    check("packages كما هي (تسع حزم)", package_dirs == ["api-client", "api-contracts", "design-system", "eslint-config", "i18n", "shared-types", "typescript-config", "ui", "utilities"], f"الحالة: {package_dirs}")  # §23
    lock = (ROOT / "pnpm-lock.yaml").read_text(encoding="utf-8", errors="ignore")  # القفل
    check("pnpm-lock.yaml كما هو (2946 سطراً)", lock.count("\n") == 2946, f"الحالة: {lock.count(chr(10))} سطر")  # §23
    web_src_files = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/web/src").rglob("*") if p.is_file())  # الواجهة
    check("apps/web/src كما هي (26 ملفاً)", len(web_src_files) == 26, f"الحالة: {len(web_src_files)}")  # §23
    precommit_src = (ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8")  # الخطافات
    check("pre-commit كما هو (v5.0.0/v0.8.4/v3.1.0)", "v5.0.0" in precommit_src and "v0.8.4" in precommit_src and "v3.1.0" in precommit_src, "خطافات متغيرة")  # §23
    sql_files = [p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*.sql") if "node_modules" not in p.parts and "__pycache__" not in p.parts]  # SQL
    check("ملف SQL واحد كما هو", sql_files == ["infrastructure/database/init/01-init.sql"], f"الحالة: {sql_files}")  # §23
    dump_files = [p.name for p in ROOT.rglob("*") if p.suffix in {".dump", ".backup", ".sql.gz"} and "node_modules" not in p.parts]  # النسخ
    check("صفر ملفات نسخ/صور جديدة (لا Registry ولا Volumes منشأة)", not dump_files, f"الحالة: {dump_files}")  # §23
    test_files_present = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/backend/tests").rglob("*.py") if p.name != "__init__.py" and "__pycache__" not in p.parts)  # الاختبارات
    check("ملفات الاختبار الخمسة كما هي", test_files_present == sorted(TEST_FILES), f"الحالة: {len(test_files_present)} ملف")  # §23
    test_count = sum((ROOT / rel).read_text(encoding="utf-8").count("def test_") for rel in TEST_FILES if (ROOT / rel).exists())  # الدوال
    check("22 اختباراً كما هي", test_count == 22, f"الحالة: {test_count}")  # §23
    check("وثيقة الأم docker-architecture.md موجودة (المرحلة 11)", (ROOT / "docs/engineering/development-environment/docker-architecture.md").exists(), "غائبة")  # السلسلة
    prev = subprocess.run([sys.executable, str(ROOT / "scripts/validation/validate-phase-11.1.6.py")], capture_output=True, text=True, cwd=ROOT)  # سلف المرحلة (يسلسل 11.1.5 والطبقات وpytest)
    check("فاحص المرحلة السابقة 11.1.6 يمر (سلسلة الاعتماديات)", prev.returncode == 0, prev.stdout[-160:] or prev.stderr[-160:])  # السلسلة
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # الحدود
    pytest_run = subprocess.run([sys.executable, "-m", "pytest", "--tb=short", "-q"], capture_output=True, text=True, cwd=ROOT / "apps/backend")  # الحي
    check("حزمة الاختبار المجمدة تمر حياً (22 passed على :memory: + EAGER)", pytest_run.returncode == 0 and "22 passed" in pytest_run.stdout, pytest_run.stdout[-160:] or pytest_run.stderr[-160:])  # §23

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    vreport = read("docs/validation/phase-11.1.7-validation-report.md")  # التحقق
    creport = read("docs/reports/phase-11.1.7-completion-report.md")  # الإكمال
    check("تقرير التحقق صادر (MVB-PH11.1.7-VR)", vreport is not None, "غائب")  # التحقق
    check("تقرير الإكمال صادر (MVB-PH11.1.7-CR)", creport is not None, "غائب")  # الإكمال
    check("التقارير تحمل حالة البوابة (PENDING APPROVAL + NOT AUTHORIZED الثنائي)", vreport is not None and creport is not None and all(s in vreport for s in ["PENDING APPROVAL", "Docker Installation: NOT AUTHORIZED", "Container Configuration: NOT AUTHORIZED"]) and all(s in creport for s in ["PENDING APPROVAL", "Docker Installation: NOT AUTHORIZED", "Container Configuration: NOT AUTHORIZED"]), "حالة ناقصة")  # §24

    # ---------- خلاصة معايير القبول (§21 — 20 بنداً) ----------
    section("خلاصة معايير القبول (§21)")  # عنوان
    def doc(rel: str) -> str:  # مساعد
        return read(rel) or ""  # المحتوى
    con = "docs/engineering/development-environment/containers/"  # الدليل
    ac = {  # خريطة البنود العشرين (§21)
        "AC-01 توثيق Container Architecture": "هذه بنية مرجعية مقترحة، وليست قراراً بأن جميع الخدمات ستعمل داخل Containers" in doc(con + "containerization-architecture.md") and "CON-010" in doc(con + "containerization-architecture.md"),  # CON-001
        "AC-02 تحديد مسؤوليات الخدمات": "**Proposed**" in doc(con + "containerization-architecture.md") and "**Optional**" in doc(con + "containerization-architecture.md"),  # CON-001 مصفوفة §4.2
        "AC-03 توثيق Docker Runtime Strategy": "Under Evaluation" in doc(con + "docker-runtime-evaluation.md") and "Future Assessment" in doc(con + "docker-runtime-evaluation.md"),  # CON-002
        "AC-04 استراتيجية Frontend Image": "Multi-Stage Build" in doc(con + "frontend-dockerfile-specification.md") and "يجب تقييم Next.js standalone output ومدى ملاءمته للمشروع قبل اعتماده" in doc(con + "frontend-dockerfile-specification.md"),  # CON-004
        "AC-05 استراتيجية Backend Image": "Stage 2: Runtime" in doc(con + "backend-dockerfile-specification.md") and "Compatibility Audit" in doc(con + "backend-dockerfile-specification.md"),  # CON-005
        "AC-06 توثيق Compose Profiles": "Minimal Profile" in doc(con + "compose-design.md") and "لا يعني وجود Profile أن الخدمات المرتبطة به أصبحت متطلبات أساسية" in doc(con + "compose-design.md"),  # CON-003
        "AC-07 توثيق Network Design": "أسماء الخدمات في الاتصال الداخلي" in doc(con + "network-design.md") and "يجب عدم ربط الاتصال الداخلي بعنوان IP ثابت" in doc(con + "network-design.md"),  # CON-006
        "AC-08 توثيق Persistent Volumes": "حذف Container لا ينبغي أن يؤدي تلقائياً إلى حذف بيانات PostgreSQL" in doc(con + "volume-persistence-design.md") and "nexus_pgdata" in doc(con + "volume-persistence-design.md"),  # CON-007
        "AC-09 تحديد Configuration Strategy": "Application Configuration" in doc(con + "environment-configuration-strategy.md") and "هذه أسماء توضيحية فقط، ولا تمثل ملف إعدادات معتمداً" in doc(con + "environment-configuration-strategy.md"),  # CON-008
        "AC-10 توثيق Secrets Protection": "عدم تضمين API Keys في Images" in doc(con + "environment-configuration-strategy.md") and "SEC-CON-005" in doc(con + "security-checklist.md"),  # CON-008/009
        "AC-11 تحديد Health Checks": "وجود depends_on وحده لا يضمن أن الخدمة أصبحت جاهزة لاستقبال الطلبات" in doc(con + "health-check-specification.md") and "pg_isready" in doc(con + "health-check-specification.md"),  # CON-010
        "AC-12 الفصل بين بيئات التشغيل": "Production Containerization ليست ضمن تنفيذ هذه المرحلة" in doc(con + "environment-separation.md") and ":memory:" in doc(con + "environment-separation.md"),  # CON-011
        "AC-13 توثيق Container Security": "SEC-CON-001" in doc(con + "security-checklist.md") and "عدم اعتبار Container Isolation بديلاً عن Security Architecture" in doc(con + "security-checklist.md"),  # CON-009
        "AC-14 تقييم Windows Compatibility": "Installation and Licensing Conditions" in doc(con + "windows-wsl2-compatibility.md") and "File Watching" in doc(con + "windows-wsl2-compatibility.md"),  # CON-012
        "AC-15 تقييم WSL2": "لا يُفترض أن WSL2 مفعّل أو أن Docker Desktop مثبت" in doc(con + "windows-wsl2-compatibility.md") and "ولا يجوز تفعيل WSL2 أو تغيير إعدادات النظام دون موافقة صريحة" in doc(con + "windows-wsl2-compatibility.md"),  # CON-012
        "AC-16 توثيق Logging": "Standard Output / Error" in doc(con + "containerization-architecture.md") and "Correlation IDs" in doc(con + "containerization-architecture.md"),  # CON-001 §13.1
        "AC-17 توثيق Resource Management": "يجب ألا توضع حدود عشوائية قبل قياس احتياجات التطبيقات" in doc(con + "containerization-architecture.md") and "Container Restart Behavior" in doc(con + "containerization-architecture.md"),  # CON-001 §13.2
        "AC-18 توثيق CI Integration": "Image Scan" in doc(con + "ci-integration-proposal.md") and "لا يجب نشر Image إلى Registry أو بيئة إنتاج دون موافقة وسياسة Release واضحة" in doc(con + "ci-integration-proposal.md"),  # CON-014
        "AC-19 مراجعة ADRs": "PROPOSED ×15" in doc(con + "adr-register.md") and "ADR-11185" in doc(con + "adr-register.md"),  # CON-015
        "AC-20 إصدار Readiness Report": creport is not None and "PENDING APPROVAL" in creport and "Docker Installation: NOT AUTHORIZED" in creport,  # CON-016+CR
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
    print("✅ خرجات المرحلة الفرعية 11.1.7 مكتملة ومتسقة — الحالة: PROPOSED — PENDING APPROVAL (بوابة §24)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
