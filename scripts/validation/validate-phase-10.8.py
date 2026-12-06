#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.8 — Backend Foundation Integration & Readiness
GOVSTACK NEXUS — MVB-PH10.8 (BIR-001..020 + ADR-108-001..016)
الاستخدام: python scripts/validation/validate-phase-10.8.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §22 + معايير القبول 25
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
PENDING = "Proposed — Pending Approval (بوابة §23)"  # حالة كل مخرجات المرحلة

BIR_DOCS = [  # وثائق 10.8 العشرون: (المسار، المعرف، كلمات اتساق)
    ("docs/architecture/backend-integration/backend-integration-architecture.md", "MVB-PH10.8-BIR-001", ["كنظام هندسي واحد متماسك", "معمارية منطقية لا طوبولوجيا نشر", "قواعد الاعتمادية الثماني", "INFRASTRUCTURE ADAPTERS", "المجال لا يستورد Django"]),
    ("docs/architecture/backend-integration/architecture-reconciliation-report.md", "MVB-PH10.8-BIR-002", ["بشكل مستقل", "16 حزمة وحدة فعلية", "country_profiles", "software_products", "لا وحدات فارغة", "17 مرحلة"]),
    ("docs/architecture/backend-integration/backend-module-inventory.md", "MVB-PH10.8-BIR-003", ["لا نطاق MVP معتمد", "نماذج ORM الداخلية لوحدة أخرى", "Identity & Access", "Core candidate", "الوحدة العشرة"]),
    ("docs/architecture/backend-integration/ddd-integration-report.md", "MVB-PH10.8-BIR-004", ["entities/user.py", "value_objects/email_address.py", "السبعة ممثلة فعلياً", "repositories/user_repository.py"]),
    ("docs/architecture/backend-integration/application-integration-specification.md", "MVB-PH10.8-BIR-005", ["HTTP REQUEST", "طبقة الـ API يجب ألا تصبح مالكاً", "commands/register_user.py", "dto/user_dto.py"]),
    ("docs/architecture/backend-integration/persistence-integration-report.md", "MVB-PH10.8-BIR-006", ["كنظام واحد", "قواعد التكامل التسع", "التحقق حرفياً §6.3", "الثمانية"]),
    ("docs/architecture/backend-integration/transaction-integration-report.md", "MVB-PH10.8-BIR-007", ["REP-010", "مزدوجة", "on_commit", "ملتزمة-جزئياً"]),
    ("docs/architecture/backend-integration/api-integration-specification.md", "MVB-PH10.8-BIR-008", ["api-v1.yaml", "OpenAPI 3.1.0", "الثلاثة عشر", "success, data, message, error", "أخطاء SQL"]),
    ("docs/architecture/backend-integration/frontend-backend-integration-specification.md", "MVB-PH10.8-BIR-009", ["مصدر الحقيقة", "packages/api-client", "قواعد التكامل السبع", "i18n", "للتوافق الخلفي"]),
    ("docs/architecture/backend-integration/iam-integration-readiness-report.md", "MVB-PH10.8-BIR-010", ["المصادقة تحدد الفاعل", "الأحدى عشر", "مرحلة هندسة الهوية والوصول المخصصة", "من جانب الخادم"]),
    ("docs/architecture/backend-integration/background-processing-specification.md", "MVB-PH10.8-BIR-011", ["مرشحان", "ضوابط الهندسة العشرة", "لا وسيط رسائل ولا تنفيذ Outbox", "on_commit"]),
    ("docs/architecture/backend-integration/configuration-integration-specification.md", "MVB-PH10.8-BIR-012", ["البيئات الأربع", "متطلبات التهيئة العشرة", "القواعد الخمس", "Staging"]),
    ("docs/architecture/backend-integration/observability-integration-specification.md", "MVB-PH10.8-BIR-013", ["الركائز الثلاث", "FRONTEND REQUEST", "تنقح قبل التسجيل", "BE-013"]),
    ("docs/architecture/backend-integration/error-handling-standard.md", "MVB-PH10.8-BIR-014", ["الفئات التسع", "فئات أخطاء داخلية مستقرة", "آمنة ومقصودة", "nexus_exception_handler"]),
    ("docs/architecture/backend-integration/backend-quality-standards.md", "MVB-PH10.8-BIR-015", ["يجب ألا تُقبل وحدة", "بوابات الجودة السبع", "الثمانية"]),
    ("docs/architecture/backend-integration/testing-integration-matrix.md", "MVB-PH10.8-BIR-016", ["متطلبات الاختبار التسع", "security وperformance وacceptance", "22 اختباراً", "TEN-T01..T07"]),
    ("docs/architecture/backend-integration/architecture-traceability-matrix.md", "MVB-PH10.8-BIR-017", ["unresolved engineering gap", "13/13", "المصدر الفعلي", "Observability"]),
    ("docs/architecture/backend-integration/repository-structure-review.md", "MVB-PH10.8-BIR-018", ["لا أمر بإنشاء كل مجلد", "16 حزمة", "لا وحدات فارغة", "لا نماذج ORM قبل اعتماد"]),
    ("docs/architecture/backend-integration/adr-package.md", "MVB-PH10.8-BIR-019", ["ADR-108-001", "ADR-108-016", "C-29", "D-42", "التسعة"]),
    ("docs/architecture/backend-integration/backend-readiness-assessment.md", "MVB-PH10.8-BIR-020", ["الأسئلة الخمسة", "PASS WITH LIMITATIONS", "BLOCKED", "لا يمكن أن يثبت أن الباك إند جاهز", "Development Environment & DevOps Foundation"]),
]

