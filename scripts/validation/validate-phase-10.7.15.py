#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.7.15 — Persistence Testing & Validation
GOVSTACK NEXUS — MVB-PH10.7.15 (PV-001..025 + ADR-10715-001..025)
الاستخدام: python scripts/validation/validate-phase-10.7.15.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §29 + معايير القبول 28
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
PENDING = "Proposed — Pending Approval (بوابة §30)"  # حالة كل مخرجات المرحلة

PV_DOCS = [  # وثائق 10.7.15 الخمس والعشرون: (المسار، المعرف، كلمات اتساق)
    ("docs/architecture/persistence-testing/persistence-testing-strategy.md", "MVB-PH10.7.15-PV-001", ["الفئات الأربع عشر", "الهرم الرباعي", "يكتمل فقط عندما يثبت سلوكه ضد متطلبات صريحة", "مجالات التثبت الستة عشر"]),
    ("docs/architecture/persistence-testing/test-environment-specification.md", "MVB-PH10.7.15-PV-002", ["قواعد العزل السبع", "لا اختبارات مدمرة ضد الإنتاج أبداً", "الإنتاج مستثنى", "Production Testing NOT AUTHORIZED"]),
    ("docs/architecture/persistence-testing/test-infrastructure-design.md", "MVB-PH10.7.15-PV-003", ["القاعدة الحاكمة", "لا تقدم للاختبارات إلا عندما تعتمد", "Fakes"]),
    ("docs/architecture/persistence-testing/orm-test-specification.md", "MVB-PH10.7.15-PV-004", ["ORM-T01..T07", "آليتان مختلفتان", "أربعة عشر"]),
    ("docs/architecture/persistence-testing/mapping-test-specification.md", "MVB-PH10.7.15-PV-005", ["الرحلة الدائرية", "الاثني عشر", "لا استعلامات قاعدة مخفية"]),
    ("docs/architecture/persistence-testing/repository-contract-tests.md", "MVB-PH10.7.15-PV-006", ["REP-T01..T08", "السلوك الملاحَظ ذاته", "العمليات المحتملة حرفياً"]),
    ("docs/architecture/persistence-testing/unit-of-work-test-specification.md", "MVB-PH10.7.15-PV-007", ["الأحدى عشر", "ملتزمة-جزئياً", "الآثار الخارجية لا تفترض"]),
    ("docs/architecture/persistence-testing/transaction-test-specification.md", "MVB-PH10.7.15-PV-008", ["Read Committed", "Repeatable Read", "Serializable", "SQLite", "on_commit"]),
    ("docs/architecture/persistence-testing/migration-test-specification.md", "MVB-PH10.7.15-PV-009", ["MIG-T01..T07", "دلالياً", "أبداً"]),
    ("docs/architecture/persistence-testing/query-testing-specification.md", "MVB-PH10.7.15-PV-010", ["django_assert_num_queries", "الأحدى عشر", "select_related", "قبل الترقيم"]),
    ("docs/architecture/persistence-testing/data-integrity-test-specification.md", "MVB-PH10.7.15-PV-011", ["INT-T01..T07", "الضمانة النهائية", "بالتزامن"]),
    ("docs/architecture/persistence-testing/concurrency-test-specification.md", "MVB-PH10.7.15-PV-012", ["TransactionTestCase", "العشرة", "التفاؤلي", "التشاؤمي"]),
    ("docs/architecture/persistence-testing/external-adapter-test-specification.md", "MVB-PH10.7.15-PV-013", ["الثلاثي عشر", "الفئات الأربع", "اختبار محاكاة"]),
    ("docs/architecture/persistence-testing/storage-test-specification.md", "MVB-PH10.7.15-PV-014", ["الأربعة عشر", "السبعة", "يتيمة", "امتداده"]),
    ("docs/architecture/persistence-testing/cache-test-specification.md", "MVB-PH10.7.15-PV-015", ["الأحدى عشر", "stampede", "سياسة الأمن", "Fallback"]),
    ("docs/architecture/persistence-testing/tenant-isolation-test-specification.md", "MVB-PH10.7.15-PV-016", ["TEN-T01..T07", "إلزامية", "خاصية أمنية حرجة"]),
    ("docs/architecture/persistence-testing/security-regression-test-suite.md", "MVB-PH10.7.15-PV-017", ["الاثني عشر", "STRIDE", "حقن SQL"]),
    ("docs/architecture/persistence-testing/performance-test-plan.md", "MVB-PH10.7.15-PV-018", ["الأحدى عشر", "NFRs", "مختلقة", "أساس خطي"]),
    ("docs/architecture/persistence-testing/architecture-test-suite.md", "MVB-PH10.7.15-PV-019", ["QuerySet", "SDK", "الستة", "الخمسة"]),
    ("docs/architecture/persistence-testing/test-data-management-plan.md", "MVB-PH10.7.15-PV-020", ["السبع", "حتمية", "سرية", "محاكاة بيانات حساسة"]),
    ("docs/architecture/persistence-testing/ci-testing-pipeline-specification.md", "MVB-PH10.7.15-PV-021", ["CODE CHANGE", "REVIEW & APPROVAL", "flaky", "الأسرار"]),
    ("docs/architecture/persistence-testing/test-reporting-specification.md", "MVB-PH10.7.15-PV-022", ["G10", "الخمسة عشر", "لا اختراعاً"]),
    ("docs/architecture/persistence-testing/defect-management-specification.md", "MVB-PH10.7.15-PV-023", ["الثمانية", "الأحدى عشر", "لا يحذف"]),
    ("docs/architecture/persistence-testing/adr-register.md", "MVB-PH10.7.15-PV-024", ["ADR-10715-001", "ADR-10715-025", "C-28", "D-41", "الثمانية"]),
    ("docs/architecture/persistence-testing/validation-report.md", "MVB-PH10.7.15-PV-025", ["Test Execution: NOT STARTED", "السبع", "Architecture Validation", "Governance Validation", "حصراً"]),
]

