#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة الفرعية 11.1.5 — Database Environment Architecture
GOVSTACK NEXUS — MVB-PH11.1.5 (DBE-001..020 + ADR-1380..1399)
الاستخدام: python scripts/validation/validate-phase-11.1.5.py   (من جذر المستودع)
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

DBE_DOCS = [  # وثائق 11.1.5 العشرون: (المسار، المعرف، كلمات اتساق)
    ("docs/engineering/development-environment/database/database-environment-architecture.md", "MVB-PH11.1.5-DBE-001", ["لا تصمم جميع جداول النظام أو كياناتها", "هذه قائمة أدوات مرشحة وليست اعتماداً نهائياً", "PostgreSQL Installation: NOT AUTHORIZED", "Repository Inspection: **منجز**", "Cost of Ownership", "Ready for future CI/CD integration"]),
    ("docs/engineering/development-environment/database/postgresql-runtime-specification.md", "MVB-PH11.1.5-DBE-002", ["هذه أمثلة على نطاقات بيانات محتملة، وليست جداول معتمدة أو نماذج منفذة", "لا يتم اختيار رقم إصدار نهائي دون Compatibility Audit", "postgres:16-alpine", "nexus_pgdata", "Compatibility Audit"]),
    ("docs/engineering/development-environment/database/hosting-strategy.md", "MVB-PH11.1.5-DBE-003", ["Decision: PENDING APPROVAL", "يجب اختيار استراتيجية أساسية واحدة لتجنب تشغيل نسخ متعددة", "Native Windows", "WSL2", "Initial Simplicity", "PENDING DECISION"]),
    ("docs/engineering/development-environment/database/database-tools-specification.md", "MVB-PH11.1.5-DBE-004", ["يفضل اختيار أداة رسومية رئيسية واحدة لتجنب ازدواجية الأدوات دون فائدة", "pgAdmin", "DBeaver", "Recommended", "Windows Support", "PENDING DECISION"]),
    ("docs/engineering/development-environment/database/environment-isolation-specification.md", "MVB-PH11.1.5-DBE-005", ["لا يجوز استخدام Production Database للاختبارات المحلية", "Synthetic Data", "Protected Real Data", ":memory:", "Disposable Test Data"]),
    ("docs/engineering/development-environment/database/naming-convention.md", "MVB-PH11.1.5-DBE-006", ["هذه أسماء مقترحة وليست موارد تم إنشاؤها", "govstack_nexus_dev", "govstack_migrator", "govstack_readonly", "nexus_dev", "snake_case"]),
    ("docs/engineering/development-environment/database/access-control-specification.md", "MVB-PH11.1.5-DBE-007", ["يجب تحديد التصميم النهائي للصلاحيات وفق بيئة التشغيل وسياسة الأمن", "Database Administrator", "Read-Only Role", "nexus_dev", "Superuser"]),
    ("docs/engineering/development-environment/database/django-connectivity-specification.md", "MVB-PH11.1.5-DBE-008", ["يجب ألا تحتوي Source Code على بيانات الاتصال السرية", "Connection Timeout", "SSL Strategy", "Psycopg", "psycopg[binary]", "Windows Installation Requirements"]),
    ("docs/engineering/development-environment/database/connection-management-specification.md", "MVB-PH11.1.5-DBE-009", ["يجب ألا يتم اختيار قيم Connection Limits قبل تحديد موارد قاعدة البيانات والحمل المتوقع", "CONN_MAX_AGE", "Persistent Connections", "Transaction Boundaries", "ATOMIC_REQUESTS"]),
    ("docs/engineering/development-environment/database/configuration-specification.md", "MVB-PH11.1.5-DBE-010", ["هذه أسماء توضيحية فقط", "DB_SSLMODE", "عدم تخزين Password داخل Git", "POSTGRES_HOST", "POSTGRES_PASSWORD", "Secret Manager"]),
    ("docs/engineering/development-environment/database/migration-governance.md", "MVB-PH11.1.5-DBE-011", ["لا ينبغي تعديل Migration سبق تطبيقها على بيئة مشتركة أو إنتاجية دون إجراء مراجعة هندسية مناسبة", "0001_initial.py", "Migration Creation Policy", "Rollback Strategy", "migrate --noinput", "Deployment Migration Strategy"]),
    ("docs/engineering/development-environment/database/backup-policy.md", "MVB-PH11.1.5-DBE-012", ["لا يتم اعتماد أرقام RPO وRTO قبل تحديد المتطلبات التشغيلية", "pg_dump", "pg_restore", "Physical Backup Tools", "Disaster Recovery Planning", "nexus_pgdata"]),
    ("docs/engineering/development-environment/database/restore-policy.md", "MVB-PH11.1.5-DBE-013", ["وجود ملف Backup لا يعني إمكانية استعادة البيانات", "سلامة ملف النسخ الاحتياطي", "توافق Schema", "pg_restore", "بيئة معزولة"]),
    ("docs/engineering/development-environment/database/testing-specification.md", "MVB-PH11.1.5-DBE-014", ["Backup Restore Testing", "Verify Test Isolation", "MD5PasswordHasher", ":memory:", "Factory Boy", "Synthetic"]),
    ("docs/engineering/development-environment/database/security-specification.md", "MVB-PH11.1.5-DBE-015", ["يجب تقييم SSL/TLS وفق بيئة التشغيل، وعدم افتراض أن اتصال التطوير المحلي يحتاج نفس إعدادات الإنتاج", "Least Privilege", "Encryption in Transit", "Patch Management", "Sensitive Data Protection", "pg_trgm"]),
    ("docs/engineering/development-environment/database/monitoring-specification.md", "MVB-PH11.1.5-DBE-016", ["في مرحلة التطوير، تكفي أدوات التشخيص المناسبة، أما Production Observability فتحتاج تصميماً مستقلاً", "Slow Queries", "Lock Contention", "pg_isready", "Backup Status"]),
    ("docs/engineering/development-environment/database/windows-workflow.md", "MVB-PH11.1.5-DBE-017", ["الأوامر النهائية ستحدد بعد اعتماد طريقة استضافة PostgreSQL والأدوات والإصدارات", "لا يتم تغيير خدمات Windows أو المنافذ أو Firewall دون موافقة", "Port Conflicts", "Connection Refused", "docker-up", "Authentication Failures"]),
    ("docs/engineering/development-environment/database/adr-register.md", "MVB-PH11.1.5-DBE-018", ["ADR-1380", "ADR-1399", "C-36", "D-49", "Proposed"]),
    ("docs/engineering/development-environment/database/compatibility-audit-plan.md", "MVB-PH11.1.5-DBE-019", ["Compatibility Audit", "Windows Support", "Documentation Quality", "psycopg 3", "لا تثبيت"]),
    ("docs/engineering/development-environment/database/database-readiness-report.md", "MVB-PH11.1.5-DBE-020", ["PostgreSQL Installation: NOT AUTHORIZED", "Database Creation: NOT AUTHORIZED", "Database Configuration Changes: NOT AUTHORIZED", "بوابة §26", "Multiple PostgreSQL Installations", "Credential Exposure"]),
]