ADR_MAPPING = {  # خريطة القرار → الوثيقة التفصيلية (من السلسلة أعلاه)
    1: "backend-integration-architecture.md", 2: "backend-module-inventory.md", 3: "application-integration-specification.md", 4: "persistence-integration-report.md",
    5: "api-integration-specification.md", 6: "frontend-backend-integration-specification.md", 7: "iam-integration-readiness-report.md", 8: "iam-integration-readiness-report.md",
    9: "background-processing-specification.md", 10: "configuration-integration-specification.md", 11: "observability-integration-specification.md", 12: "error-handling-standard.md",
    13: "backend-quality-standards.md", 14: "testing-integration-matrix.md", 15: "backend-readiness-assessment.md", 16: "architecture-traceability-matrix.md",
}

ADR_SECTIONS = [  # أقسام §18 التسعة المطلوبة + امتدادات السلسلة — هذه المرحلة تجمع الأثر الأمني والتشغيلي والاختبار الثلاثة حرفياً
    "## السياق",  # Context (مطلوب)
    "## بيان المشكلة",  # Problem (مطلوب)
    "## محددات القرار",  # امتداد السلسلة
    "## البدائل",  # Alternatives (مطلوب)
    "## القرار المقترح",  # Proposed Decision (مطلوب)
    "## العواقب",  # Consequences (مطلوب)
    "## المخاطر",  # امتداد السلسلة
    "## الأثر الأمني",  # Security Impact (مطلوب — §18)
    "## الأثر التشغيلي",  # Operational Impact (مطلوب — §18)
    "## الأثر على الاختبار",  # Testing Impact (مطلوب — §18)
    "## حالة الاعتماد",  # Approval Status (مطلوب)
]