ADR_MAPPING = {  # خريطة القرار → الوثيقة التفصيلية (من السلسلة المعتمدة أعلاه)
    1: "persistence-testing-strategy.md", 2: "test-environment-specification.md", 3: "test-infrastructure-design.md", 4: "test-infrastructure-design.md",
    5: "test-environment-specification.md", 6: "orm-test-specification.md", 7: "mapping-test-specification.md", 8: "repository-contract-tests.md",
    9: "unit-of-work-test-specification.md", 10: "transaction-test-specification.md", 11: "migration-test-specification.md", 12: "query-testing-specification.md",
    13: "data-integrity-test-specification.md", 14: "concurrency-test-specification.md", 15: "external-adapter-test-specification.md", 16: "storage-test-specification.md",
    17: "cache-test-specification.md", 18: "tenant-isolation-test-specification.md", 19: "security-regression-test-suite.md", 20: "performance-test-plan.md",
    21: "architecture-test-suite.md", 22: "test-data-management-plan.md", 23: "ci-testing-pipeline-specification.md", 24: "test-reporting-specification.md",
    25: "defect-management-specification.md",
}

ADR_SECTIONS = [  # أقسام §25 الثمانية المطلوبة + امتدادات السلسلة (محددات القرار · المخاطر) — الأثر الأمني يُستبدل بالأثر على الاختبار هذه المرحلة
    "## السياق",  # Context (مطلوب)
    "## بيان المشكلة",  # Problem (مطلوب)
    "## محددات القرار",  # امتداد السلسلة
    "## البدائل",  # Alternatives (مطلوب)
    "## القرار المقترح",  # Proposed Decision (مطلوب)
    "## العواقب",  # Consequences (مطلوب)
    "## المخاطر",  # امتداد السلسلة
    "## الأثر على الاختبار",  # Testing Impact (مطلوب — §25 لهذه المرحلة)
    "## الأثر التشغيلي",  # Operational Impact (مطلوب)
    "## حالة الاعتماد",  # Approval Status (مطلوب)
]