ADR_STATUS = {  # حالة §21 الحرفية لكل قرار (Pending ×13 · Proposed ×7)
    1380: "Pending", 1381: "Pending", 1382: "Pending", 1383: "Pending", 1384: "Pending", 1385: "Proposed", 1386: "Proposed", 1387: "Proposed", 1388: "Proposed", 1389: "Pending",
    1390: "Proposed", 1391: "Proposed", 1392: "Pending", 1393: "Pending", 1394: "Pending", 1395: "Pending", 1396: "Proposed", 1397: "Pending", 1398: "Pending", 1399: "Pending",
}

ADR_MAPPING = {  # خريطة القرار → الوثيقة التفصيلية (بالأسماء الفعلية — معرف كامل)
    1380: "postgresql-runtime-specification.md", 1381: "hosting-strategy.md", 1382: "hosting-strategy.md", 1383: "database-tools-specification.md", 1384: "django-connectivity-specification.md",
    1385: "naming-convention.md", 1386: "access-control-specification.md", 1387: "environment-isolation-specification.md", 1388: "testing-specification.md", 1389: "connection-management-specification.md",
    1390: "configuration-specification.md", 1391: "migration-governance.md", 1392: "backup-policy.md", 1393: "restore-policy.md", 1394: "security-specification.md",
    1395: "monitoring-specification.md", 1396: "testing-specification.md", 1397: "access-control-specification.md", 1398: "security-specification.md", 1399: "windows-workflow.md",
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
    print("تدقيق المرحلة الفرعية 11.1.5 — Database Environment Architecture")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق DBE العشرون ----------
    section("1) وثائق المواصفة العشرون (DBE-001..020)")  # عنوان
    for rel, doc_id, keywords in DBE_DOCS:  # المرور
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

    # ---------- [2] سلسلة قرارات ADR-1380..1399 ----------
    section("2) سلسلة قرارات ADR-1380..1399 (الأقسام الأحد عشر + حالة §21)")  # عنوان
    for num in range(1380, 1400):  # القرارات العشرون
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
        check(f"الوثيقة التفصيلية: {name}", f"engineering/development-environment/database/{ADR_MAPPING[num]}" in content, "رابط ناقص")  # الربط بDBE
        check(f"الآثار الثلاثة: {name}", "Security Impact" in content and "Operational Impact" in content and "Testing Impact" in content, "أقسام غائبة")  # امتداد السلسلة
    referenced_ids = set(re.findall(r"ADR-(138[0-9]|139[0-9])(?!\d)", "".join(read(rel) or "" for rel, _, _ in DBE_DOCS)))  # معرفات داخل وثائق DBE
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"ADR-{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-138x/139x في وثائق DBE يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    register = read("docs/engineering/development-environment/database/adr-register.md") or ""  # سجل القرارات
    check("سجل DBE-018 يغطي القرارات العشرين", all(f"ADR-{n}" in register for n in range(1380, 1400)), "سجل ناقص")  # الاكتمال
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # السجل المركزي
    check("التسوية C-36 موثقة (معمارية القاعدة بجرد فعلي)", "C-36" in dec, "ناقصة")  # C-36
    check("المؤجل D-49 موثق (حدود §25 وNOT AUTHORIZED الثلاثي)", "D-49" in dec, "ناقص")  # D-49

    # ---------- [3] قيود §25 — لا تثبيت ولا إنشاء ولا تكوين ----------
    section("3) قيود §25 — تصميم-وثائقي بجرد فعلي (PostgreSQL Installation & Database Creation NOT AUTHORIZED)")  # عنوان
    compose_src = (ROOT / "infrastructure/docker/docker-compose.yml").read_text(encoding="utf-8")  # القائم
    frozen_compose = ["postgres:16-alpine", "redis:7-alpine", "nexus-postgres", "nexus-redis", "nexus-backend", "nexus-celery", "nexus-web", "nexus_pgdata", "nexus_redisdata", "pg_isready", "redis-cli\", \"ping", "5432:5432", "6379:6379", "../database/init:/docker-entrypoint-initdb.d:ro", "migrate --noinput", "service_healthy", "govstack-nexus-dev", "celery -A config worker -l info", "3000:3000"]  # العناصر المجمدة
    check("compose كما هو (الخدمات الخمس والأحجام والفحوص)", all(k in compose_src for k in frozen_compose), f"نواقص: {[k for k in frozen_compose if k not in compose_src]}")  # §25
    check("compose بلا خدمة قاعدة إضافية (لا pgAdmin ولا backup)", "pgadmin" not in compose_src.lower() and "backup" not in compose_src.lower() and "pgbouncer" not in compose_src.lower(), "خدمة جديدة")  # §25
    check("compose بلا تعريفات volumes إضافية", compose_src.count("nexus_pgdata") == 2 and compose_src.count("nexus_redisdata") == 2, "حجم جديد")  # §25 (mount + تعريف لكل حجم)
    init_sql_path = ROOT / "infrastructure/database/init/01-init.sql"  # سكربت التهيئة
    init_sql = init_sql_path.read_text(encoding="utf-8") if init_sql_path.exists() else ""  # المحتوى
    check("01-init.sql كما هو (pg_trgm + unaccent للتطوير فقط)", "pg_trgm" in init_sql and "unaccent" in init_sql and "للتطوير فقط" in init_sql, "سكربت متغير")  # §25
    sql_files = [p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*.sql") if "node_modules" not in p.parts and "__pycache__" not in p.parts]  # SQL بالمستودع
    check("ملف SQL واحد كما هو (لا Schema أو Tables جديدة)", sql_files == ["infrastructure/database/init/01-init.sql"], f"الحالة: {sql_files}")  # §25
    dump_files = [p.name for p in ROOT.rglob("*") if p.suffix in {".dump", ".backup", ".sql.gz"} and "node_modules" not in p.parts]  # النسخ
    check("صفر ملفات نسخ احتياطي (لا Backup Jobs)", not dump_files, f"الحالة: {dump_files}")  # §25
    backend_py_count = len([p for p in (ROOT / "apps/backend").rglob("*.py") if "__pycache__" not in p.parts])  # الباك إند
    check("جرد الباك إند كما هو (84 ملفاً)", backend_py_count == 84, f"الحالة: {backend_py_count}")  # §25
    modules_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # الوحدات
    check("صفر Django Models جديدة (45 ملفاً كما هي)", modules_py_count == 45, f"الحالة: {modules_py_count}")  # §25
    mig_files = [p.name for p in (ROOT / "apps/backend/modules/identity_access/infrastructure/persistence/migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو (لا Migrations جديدة)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §25
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    check("صفر SQL خام بالوحدات (إدخال بيانات أو جداول ممنوع)", not any(m in modules_src_all for m in ["CREATE TABLE", "ALTER TABLE", "INSERT INTO", "postgresql://", "AKIA", "PRIVATE KEY"]), "سلسلة ممنوعة")  # §25
    prod_src = (ROOT / "apps/backend/config/settings/production.py").read_text(encoding="utf-8")  # الإنتاج
    check("production.py كما هو (CONN_MAX_AGE=60 + الإلزامية)", '"CONN_MAX_AGE": 60' in prod_src and 'os.environ["POSTGRES_DB"]' in prod_src and "SECURE_SSL_REDIRECT" in prod_src, "إعدادات متغيرة")  # §25
    dev_src = (ROOT / "apps/backend/config/settings/development.py").read_text(encoding="utf-8")  # التطوير
    check("development.py كما هو (postgresql + POSTGRES_*)", "django.db.backends.postgresql" in dev_src and 'os.environ.get("POSTGRES_DB", "govstack_nexus")' in dev_src and 'os.environ.get("POSTGRES_USER", "nexus_dev")' in dev_src, "إعدادات متغيرة")  # §25
    test_src = (ROOT / "apps/backend/config/settings/testing.py").read_text(encoding="utf-8")  # الاختبار
    check("testing.py كما هو (:memory: + MD5 + EAGER — بلا PostgreSQL اختباري)", '":memory:"' in test_src and "MD5PasswordHasher" in test_src and "CELERY_TASK_ALWAYS_EAGER = True" in test_src and "postgres" not in test_src, "إعدادات متغيرة")  # §25
    env_example = (ROOT / ".env.example").read_text(encoding="utf-8")  # القالب
    check(".env.example كما هو (مجموعة POSTGRES الخماسية)", all(k in env_example for k in ["POSTGRES_HOST", "POSTGRES_PORT", "POSTGRES_DB", "POSTGRES_USER", "POSTGRES_PASSWORD"]) and "[مطلوب]" in env_example and "لا أسرار حقيقية هنا أبداً" in env_example, "قالب متغير")  # §25
    env_template_count = sum(1 for env in ["development", "staging", "production"] for f in [".env.example", "README.md"] if (ROOT / f"infrastructure/environments/{env}/{f}").exists())  # القوالب
    check("قوالب البيئات الثلاثة كما هي (6 ملفات)", env_template_count == 6, f"الحالة: {env_template_count}")  # §25
    check("لا .env فعلي بالمستودع", not (ROOT / ".env").exists(), "ملف .env موجود")  # §25
    makefile_src = (ROOT / "Makefile").read_text(encoding="utf-8")  # الملف
    check("Makefile كما هو (docker-up/down بcompose)", "docker compose -f infrastructure/docker/docker-compose.yml up -d" in makefile_src and "docker compose -f infrastructure/docker/docker-compose.yml down" in makefile_src, "Makefile متغير")  # §25
    ps1_files = sorted(p.name for p in (ROOT / "scripts/development").glob("*.ps1"))  # السكربتات
    check("سكربتات PowerShell الثلاث كما هي (لا خدمات Windows)", ps1_files == ["dev-commands.ps1", "dev-up.ps1", "setup-dev.ps1"], f"الحالة: {ps1_files}")  # §25
    gitignore_src = (ROOT / ".gitignore").read_text(encoding="utf-8")  # التجاهل
    check(".gitignore كما هو (.venv/ و*.sqlite3 و.env)", ".venv/" in gitignore_src and "*.sqlite3" in gitignore_src and ".env" in gitignore_src, "تجاهل متغير")  # §25
    check("لا .venv داخل apps/backend", not list((ROOT / "apps/backend").glob(".venv")), "بيئة منشأة")  # §25
    check("لا .vscode/ منشأة", not (ROOT / ".vscode").exists(), "دليل منشأ")  # §25
    pyproject = read("apps/backend/pyproject.toml") or ""  # الاعتماديات
    frozen_deps = ['"Django>=5.1,<5.3"', '"djangorestframework>=3.15,<3.17"', '"celery[redis]>=5.4,<6"', '"redis>=5.0,<7"', '"python-dotenv>=1.0,<2"', '"psycopg[binary]>=3.2,<4"']  # الست
    check("اعتماديات التشغيل الست كما هي (لا pgAdmin/DBeaver/Pooler)", all(d in pyproject for d in frozen_deps), "اعتمادية متغيرة")  # §25
    new_tools = ["pgadmin", "dbeaver", "pgbouncer", "factory", "coverage", "mypy", "pyright", "safety", "bandit"]  # أدوات ممنوعة
    check("لا أدوات قاعدة جديدة بpyproject", not any(t in pyproject for t in new_tools), "أداة مثبتة")  # §25
    dev_block = pyproject.split("dev = [", 1)[1].split("]", 1)[0] if "dev = [" in pyproject else ""  # كتلة dev
    dev_packages = [l for l in dev_block.splitlines() if l.strip().startswith('"')]  # البنود
    check("أدوات التطوير الثلاث كما هي (dev trio)", all(t in dev_block for t in ["pytest>=8.3,<9", "pytest-django>=4.9,<5", "ruff>=0.8,<1"]) and len(dev_packages) == 3, "اعتمادية جديدة")  # §25
    integrations_count = len([p for p in (ROOT / "integrations").rglob("*") if p.is_file()])  # التكاملات
    check("integrations كما هي (27 ملفاً)", integrations_count == 27, f"الحالة: {integrations_count}")  # §25
    package_dirs = sorted(p.name for p in (ROOT / "packages").iterdir() if not p.name.startswith("."))  # الحزم
    check("packages كما هي (تسع حزم)", package_dirs == ["api-client", "api-contracts", "design-system", "eslint-config", "i18n", "shared-types", "typescript-config", "ui", "utilities"], f"الحالة: {package_dirs}")  # §25
    lock = (ROOT / "pnpm-lock.yaml").read_text(encoding="utf-8", errors="ignore")  # القفل
    check("pnpm-lock.yaml كما هو (2946 سطراً)", lock.count("\n") == 2946, f"الحالة: {lock.count(chr(10))} سطر")  # §25
    web_src_files = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/web/src").rglob("*") if p.is_file())  # الواجهة
    check("apps/web/src كما هي (26 ملفاً)", len(web_src_files) == 26, f"الحالة: {len(web_src_files)}")  # §25
    precommit_src = (ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8")  # الخطافات
    check("pre-commit كما هو (v5.0.0/v0.8.4/v3.1.0)", "v5.0.0" in precommit_src and "v0.8.4" in precommit_src and "v3.1.0" in precommit_src, "خطافات متغيرة")  # §25
    ci_src = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")  # الخط القائم
    check("ci.yml كما هو (backend job كما هو)", 'python-version: "3.12"' in ci_src and "pytest tests/unit -q" in ci_src and "validate-backend-layers.py" in ci_src, "خط متغير")  # §25
    test_files_present = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/backend/tests").rglob("*.py") if p.name != "__init__.py" and "__pycache__" not in p.parts)  # الاختبارات
    check("ملفات الاختبار الخمسة كما هي", test_files_present == sorted(TEST_FILES), f"الحالة: {len(test_files_present)} ملف")  # §25
    test_count = sum((ROOT / rel).read_text(encoding="utf-8").count("def test_") for rel in TEST_FILES if (ROOT / rel).exists())  # الدوال
    check("22 اختباراً كما هي", test_count == 22, f"الحالة: {test_count}")  # §25
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # الحدود
    pytest_run = subprocess.run([sys.executable, "-m", "pytest", "--tb=short", "-q"], capture_output=True, text=True, cwd=ROOT / "apps/backend")  # الحي
    check("حزمة الاختبار المجمدة تمر حياً (22 passed على :memory:)", pytest_run.returncode == 0 and "22 passed" in pytest_run.stdout, pytest_run.stdout[-160:] or pytest_run.stderr[-160:])  # §25

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    vreport = read("docs/validation/phase-11.1.5-validation-report.md")  # التحقق
    creport = read("docs/reports/phase-11.1.5-completion-report.md")  # الإكمال
    check("تقرير التحقق صادر (MVB-PH11.1.5-VR)", vreport is not None, "غائب")  # التحقق
    check("تقرير الإكمال صادر (MVB-PH11.1.5-CR)", creport is not None, "غائب")  # الإكمال
    check("التقارير تحمل حالة البوابة (PENDING APPROVAL + NOT AUTHORIZED)", vreport is not None and creport is not None and "PENDING APPROVAL" in vreport and "NOT AUTHORIZED" in vreport and "PENDING APPROVAL" in creport and "NOT AUTHORIZED" in creport, "حالة ناقصة")  # §26

    # ---------- خلاصة معايير القبول (§23 — 20 بنداً) ----------
    section("خلاصة معايير القبول (§23)")  # عنوان
    def doc(rel: str) -> str:  # مساعد
        return read(rel) or ""  # المحتوى
    dbe = "docs/engineering/development-environment/database/"  # الدليل
    ac = {  # خريطة البنود العشرين (§23)
        "AC-01 نطاق القاعدة معرف": "لا تصمم جميع جداول النظام أو كياناتها" in doc(dbe + "database-environment-architecture.md") and "PostgreSQL Installation: NOT AUTHORIZED" in doc(dbe + "database-environment-architecture.md"),  # DBE-001
        "AC-02 استراتيجية PostgreSQL موثقة": "لا يتم اختيار رقم إصدار نهائي دون Compatibility Audit" in doc(dbe + "postgresql-runtime-specification.md") and "nexus_pgdata" in doc(dbe + "postgresql-runtime-specification.md"),  # DBE-002
        "AC-03 استراتيجية الإصدار مقيَّمة": "Compatibility Audit" in doc(dbe + "compatibility-audit-plan.md") and "postgres:16-alpine" in doc(dbe + "postgresql-runtime-specification.md"),  # DBE-019
        "AC-04 خيارات الاستضافة مُقارنة": "Decision: PENDING APPROVAL" in doc(dbe + "hosting-strategy.md") and "Initial Simplicity" in doc(dbe + "hosting-strategy.md"),  # DBE-003
        "AC-05 أدوات الإدارة مقيَّمة": "pgAdmin" in doc(dbe + "database-tools-specification.md") and "DBeaver" in doc(dbe + "database-tools-specification.md"),  # DBE-004
        "AC-06 عزل التطوير والاختبار معرف": "لا يجوز استخدام Production Database للاختبارات المحلية" in doc(dbe + "environment-isolation-specification.md") and ":memory:" in doc(dbe + "environment-isolation-specification.md"),  # DBE-005
        "AC-07 سياسة التسمية موثقة": "هذه أسماء مقترحة وليست موارد تم إنشاؤها" in doc(dbe + "naming-convention.md") and "snake_case" in doc(dbe + "naming-convention.md"),  # DBE-006
        "AC-08 أدوار قاعدة البيانات معرفة": "يجب تحديد التصميم النهائي للصلاحيات وفق بيئة التشغيل وسياسة الأمن" in doc(dbe + "access-control-specification.md") and "nexus_dev" in doc(dbe + "access-control-specification.md"),  # DBE-007
        "AC-09 متطلبات اتصال Django موثقة": "يجب ألا تحتوي Source Code على بيانات الاتصال السرية" in doc(dbe + "django-connectivity-specification.md") and "Connection Timeout" in doc(dbe + "django-connectivity-specification.md"),  # DBE-008
        "AC-10 توافق المشغل مراجع": "Windows Installation Requirements" in doc(dbe + "django-connectivity-specification.md") and "psycopg[binary]" in doc(dbe + "django-connectivity-specification.md"),  # DBE-008
        "AC-11 متطلبات إدارة الاتصال معرفة": "يجب ألا يتم اختيار قيم Connection Limits قبل تحديد موارد قاعدة البيانات والحمل المتوقع" in doc(dbe + "connection-management-specification.md") and "CONN_MAX_AGE" in doc(dbe + "connection-management-specification.md"),  # DBE-009
        "AC-12 سياسة التكوين موثقة": "هذه أسماء توضيحية فقط" in doc(dbe + "configuration-specification.md") and "عدم تخزين Password داخل Git" in doc(dbe + "configuration-specification.md"),  # DBE-010
        "AC-13 حوكمة الترحيل معرفة": "لا ينبغي تعديل Migration سبق تطبيقها على بيئة مشتركة أو إنتاجية دون إجراء مراجعة هندسية مناسبة" in doc(dbe + "migration-governance.md") and "0001_initial.py" in doc(dbe + "migration-governance.md"),  # DBE-011
        "AC-14 متطلبات النسخ الاحتياطي معرفة": "لا يتم اعتماد أرقام RPO وRTO قبل تحديد المتطلبات التشغيلية" in doc(dbe + "backup-policy.md") and "pg_dump" in doc(dbe + "backup-policy.md"),  # DBE-012
        "AC-15 متطلبات الاستعادة معرفة": "وجود ملف Backup لا يعني إمكانية استعادة البيانات" in doc(dbe + "restore-policy.md") and "توافق Schema" in doc(dbe + "restore-policy.md"),  # DBE-013
        "AC-16 استراتيجية الاختبار موثقة": "Backup Restore Testing" in doc(dbe + "testing-specification.md") and "Verify Test Isolation" in doc(dbe + "testing-specification.md"),  # DBE-014
        "AC-17 متطلبات الأمن معرفة": "يجب تقييم SSL/TLS وفق بيئة التشغيل، وعدم افتراض أن اتصال التطوير المحلي يحتاج نفس إعدادات الإنتاج" in doc(dbe + "security-specification.md") and "Least Privilege" in doc(dbe + "security-specification.md"),  # DBE-015
        "AC-18 متطلبات المراقبة معرفة": "في مرحلة التطوير، تكفي أدوات التشخيص المناسبة، أما Production Observability فتحتاج تصميماً مستقلاً" in doc(dbe + "monitoring-specification.md") and "pg_isready" in doc(dbe + "monitoring-specification.md"),  # DBE-016
        "AC-19 توافق Windows مراجع": "لا يتم تغيير خدمات Windows أو المنافذ أو Firewall دون موافقة" in doc(dbe + "windows-workflow.md") and "Connection Refused" in doc(dbe + "windows-workflow.md"),  # DBE-017
        "AC-20 المراجعة والاعتماد مسجلان": creport is not None and "PENDING APPROVAL" in creport,  # DBE-020+CR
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
    print("✅ خرجات المرحلة الفرعية 11.1.5 مكتملة ومتسقة — الحالة: PROPOSED — PENDING APPROVAL (بوابة §26)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