TEST_FILES = [  # ملفات الاختبار الخمسة المجمدة (لا تعديل دون اعتماد — §22)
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
    print("تدقيق المرحلة 10.8 — Backend Foundation Integration & Readiness")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق BIR العشرون ----------
    section("1) وثائق المواصفة العشرون (BIR-001..BIR-020)")  # عنوان
    for rel, doc_id, keywords in BIR_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"معرف الوثيقة صحيح: {doc_id}", doc_id in content, "معرف غائب")  # المعرف
        check(f"حالة معلقة: {doc_id}", PENDING in content, "حالة خاطئة")  # البوابة §23
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-108 ----------
    section("2) سلسلة قرارات ADR-108-001..016 (الأقسام الأحد عشر)")  # عنوان
    for num in range(1, 17):  # 16 قراراً
        matches = list((ROOT / "docs/decisions").glob(f"ADR-108-{num:03d}-*.md"))  # الملف بالرقم
        check(f"موجود: ADR-108-{num:03d}", len(matches) == 1, f"الحالة: {len(matches)} ملف")  # الوجود الفريد
        if not matches:  # بلا ملف
            continue  # التالي
        content = matches[0].read_text(encoding="utf-8")  # المحتوى
        name = matches[0].stem  # الاسم
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام أحد عشر: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", PENDING in content, "حالة خاطئة")  # البوابة §23
        check(f"الوثيقة التفصيلية: {name}", f"backend-integration/{ADR_MAPPING[num]}" in content, "رابط ناقص")  # الربط بBIR
        check(f"الأثر الأمني والتشغيلي والاختبار: {name}", "Security Impact" in content and "Operational Impact" in content and "Testing Impact" in content, "أقسام §18 غائبة")  # حرفية §18
    referenced_ids = set(re.findall(r"ADR-108-\d{3}", "".join(read(rel) or "" for rel, _, _ in BIR_DOCS)))  # معرفات داخل وثائق BIR
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-108 في وثائق BIR يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    register = read("docs/architecture/backend-integration/adr-package.md") or ""  # سجل القرارات
    check("سجل BIR-019 يغطي القرارات الستة عشر", all(f"ADR-108-{n:03d}" in register for n in range(1, 17)), "سجل ناقص")  # الاكتمال
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # سجل القرارات المركزي
    check("التسوية C-29 موثقة (الأساس المتكامل)", "C-29" in dec, "ناقصة")  # C-29
    check("المؤجل D-42 موثق (التنفيذ والتكامل)", "D-42" in dec, "ناقص")  # D-42

    # ---------- [3] قيود §22 — لا تنفيذ ولا بنية جديدة ولا تعديل قائمة ----------
    section("3) قيود §22 — خارج النطاق (تصميم-وثائقي حصراً)")  # عنوان
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    forbidden_markers = ["kubernetes", "terraform", "helm", "rabbitmq", "kafka", "import redis", "redis://", "from celery", "import celery"]  # آثار تنفيذ محظور
    check("لا آثار تنفيذ محظور بالوحدات (لا وسيط ولا Kubernetes ولا Outbox كود)", not any(m in modules_src_all.lower() for m in forbidden_markers), "أثر ممنوع")  # §22/§10.3
    outbox_code = [l.split("#")[0] for l in modules_src_all.splitlines() if "outbox" in l.split("#")[0].lower()]  # Outbox بالكود حصراً (التعليق التوثيقي القائم من 10.6 مسموح — بلا تنفيذ)
    check("صفر كود Outbox بالوحدات (الإشارة التعليمية القائمة فقط لا تنفيذ)", not outbox_code, f"أسطر كود: {outbox_code[:2]}")  # §10.3 حرفياً
    prod_markers = ["postgresql://", "postgres://", "ALTER TABLE", "CREATE TABLE", "INSERT INTO", "DROP TABLE", "AKIA", "PRIVATE KEY"]  # سلاسل قاعدة إنتاج/اعتماديات
    check("صفر سلاسل قاعدة-إنتاج أو اعتماديات بالوحدات", not any(m in modules_src_all for m in prod_markers), "سلسلة ممنوعة")  # §22
    pyproject = read("apps/backend/pyproject.toml") or ""  # الاعتماديات
    new_tools = ["testcontainers", "locust", "hypothesis", "factory_boy", "coverage", "Faker", "bandit", "safety", "semgrep", "snyk", "drf-spectacular"]  # أدوات جديدة ممنوعة الاعتماد
    check("لا أدوات جديدة مثبتة (pyproject كما هو)", not any(t in pyproject for t in new_tools), "أداة مثبتة")  # §22
    check("إعدادات pytest كما هي (testing · pythonpath · testpaths)", 'DJANGO_SETTINGS_MODULE = "config.settings.testing"' in pyproject and 'pythonpath = ["."]' in pyproject and 'testpaths = ["tests"]' in pyproject, "إعداد متغير")  # التجميد
    dev_block = pyproject.split("dev = [", 1)[1].split("]", 1)[0] if "dev = [" in pyproject else ""  # كتلة أدوات التطوير
    dev_packages = [l for l in dev_block.splitlines() if l.strip().startswith('"')]  # بنود الاعتماديات
    check("أدوات التطوير الثلاث كما هي (pytest · pytest-django · ruff)", all(t in dev_block for t in ["pytest>=8.3,<9", "pytest-django>=4.9,<5", "ruff>=0.8,<1"]) and len(dev_packages) == 3, "اعتمادية جديدة")  # §22
    compose_rel = sorted(str(p.relative_to(ROOT)) for p in ROOT.rglob("docker-compose*.yml"))  # ملفات التجميع
    compose_src = read("infrastructure/docker/docker-compose.yml") or ""  # الملف المعتمد مسبقاً (REP-009)
    check("docker-compose كما هو (الملف المعتمد مسبقاً بلا تعديل)", compose_rel == ["infrastructure/docker/docker-compose.yml"] and "govstack-nexus-dev" in compose_src and "postgres:16-alpine" in compose_src, f"الحالة: {compose_rel}")  # §22 — لا بنية جديدة
    module_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # عدد ملفات الوحدات
    check("صفر تعديل كود مصدر (45 ملفاً كما هي)", module_py_count == 45, f"الحالة: {module_py_count}")  # §22
    backend_py_count = len([p for p in (ROOT / "apps/backend").rglob("*.py") if "__pycache__" not in p.parts])  # إجمالي الباك إند
    check("جرد الباك إند كما هو (84 ملفاً — لا ملفات جديدة)", backend_py_count == 84, f"الحالة: {backend_py_count}")  # §22
    test_dirs = sorted(p.name for p in (ROOT / "apps/backend/tests").iterdir() if p.is_dir() and p.name != "__pycache__")  # مجلدات الاختبار
    check("مجلدات الاختبار كما هي (5 مجلدات قائمة)", test_dirs == ["architecture", "contract", "functional", "integration", "unit"], f"الحالة: {test_dirs}")  # §22
    frozen_absent = ["apps/backend/tests/security", "apps/backend/tests/performance", "apps/backend/tests/acceptance", "apps/backend/integrations", "apps/backend/README.md"]  # غيابات مجمّدة (توفيق BIR-018)
    check("لا بنية جديدة منشأة (الفجوات المسجلة تظل غائبة)", not any((ROOT / p).exists() for p in frozen_absent), "بنية جديدة")  # §22/BIR-018
    mig_files = [p.name for p in (ROOT / "apps/backend/modules/identity_access/infrastructure/persistence/migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو (لا ترحيلات جديدة أو مطبقة)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §22
    models_src = read("apps/backend/modules/identity_access/infrastructure/persistence/models.py") or ""  # النموذج
    check("النموذج كما هو (لا نماذج إنتاج جديدة)", 'db_table = "identity_access_users"' in models_src and "UUIDField" in models_src, "نموذج متغير")  # §22
    settings_dir = ROOT / "apps/backend/config/settings"  # الإعدادات
    settings_files = sorted(p.name for p in settings_dir.glob("*.py") if p.name != "__pycache__")  # الملفات
    base_src = (settings_dir / "base.py").read_text(encoding="utf-8")  # الأساس
    testing_src = (settings_dir / "testing.py").read_text(encoding="utf-8")  # بيئة الاختبار المجمدة
    check("الإعدادات كما هي (خمسة ملفات — لا تغيير تهيئة)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"], f"الحالة: {settings_files}")  # §22
    check("anchors القائمة ثابتة (معالج موحد · Deny افتراضي · HSTS · celery)", 'EXCEPTION_HANDLER' in base_src and 'IsAuthenticated' in base_src and 'CELERY_BROKER_URL' in base_src and 'SECURE_HSTS' in (settings_dir / "production.py").read_text(encoding="utf-8"), "مرساة متغيرة")  # §22
    check("testing.py كما هو (SQLite بالذاكرة · MD5 · EAGER)", ":memory:" in testing_src and "MD5PasswordHasher" in testing_src and "TASK_ALWAYS_EAGER" in testing_src, "بيئة متغيرة")  # التجميد
    urls_src = read("apps/backend/config/urls.py") or ""  # التوجيه
    check("التوجيه كما هو (/api/v1/identity/ + /api/health/)", 'api/v1/identity/' in urls_src and 'api/health/' in urls_src, "مسارات متغيرة")  # §22
    celery_src = read("apps/backend/config/celery.py") or ""  # الهيكل المعتمد سلفاً
    check("celery.py كما هو (هيكل معتمد سلفاً — لا وسيط يعمل)", 'Celery("govstack_nexus")' in celery_src and "config.settings.development" in celery_src, "هيكل متغير")  # §10
    workers_src = read("apps/backend/workers/tasks/health_tasks.py") or ""  # مهمة الصحة القائمة
    check("workers/tasks كما هي (مهمة ping المرجعية القائمة)", "shared_task" in workers_src and "workers.health.ping" in workers_src, "مهام متغيرة")  # §10
    test_files_present = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/backend/tests").rglob("*.py") if p.name != "__init__.py" and "__pycache__" not in p.parts)  # ملفات الاختبار
    check("ملفات الاختبار الخمسة كما هي (لا اختبارات جديدة)", test_files_present == sorted(TEST_FILES), f"الحالة: {len(test_files_present)} ملف")  # §22
    test_count = sum((ROOT / rel).read_text(encoding="utf-8").count("def test_") for rel in TEST_FILES if (ROOT / rel).exists())  # عدد الدوال
    check("22 اختباراً كما هي (لا إضافة ولا حذف)", test_count == 22, f"الحالة: {test_count}")  # §22
    raw_sql_absent = ".raw(" not in modules_src_all and "RawSQL" not in modules_src_all  # معلمية ORM حصراً
    check("raw SQL بالوحدات صفر (معلمية ORM حصراً)", raw_sql_absent, "أثر SQL خام")  # ISA-005 مستمرة
    domain_files = list((ROOT / "apps/backend/modules/identity_access/domain").rglob("*.py"))  # ملفات المجال
    domain_pure = all(("django" not in f.read_text(encoding="utf-8")) and ("mapper" not in f.read_text(encoding="utf-8").lower()) and ("transaction" not in f.read_text(encoding="utf-8").lower()) and ("unit of work" not in f.read_text(encoding="utf-8").lower()) and ("queryset" not in f.read_text(encoding="utf-8").lower()) for f in domain_files)  # نقاء المجال
    check("استقلالية المجال مستمرة (صفر Django وMapper وTransaction وUoW وQuerySet في domain/)", domain_pure and len(domain_files) > 0, "تسريب محتمل")  # §3.2
    check("صفر tenant في الوحدات", "tenant" not in modules_src_all.lower(), "ذكر tenant")  # ISA-007 مستمرة
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص المعماري
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل الفعلي
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # النتيجة
    pytest_run = subprocess.run([sys.executable, "-m", "pytest", "--tb=short", "-q"], capture_output=True, text=True, cwd=ROOT / "apps/backend")  # التشغيل الحي
    check("حزمة الاختبار المجمدة تمر حياً (22 passed)", pytest_run.returncode == 0 and "22 passed" in pytest_run.stdout, pytest_run.stdout[-160:] or pytest_run.stderr[-160:])  # §22

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    vreport = read("docs/validation/phase-10.8-validation-report.md")  # تقرير التحقق
    creport = read("docs/reports/phase-10.8-completion-report.md")  # تقرير الإكمال
    check("تقرير التحقق صادر (MVB-PH10.8-VR)", vreport is not None, "غائب")  # التحقق
    check("تقرير الإكمال صادر (MVB-PH10.8-CR)", creport is not None, "غائب")  # الإكمال
    check("التقارير تحمل حالة البوابة (PENDING APPROVAL + NOT AUTHORIZED)", vreport is not None and creport is not None and "PENDING APPROVAL" in vreport and "NOT AUTHORIZED" in vreport and "PENDING APPROVAL" in creport and "NOT AUTHORIZED" in creport, "حالة ناقصة")  # §23

    # ---------- خلاصة معايير القبول (§20 — 25 بنداً) ----------
    section("خلاصة معايير القبول (§20)")  # عنوان
    def doc(rel: str) -> str:  # مساعد قراءة
        return read(rel) or ""  # المحتوى
    section_green = (  # تجميع شروط §22 لـ AC-23
        not any(m in modules_src_all.lower() for m in forbidden_markers)  # لا تنفيذ محظور
        and not any(t in pyproject for t in new_tools)  # لا أدوات جديدة
        and backend_py_count == 84  # لا ملفات جديدة
        and module_py_count == 45  # لا تعديل مصدر
        and mig_files == ["0001_initial.py"]  # ترحيل وحيد
        and test_count == 22  # الاختبارات كما هي
        and domain_pure  # المجال نقي
        and not any((ROOT / p).exists() for p in frozen_absent)  # لا بنية جديدة
    )  # نهاية التجميع
    ac = {  # خريطة البنود الخمسة والعشرين (§20)
        "AC-01 وثائق المعمارية السابقة مجردة": "17 مرحلة" in doc("docs/architecture/backend-integration/architecture-reconciliation-report.md"),  # BIR-002
        "AC-02 القرارات المتعارضة محددة": "التعارضات والفروقات المحددة" in doc("docs/architecture/backend-integration/architecture-reconciliation-report.md"),  # BIR-002
        "AC-03 ملكية الوحدات موثقة": "الوحدة العشرة" in doc("docs/architecture/backend-integration/backend-module-inventory.md"),  # BIR-003
        "AC-04 حدود DDD موفقة": "السبعة ممثلة فعلياً" in doc("docs/architecture/backend-integration/ddd-integration-report.md"),  # BIR-004
        "AC-05 اعتماديات Clean Architecture موثقة": "قواعد الاعتمادية الثماني" in doc("docs/architecture/backend-integration/backend-integration-architecture.md"),  # BIR-001
        "AC-06 عقود التطبيق والمجال متسقة": "HTTP REQUEST" in doc("docs/architecture/backend-integration/application-integration-specification.md"),  # BIR-005
        "AC-07 مكونات الاستمرارية متوافقة": "قواعد التكامل التسع" in doc("docs/architecture/backend-integration/persistence-integration-report.md"),  # BIR-006
        "AC-08 مسؤوليات المستودع وMapper متسقة": "MW-001..020" in doc("docs/architecture/backend-integration/persistence-integration-report.md") and "REP-001..010" in doc("docs/architecture/backend-integration/persistence-integration-report.md"),  # BIR-006
        "AC-09 مسؤوليات المعاملة وUoW متسقة": "REP-010" in doc("docs/architecture/backend-integration/transaction-integration-report.md") and "مزدوجة" in doc("docs/architecture/backend-integration/transaction-integration-report.md"),  # BIR-007
        "AC-10 معمارية عقود API موثقة": "الثلاثة عشر" in doc("docs/architecture/backend-integration/api-integration-specification.md"),  # BIR-008
        "AC-11 قواعد اتصال الواجهة-الباك إند معرفة": "قواعد التكامل السبع" in doc("docs/architecture/backend-integration/frontend-backend-integration-specification.md"),  # BIR-009
        "AC-12 حدود تكامل IAM موثقة": "المصادقة تحدد الفاعل" in doc("docs/architecture/backend-integration/iam-integration-readiness-report.md"),  # BIR-010
        "AC-13 متطلبات المعالجة الخلفية مقيمة": "لا وسيط رسائل ولا تنفيذ Outbox" in doc("docs/architecture/backend-integration/background-processing-specification.md"),  # BIR-011
        "AC-14 متطلبات التهيئة موفقة": "القواعد الخمس" in doc("docs/architecture/backend-integration/configuration-integration-specification.md"),  # BIR-012
        "AC-15 متطلبات المراقبة متكاملة": "تنقح قبل التسجيل" in doc("docs/architecture/backend-integration/observability-integration-specification.md"),  # BIR-013
        "AC-16 اتفاقيات معالجة الأخطاء معرفة": "الفئات التسع" in doc("docs/architecture/backend-integration/error-handling-standard.md"),  # BIR-014
        "AC-17 متطلبات الأمن قابلة للتتبع": "بوابات الجودة السبع" in doc("docs/architecture/backend-integration/backend-quality-standards.md"),  # BIR-015
        "AC-18 متطلبات الاختبار قابلة للتتبع": "متطلبات الاختبار التسع" in doc("docs/architecture/backend-integration/testing-integration-matrix.md"),  # BIR-016
        "AC-19 بنية المستودع مراجعة": "لا أمر بإنشاء كل مجلد" in doc("docs/architecture/backend-integration/repository-structure-review.md"),  # BIR-018
        "AC-20 التعارضات حلّت أو سُجلت": "صفر تعارض غير معالج" in doc("docs/architecture/backend-integration/architecture-reconciliation-report.md"),  # BIR-002
        "AC-21 القرارات مراجعة وحالاتها مسجلة": all(f"ADR-108-{n:03d}" in register for n in range(1, 17)),  # BIR-019
        "AC-22 فجوات الجاهزية موثقة": "فجوات الجاهزية المسجلة" in doc("docs/architecture/backend-integration/backend-readiness-assessment.md") and "unresolved engineering gap" in doc("docs/architecture/backend-integration/architecture-traceability-matrix.md"),  # BIR-020+BIR-017
        "AC-23 لا تنفيذ أو تغيير بنية غير مصرح": section_green,  # §22 مثبت
        "AC-24 تقرير الجاهزية الختامي مراجع": "AC-24" in doc("docs/architecture/backend-integration/backend-readiness-assessment.md") and vreport is not None and "PENDING APPROVAL" in vreport,  # BIR-020+VR
        "AC-25 اعتماد المرحلة رسمياً مسجل": "AC-25" in doc("docs/architecture/backend-integration/backend-readiness-assessment.md") and creport is not None and "PENDING APPROVAL" in creport,  # معلق ببوابة §23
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
    print("✅ خرجات المرحلة 10.8 مكتملة ومتسقة — الحالة: SPECIFICATION PENDING APPROVAL (بانتظار اعتماد تكامل وجاهزية أساس الباك إند)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