TEST_FILES = [  # ملفات الاختبار الخمسة المجمدة (§29 — لا تعديل)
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
    print("تدقيق المرحلة 10.7.15 — Persistence Testing & Validation Engineering")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق PV الخمس والعشرون ----------
    section("1) وثائق المواصفة الخمس والعشرون (PV-001..PV-025)")  # عنوان
    for rel, doc_id, keywords in PV_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"معرف الوثيقة صحيح: {doc_id}", doc_id in content, "معرف غائب")  # المعرف
        check(f"حالة معلقة: {doc_id}", PENDING in content, "حالة خاطئة")  # البوابة §30
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-10715 ----------
    section("2) سلسلة قرارات ADR-10715-001..025 (الأقسام العشرة)")  # عنوان
    for num in range(1, 26):  # 25 قراراً
        matches = list((ROOT / "docs/decisions").glob(f"ADR-10715-{num:03d}-*.md"))  # الملف بالرقم
        check(f"موجود: ADR-10715-{num:03d}", len(matches) == 1, f"الحالة: {len(matches)} ملف")  # الوجود الفريد
        if not matches:  # بلا ملف
            continue  # التالي
        content = matches[0].read_text(encoding="utf-8")  # المحتوى
        name = matches[0].stem  # الاسم
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام عشرة: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", PENDING in content, "حالة خاطئة")  # البوابة §30
        check(f"الوثيقة التفصيلية: {name}", f"persistence-testing/{ADR_MAPPING[num]}" in content, "رابط ناقص")  # الربط بPV
        check(f"الأثر على الاختبار حرفياً: {name}", "Testing Impact" in content, "قسم §25 غائب")  # حرفية §25
    referenced_ids = set(re.findall(r"ADR-10715-\d{3}", "".join(read(rel) or "" for rel, _, _ in PV_DOCS)))  # معرفات داخل وثائق PV
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-10715 في وثائق PV يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    register = read("docs/architecture/persistence-testing/adr-register.md") or ""  # سجل القرارات
    check("سجل PV-024 يغطي القرارات الخمسة والعشرين", all(f"ADR-10715-{n:03d}" in register for n in range(1, 26)), "سجل ناقص")  # الاكتمال
    check("C-28 وD-41 موثقان بسجل القرارات", "C-28" in (read("docs/architecture/repository/repository-decisions.md") or "") and "D-41" in (read("docs/architecture/repository/repository-decisions.md") or ""), "ناقص")  # التسويات

    # ---------- [3] قيود §29 — لا تنفيذ نشط ولا بنية اختبار ولا تعديل مصدر ----------
    section("3) قيود §29 — الحظر الثلاثة عشر (تصميم حصراً)")  # عنوان
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    infra_markers = ["docker", "testcontainers", "locust", "hypothesis", "factory_boy", "zap", "pentest", "penetration", "pg_ctl", "initdb"]  # آثار بنية اختبار/أدوات ممنوعة
    check("لا آثار بنية اختبار أو أدوات ممنوعة بالكود", not any(m in modules_src_all.lower() for m in infra_markers), "أثر ممنوع")  # §29
    prod_markers = ["postgresql://", "postgres://", "ALTER TABLE", "CREATE TABLE", "INSERT INTO", "DROP TABLE", "AKIA", "PRIVATE KEY"]  # سلاسل قاعدة إنتاج/اعتماديات
    check("صفر سلاسل قاعدة-إنتاج أو اعتماديات بالوحدات", not any(m in modules_src_all for m in prod_markers), "سلسلة ممنوعة")  # §29
    pyproject = read("apps/backend/pyproject.toml") or ""  # الاعتماديات
    new_tools = ["testcontainers", "locust", "hypothesis", "factory_boy", "coverage", "Faker", "bandit", "safety", "semgrep", "snyk"]  # أدوات ممنوعة الاعتماد
    check("لا أدوات اختبار جديدة مثبتة (pyproject كما هو)", not any(t in pyproject for t in new_tools), "أداة مثبتة")  # §22/§29
    check("إعدادات pytest كما هي (testing · pythonpath · testpaths)", 'DJANGO_SETTINGS_MODULE = "config.settings.testing"' in pyproject and 'pythonpath = ["."]' in pyproject and 'testpaths = ["tests"]' in pyproject, "إعداد متغير")  # التجميد
    dev_block = pyproject.split("dev = [", 1)[1].split("]", 1)[0] if "dev = [" in pyproject else ""  # كتلة أدوات التطوير
    dev_packages = [l for l in dev_block.splitlines() if l.strip().startswith('"')]  # بنود الاعتماديات
    check("أدوات التطوير الثلاث كما هي (pytest · pytest-django · ruff)", all(t in dev_block for t in ["pytest>=8.3,<9", "pytest-django>=4.9,<5", "ruff>=0.8,<1"]) and len(dev_packages) == 3, "اعتمادية جديدة")  # §22
    compose_rel = sorted(str(p.relative_to(ROOT)) for p in ROOT.rglob("docker-compose*.yml"))  # ملفات التجميع
    compose_src = read("infrastructure/docker/docker-compose.yml") or ""  # الملف المعتمد مسبقاً (REP-009)
    check("docker-compose كما هو (الملف الوحيد المعتمد مسبقاً بلا تعديل)", compose_rel == ["infrastructure/docker/docker-compose.yml"] and "govstack-nexus-dev" in compose_src and "postgres:16-alpine" in compose_src, f"الحالة: {compose_rel}")  # §29 — لا بنية جديدة
    persist_dir = ROOT / "apps/backend/modules/identity_access/infrastructure/persistence"  # مجلد Persistence
    persist_items = sorted(p.name for p in persist_dir.iterdir() if not p.name.startswith("__") and p.suffix != ".pyc")  # العناصر
    check("بنية persistence كما هي (لا تعديل مصدر)", persist_items == ["migrations", "models.py", "repositories"], f"الحالة: {persist_items}")  # §29
    module_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # عدد ملفات الوحدات
    check("صفر تعديل كود مصدر (45 ملفاً كما هي)", module_py_count == 45, f"الحالة: {module_py_count}")  # §29
    mig_files = [p.name for p in (persist_dir / "migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو (لا ترحيلات جديدة)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §29
    models_src = read("apps/backend/modules/identity_access/infrastructure/persistence/models.py") or ""  # النموذج
    check("النموذج كما هو (لا تغيير مخطط)", 'db_table = "identity_access_users"' in models_src and "UUIDField" in models_src, "نموذج متغير")  # §29
    settings_dir = ROOT / "apps/backend/config/settings"  # الإعدادات
    settings_files = sorted(p.name for p in settings_dir.glob("*.py") if p.name != "__pycache__")  # الملفات
    settings_src_all = "".join((settings_dir / f).read_text(encoding="utf-8") for f in ["base.py", "development.py", "production.py", "testing.py"])  # النصوص
    check("الإعدادات كما هي (لا بنية اختبار ولا اعتماديات)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"] and "AWS_" not in settings_src_all and "SECURE_HSTS" in settings_src_all, "إعداد متغير")  # §29
    testing_src = read("apps/backend/config/settings/testing.py") or ""  # بيئة الاختبار المجمدة
    check("testing.py كما هو (SQLite بالذاكرة · MD5 · EAGER · لا وسيط)", ":memory:" in testing_src and "MD5PasswordHasher" in testing_src and "TASK_ALWAYS_EAGER" in testing_src and "sqlite" in testing_src.lower() and "ALLOWED_HOSTS" in testing_src, "بيئة متغيرة")  # التجميد
    test_files_present = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/backend/tests").rglob("*.py") if p.name != "__init__.py")  # ملفات الاختبار
    check("ملفات الاختبار الخمسة كما هي (لا اختبارات جديدة)", test_files_present == sorted(TEST_FILES), f"الحالة: {len(test_files_present)} ملف")  # §29
    test_count = sum((ROOT / rel).read_text(encoding="utf-8").count("def test_") for rel in TEST_FILES if (ROOT / rel).exists())  # عدد الدوال
    check("22 اختباراً كما هي (لا إضافة ولا حذف)", test_count == 22, f"الحالة: {test_count}")  # §29
    raw_sql_absent = ".raw(" not in modules_src_all and "RawSQL" not in modules_src_all  # معلمية ORM حصراً
    check("raw SQL بالوحدات صفر (معلمية ORM حصراً)", raw_sql_absent, "أثر SQL خام")  # ISA-005 مستمرة
    domain_files = list((ROOT / "apps/backend/modules/identity_access/domain").rglob("*.py"))  # ملفات المجال
    domain_pure = all(("django" not in f.read_text(encoding="utf-8")) and ("mapper" not in f.read_text(encoding="utf-8").lower()) and ("transaction" not in f.read_text(encoding="utf-8").lower()) and ("unit of work" not in f.read_text(encoding="utf-8").lower()) and ("queryset" not in f.read_text(encoding="utf-8").lower()) for f in domain_files)  # نقاء المجال
    check("استقلالية المجال مستمرة (صفر Django وMapper وTransaction وUoW وQuerySet في domain/)", domain_pure and len(domain_files) > 0, "تسريب محتمل")  # حدود §19
    check("صفر tenant في الوحدات", "tenant" not in modules_src_all.lower(), "ذكر tenant")  # §29
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص المعماري
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل الفعلي
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # النتيجة
    pytest_run = subprocess.run([sys.executable, "-m", "pytest", "--tb=short", "-q"], capture_output=True, text=True, cwd=ROOT / "apps/backend")  # التشغيل الحي
    check("حزمة الاختبار المجمدة تمر حياً (22 passed)", pytest_run.returncode == 0 and "22 passed" in pytest_run.stdout, pytest_run.stdout[-160:] or pytest_run.stderr[-160:])  # §29

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    vreport = read("docs/validation/phase-10.7.15-validation-report.md")  # تقرير التحقق
    creport = read("docs/reports/phase-10.7.15-completion-report.md")  # تقرير الإكمال
    check("تقرير التحقق صادر (MVB-PH10.7.15-VR)", vreport is not None, "غائب")  # التحقق
    check("تقرير الإكمال صادر (MVB-PH10.7.15-CR)", creport is not None, "غائب")  # الإكمال
    check("التقارير تحمل حالة البوابة (PENDING APPROVAL + NOT AUTHORIZED)", vreport is not None and creport is not None and "PENDING APPROVAL" in vreport and "NOT AUTHORIZED" in vreport and "PENDING APPROVAL" in creport and "NOT AUTHORIZED" in creport, "حالة ناقصة")  # §30

    # ---------- خلاصة معايير القبول (§27 — 28 بنداً) ----------
    section("خلاصة معايير القبول (§27)")  # عنوان
    def doc(rel: str) -> str:  # مساعد قراءة
        return read(rel) or ""  # المحتوى
    section_green = (  # تجميع شروط §29 لـ AC-26
        not any(m in modules_src_all.lower() for m in infra_markers)  # لا بنية اختبار
        and not any(t in pyproject for t in new_tools)  # لا أدوات جديدة
        and compose_rel == ["infrastructure/docker/docker-compose.yml"]  # compose كما هو (لا بنية جديدة)
        and module_py_count == 45  # لا تعديل مصدر
        and persist_items == ["migrations", "models.py", "repositories"]  # بنية كما هي
        and mig_files == ["0001_initial.py"]  # ترحيل وحيد
        and settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"]  # الإعدادات كما هي
        and test_count == 22  # الاختبارات كما هي
        and domain_pure  # المجال نقي
    )  # نهاية التجميع
    ac = {  # خريطة البنود الثمانية والعشرين (AC-NN ↔ PV-NN + البنود الحاكمة)
        "AC-01 فئات الاختبار الأربع عشر موثقة": "الفئات الأربع عشر" in doc("docs/architecture/persistence-testing/persistence-testing-strategy.md"),  # PV-001
        "AC-02 بيئات الاختبار وعزلها موثقة": "قواعد العزل السبع" in doc("docs/architecture/persistence-testing/test-environment-specification.md"),  # PV-002
        "AC-03 بنية الاختبار وقاعدتها موثقة": "لا تقدم للاختبارات إلا عندما تعتمد" in doc("docs/architecture/persistence-testing/test-infrastructure-design.md"),  # PV-003
        "AC-04 اختبارات ORM معرفة": "ORM-T01..T07" in doc("docs/architecture/persistence-testing/orm-test-specification.md"),  # PV-004
        "AC-05 اختبارات الرسم معرفة": "الرحلة الدائرية" in doc("docs/architecture/persistence-testing/mapping-test-specification.md"),  # PV-005
        "AC-06 اختبارات عقود المستودعات معرفة": "REP-T01..T08" in doc("docs/architecture/persistence-testing/repository-contract-tests.md"),  # PV-006
        "AC-07 اختبارات وحدة العمل معرفة": "ملتزمة-جزئياً" in doc("docs/architecture/persistence-testing/unit-of-work-test-specification.md"),  # PV-007
        "AC-08 اختبارات المعاملات معرفة": "Read Committed" in doc("docs/architecture/persistence-testing/transaction-test-specification.md"),  # PV-008
        "AC-09 اختبارات الترحيلات معرفة": "MIG-T01..T07" in doc("docs/architecture/persistence-testing/migration-test-specification.md"),  # PV-009
        "AC-10 اختبارات الاستعلامات معرفة": "django_assert_num_queries" in doc("docs/architecture/persistence-testing/query-testing-specification.md"),  # PV-010
        "AC-11 اختبارات سلامة البيانات معرفة": "INT-T01..T07" in doc("docs/architecture/persistence-testing/data-integrity-test-specification.md"),  # PV-011
        "AC-12 اختبارات التزامن معرفة": "TransactionTestCase" in doc("docs/architecture/persistence-testing/concurrency-test-specification.md"),  # PV-012
        "AC-13 اختبارات عقود المحولات معرفة": "الثلاثي عشر" in doc("docs/architecture/persistence-testing/external-adapter-test-specification.md"),  # PV-013
        "AC-14 اختبارات التخزين الكائني معرفة": "الأربعة عشر" in doc("docs/architecture/persistence-testing/storage-test-specification.md"),  # PV-014
        "AC-15 اختبارات التخزين المؤقت معرفة": "stampede" in doc("docs/architecture/persistence-testing/cache-test-specification.md"),  # PV-015
        "AC-16 اختبارات عزل المستأجرين معرفة": "TEN-T01..T07" in doc("docs/architecture/persistence-testing/tenant-isolation-test-specification.md"),  # PV-016
        "AC-17 اختبارات الانحدار الأمني معرفة": "STRIDE" in doc("docs/architecture/persistence-testing/security-regression-test-suite.md"),  # PV-017
        "AC-18 متطلبات اختبار الأداء موثقة": "NFRs" in doc("docs/architecture/persistence-testing/performance-test-plan.md"),  # PV-018
        "AC-19 اختبارات حدود المعمارية معرفة": "QuerySet" in doc("docs/architecture/persistence-testing/architecture-test-suite.md"),  # PV-019
        "AC-20 قواعد بيانات الاختبار معرفة": "حتمية" in doc("docs/architecture/persistence-testing/test-data-management-plan.md"),  # PV-020
        "AC-21 متطلبات أتمتة CI موثقة": "CODE CHANGE" in doc("docs/architecture/persistence-testing/ci-testing-pipeline-specification.md"),  # PV-021
        "AC-22 متطلبات تقارير الاختبار موثقة": "الخمسة عشر" in doc("docs/architecture/persistence-testing/test-reporting-specification.md"),  # PV-022
        "AC-23 تصنيف الفشل وإدارة العيوب معرفة": "الثمانية" in doc("docs/architecture/persistence-testing/defect-management-specification.md"),  # PV-023
        "AC-24 بوابات الجودة المطلوبة موثقة": "G10" in doc("docs/architecture/persistence-testing/test-reporting-specification.md"),  # PV-022
        "AC-25 القرارات مراجعة وحالاتها مسجلة": all(f"ADR-10715-{n:03d}" in register for n in range(1, 26)),  # PV-024
        "AC-26 لا اختبار إنتاج أو تغييرات بنية غير مصرح": section_green,  # §29 مثبت
        "AC-27 أدلة التثبت مراجعة": vreport is not None and creport is not None and "PENDING APPROVAL" in vreport and "NOT AUTHORIZED" in creport,  # التقارير
        "AC-28 اعتماد إكمال المرحلة رسمياً مسجل": "AC-28" in doc("docs/architecture/persistence-testing/validation-report.md") and creport is not None and "PENDING APPROVAL" in creport,  # معلق ببوابة §30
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
    print("✅ خرجات المرحلة 10.7.15 مكتملة ومتسقة — الحالة: SPECIFICATION PENDING APPROVAL (بانتظار اعتماد اختبار وتثبيت الاستمرارية)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
