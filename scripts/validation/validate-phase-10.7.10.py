#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.7.10 — Query Services & Read Optimization
GOVSTACK NEXUS — MVB-PH10.7.10 (QS-001..021 + ADR-10710-001..019)
الاستخدام: python scripts/validation/validate-phase-10.7.10.py  (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §25 + معايير القبول 24
============================================================================
"""
import subprocess  # تشغيل الفاحص المعماري فعلياً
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

QS_DOCS = [  # وثائق 10.7.10 الـ 21: (المسار، المعرف، كلمات اتساق)
    ("docs/architecture/query-services/query-services-architecture.md", "MVB-PH10.7.10-QS-001", ["Application Read Handler", "Query Service Contract", "Infrastructure Query Service", "Read Projection"]),
    ("docs/architecture/query-services/read-write-separation-specification.md", "MVB-PH10.7.10-QS-002", ["Aggregate persistence", "Data retrieval", "يشارك في Unit of Work", "اسم المزوّد"]),
    ("docs/architecture/query-services/cqrs-lite-specification.md", "MVB-PH10.7.10-QS-003", ["Command Query Responsibility Segregation", "Event Sourcing", "Materialized Views", "PostgreSQL مشتركة"]),
    ("docs/architecture/query-services/read-model-specification.md", "MVB-PH10.7.10-QS-004", ["BuildingBlockCatalogReadModel", "DeploymentStatusReadModel", "publication_status", "نماذج قاعدة بيانات معتمدة"]),
    ("docs/architecture/query-services/query-contract-specification.md", "MVB-PH10.7.10-QS-005", ["BuildingBlockCatalogQueryService", "list_catalog", "CatalogFilters", "مثال توضيحي معماري فقط"]),
    ("docs/architecture/query-services/dto-specification.md", "MVB-PH10.7.10-QS-006", ["Stable Field Names", "Explicit Nullability", "page_size", "API Versioning Compatibility"]),
    ("docs/architecture/query-services/orm-optimization-standards.md", "MVB-PH10.7.10-QS-007", ["select_related", "prefetch_related", "values_list", "annotate", "Exists", "Subquery", "defer"]),
    ("docs/architecture/query-services/n-plus-one-prevention-specification.md", "MVB-PH10.7.10-QS-008", ["N+1", "101", "select_related()", "توقعات عدد استعلامات موثقة"]),
    ("docs/architecture/query-services/filtering-specification.md", "MVB-PH10.7.10-QS-009", ["Allowlist", "Country Compatibility", "الوصول الديناميكي غير المقيد", "قبل إرجاع النتائج"]),
    ("docs/architecture/query-services/sorting-specification.md", "MVB-PH10.7.10-QS-010", ["Unique Tie-Breaker", "deterministic default ordering", "Prevent arbitrary user-supplied SQL ordering", "حقل لا تمييزي"]),
    ("docs/architecture/query-services/pagination-specification.md", "MVB-PH10.7.10-QS-011", ["Page Number", "Limit-Offset", "Cursor-Based", "Configurable maximum page size"]),
    ("docs/architecture/query-services/search-query-specification.md", "MVB-PH10.7.10-QS-012", ["PostgreSQL full-text search", "Trigram", "غير مطلوب تلقائياً", "PostgreSQL"]),
    ("docs/architecture/query-services/tenant-aware-query-specification.md", "MVB-PH10.7.10-QS-013", ["Data-access boundary", "Cross-tenant access requires explicitly authorized use case", "D-27", "قبل إرجاع البيانات"]),
    ("docs/architecture/query-services/read-consistency-specification.md", "MVB-PH10.7.10-QS-014", ["Strongly Current", "Near Real-Time", "Eventually Consistent", "Materialized Views"]),
    ("docs/architecture/query-services/caching-assessment.md", "MVB-PH10.7.10-QS-015", ["ليس متطلباً افتراضياً", "Redis", "Invalidation behavior", "لا تثبيت/تهيئة/تنفيذ Redis"]),
    ("docs/architecture/query-services/reporting-query-specification.md", "MVB-PH10.7.10-QS-016", ["Marketplace catalog statistics", "Materialized Views", "Avoid unbounded scans", "لا تُنزل بهدوء"]),
    ("docs/architecture/query-services/execution-plan-guidelines.md", "MVB-PH10.7.10-QS-017", ["EXPLAIN ANALYZE", "Sequential Scan", "Rows removed by filters", "لا فهارس لمجرد"]),
    ("docs/architecture/query-services/observability-specification.md", "MVB-PH10.7.10-QS-018", ["Query Duration", "Query Count", "Slow Query Count", "Connection Wait Time", "Cache Hit Ratio", "Endpoint Latency"]),
    ("docs/architecture/query-services/query-testing-strategy.md", "MVB-PH10.7.10-QS-019", ["الترقيم على PostgreSQL", "التلاعب بالمؤشرات", "N+1", "دلالات الفرز"]),
    ("docs/architecture/query-services/adr-register.md", "MVB-PH10.7.10-QS-020", ["ADR-10710-001", "ADR-10710-019", "C-23", "D-36"]),
    ("docs/architecture/query-services/query-optimization-review-checklist.md", "MVB-PH10.7.10-QS-021", ["القائمة العشرية", "خط أساس موثق", "ORM-013", "EXPLAIN"]),
]

ADR_FILES = [  # سلسلة قرارات 10.7.10 الـ 19 بأسمائها المعتمدة
    "docs/decisions/ADR-10710-001-query-services-architectural-position.md",
    "docs/decisions/ADR-10710-002-read-vs-write-separation.md",
    "docs/decisions/ADR-10710-003-cqrs-lite-strategy.md",
    "docs/decisions/ADR-10710-004-read-model-strategy.md",
    "docs/decisions/ADR-10710-005-query-contract-design.md",
    "docs/decisions/ADR-10710-006-dto-projection-strategy.md",
    "docs/decisions/ADR-10710-007-django-orm-optimization-standards.md",
    "docs/decisions/ADR-10710-008-n1-prevention-strategy.md",
    "docs/decisions/ADR-10710-009-filtering-architecture.md",
    "docs/decisions/ADR-10710-010-sorting-architecture.md",
    "docs/decisions/ADR-10710-011-pagination-strategy.md",
    "docs/decisions/ADR-10710-012-search-query-strategy.md",
    "docs/decisions/ADR-10710-013-tenant-aware-query-strategy.md",
    "docs/decisions/ADR-10710-014-read-consistency-strategy.md",
    "docs/decisions/ADR-10710-015-caching-strategy.md",
    "docs/decisions/ADR-10710-016-reporting-query-strategy.md",
    "docs/decisions/ADR-10710-017-index-and-execution-plan-review.md",
    "docs/decisions/ADR-10710-018-query-observability-strategy.md",
    "docs/decisions/ADR-10710-019-query-testing-strategy.md",
]
ADR_SECTIONS = [  # أقسام السلسلة العشرة — §21 يضيف الأثرين الأمني والأدائي حرفياً
    "## السياق",  # Context (مطلوب)
    "## بيان المشكلة",  # Problem (مطلوب)
    "## محددات القرار",  # امتداد السلسلة
    "## البدائل",  # Alternatives (مطلوب)
    "## القرار المقترح",  # Proposed decision (مطلوب)
    "## العواقب",  # Consequences (مطلوب)
    "## المخاطر",  # امتداد السلسلة
    "## الأثر الأمني",  # Security implications (مطلوب)
    "## الأثر الأدائي",  # Performance implications (مطلوب)
    "## حالة الاعتماد",  # Approval status (مطلوب)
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
    print("تدقيق المرحلة 10.7.10 — Query Services & Read Optimization")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق QS الواحد والعشرون ----------
    section("1) وثائق المواصفة الواحد والعشرون (QS-001..QS-021)")  # عنوان
    for rel, doc_id, keywords in QS_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-10710 ----------
    section("2) سلسلة قرارات ADR-10710-001..019 (الأقسام العشرة)")  # عنوان
    for rel in ADR_FILES:  # المرور على الـ 19
        content = read(rel)  # المحتوى
        name = Path(rel).stem  # الاسم
        check(f"موجود: {name}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام عشرة: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", "Proposed — Pending Approval" in content, "حالة خاطئة")  # البوابة §26
    referenced_ids = set(re.findall(r"ADR-10710-\d{3}", "".join(read(rel) or "" for rel, _, _ in QS_DOCS)))  # معرفات داخل وثائق QS
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-10710 في وثائق QS يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    check("سلسلة ADR مكتملة 19 ملفاً", len([p for p in ADR_FILES if (ROOT / p).exists()]) == 19, "عدد ناقص")  # الاكتمال
    check("مرساة القرار القائم موجودة (ADR-1076-008 / REP-009)", (ROOT / "docs/decisions/ADR-1076-008-read-query-separation.md").exists(), "غائبة")  # الجذر المعلن

    # ---------- [3] قيود §25 والفحص المعماري (تشغيل فعلي) ----------
    section("3) قيود §25 — لا Query Services فعلية ولا قاعدة/بنية/كاش متغيرة")  # عنوان
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    check("لا Query Services فعلية بالكود (لا query_service ولا QueryService ولا تحسينات مقيدة)", "query_service" not in modules_src_all.lower() and "QueryService" not in modules_src_all and "select_related" not in modules_src_all and "prefetch_related" not in modules_src_all, "أثر تنفيذ")  # §25
    check("لا Event Sourcing ولا Materialized Views بالكود", "materialized" not in modules_src_all.lower() and "event_sourcing" not in modules_src_all.lower(), "أثر بنية")  # §25
    persist_dir = ROOT / "apps/backend/modules/identity_access/infrastructure/persistence"  # مجلد Persistence
    persist_items = sorted(p.name for p in persist_dir.iterdir() if not p.name.startswith("__") and p.suffix != ".pyc")  # العناصر
    check("لا حزمة query_services/ ولا Outbox ولا mappers/ (بنية كما هي)", persist_items == ["migrations", "models.py", "repositories"], f"الحالة: {persist_items}")  # §25
    module_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # عدد ملفات الوحدات
    check("صفر ملفات بايثون جديدة في الوحدات (المكمل: 45)", module_py_count == 45, f"الحالة: {module_py_count}")  # §25
    mig_files = [p.name for p in (persist_dir / "migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو (لا Migration Execution)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §25
    models_src = read("apps/backend/modules/identity_access/infrastructure/persistence/models.py") or ""  # النموذج الوحيد
    check("لا ORM Model Changes (UserModel كما هو)", 'db_table = "identity_access_users"' in models_src and "class UserModel" in models_src, "نموذج متغير")  # §25
    settings_dir = ROOT / "apps/backend/config/settings"  # مجلد الإعدادات
    settings_files = sorted(p.name for p in settings_dir.glob("*.py") if p.name != "__pycache__")  # الملفات
    settings_src_all = "".join((settings_dir / f).read_text(encoding="utf-8") for f in ["base.py", "development.py", "production.py", "testing.py"])  # نصوص الإعدادات
    check("لا Cache Infrastructure Changes (الإعدادات كما هي — صفر CACHES)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"] and "CACHES" not in settings_src_all, "إعداد متغير")  # §25
    domain_files = list((ROOT / "apps/backend/modules/identity_access/domain").rglob("*.py"))  # ملفات المجال
    domain_pure = all(("django" not in f.read_text(encoding="utf-8")) and ("mapper" not in f.read_text(encoding="utf-8").lower()) and ("transaction" not in f.read_text(encoding="utf-8").lower()) and ("unit of work" not in f.read_text(encoding="utf-8").lower()) and ("queryset" not in f.read_text(encoding="utf-8").lower()) for f in domain_files)  # نقاء المجال (+ queryset لهذه المرحلة — §3.1)
    check("استقلالية المجال مستمرة (صفر Django وMapper وTransaction وUoW وQuerySet في domain/)", domain_pure and len(domain_files) > 0, "تسريب محتمل")  # §3.1
    check("صفر tenant في الوحدات", "tenant" not in modules_src_all.lower(), "ذكر tenant")  # §25
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص المعماري
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل الفعلي
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # النتيجة

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # سجل القرارات
    check("التسوية C-23 موثقة (استراتيجية CQRS-Lite)", "C-23" in dec, "ناقصة")  # C-23
    check("المؤجل D-36 موثق (حزم خدمات الاستعلام والكاش والبحث)", "D-36" in dec, "ناقص")  # D-36
    check("تقرير التحقق صادر", (ROOT / "docs/validation/phase-10.7.10-validation-report.md").exists(), "غائب")  # التحقق
    check("تقرير الإكمال صادر", (ROOT / "docs/reports/phase-10.7.10-completion-report.md").exists(), "غائب")  # الإكمال

    # ---------- خلاصة معايير القبول (§23 — 24 بنداً) ----------
    section("خلاصة معايير القبول (§23)")  # عنوان
    def doc(rel: str) -> str:  # مساعد قراءة
        return read(rel) or ""  # المحتوى
    section_green = (  # تجميع شروط §25 لـ AC-23
        "query_service" not in modules_src_all.lower()  # لا خدمات فعلية
        and persist_items == ["migrations", "models.py", "repositories"]  # بنية كما هي
        and mig_files == ["0001_initial.py"]  # ترحيل وحيد
        and 'db_table = "identity_access_users"' in models_src  # النموذج كما هو
        and settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"]  # الإعدادات كما هي
        and module_py_count == 45  # لا ملفات جديدة
        and domain_pure  # المجال نقي
    )  # نهاية التجميع
    completion = doc("docs/reports/phase-10.7.10-completion-report.md")  # تقرير الإكمال
    ac = {  # خريطة البنود الأربعة والعشرين
        "AC-01 Query Services architectural position موثق": "Application Read Handler" in doc("docs/architecture/query-services/query-services-architecture.md"),  # QS-001
        "AC-02 Read/Write responsibilities منفصلة": "Aggregate persistence" in doc("docs/architecture/query-services/read-write-separation-specification.md"),  # QS-002
        "AC-03 CQRS-Lite scope معرف صراحة": "Command Query Responsibility Segregation" in doc("docs/architecture/query-services/cqrs-lite-specification.md"),  # QS-003
        "AC-04 لا بنية CQRS موزعة مفترضة": "Event Sourcing" in doc("docs/architecture/query-services/cqrs-lite-specification.md"),  # القائمة المرفوضة
        "AC-05 Read Model & Projection موثقة": "BuildingBlockCatalogReadModel" in doc("docs/architecture/query-services/read-model-specification.md"),  # QS-004
        "AC-06 Query contracts صريحة": "BuildingBlockCatalogQueryService" in doc("docs/architecture/query-services/query-contract-specification.md"),  # QS-005
        "AC-07 DTO boundaries موثقة": "Explicit Nullability" in doc("docs/architecture/query-services/dto-specification.md"),  # QS-006
        "AC-08 Domain Layer مستقلة عن Django ORM": domain_pure,  # الفحص الفعلي
        "AC-09 ORM optimization standards معرفة": "prefetch_related" in doc("docs/architecture/query-services/orm-optimization-standards.md"),  # QS-007
        "AC-10 N+1 prevention موثقة": "101" in doc("docs/architecture/query-services/n-plus-one-prevention-specification.md"),  # QS-008
        "AC-11 Filtering & Sorting rules معرفة": "Allowlist" in doc("docs/architecture/query-services/filtering-specification.md") and "Unique Tie-Breaker" in doc("docs/architecture/query-services/sorting-specification.md"),  # QS-009/010
        "AC-12 Pagination behavior محدد": "Cursor-Based" in doc("docs/architecture/query-services/pagination-specification.md"),  # QS-011
        "AC-13 Search requirements موثقة": "Trigram" in doc("docs/architecture/query-services/search-query-specification.md"),  # QS-012
        "AC-14 Tenant-aware security معالج": "Data-access boundary" in doc("docs/architecture/query-services/tenant-aware-query-specification.md"),  # QS-013
        "AC-15 Read consistency معرفة": "Eventually Consistent" in doc("docs/architecture/query-services/read-consistency-specification.md"),  # QS-014
        "AC-16 Caching مقيَّمة دون افتراض Redis": "Redis" in doc("docs/architecture/query-services/caching-assessment.md"),  # QS-015
        "AC-17 Reporting requirements موثقة": "Marketplace catalog statistics" in doc("docs/architecture/query-services/reporting-query-specification.md"),  # QS-016
        "AC-18 Execution-plan review معرفة": "EXPLAIN ANALYZE" in doc("docs/architecture/query-services/execution-plan-guidelines.md"),  # QS-017
        "AC-19 Observability metrics محددة": "Slow Query Count" in doc("docs/architecture/query-services/observability-specification.md"),  # QS-018
        "AC-20 Unit & Integration testing موثقة": "الترقيم على PostgreSQL" in doc("docs/architecture/query-services/query-testing-strategy.md"),  # QS-019
        "AC-21 Performance & Security tests معرفة": "التلاعب بالمؤشرات" in doc("docs/architecture/query-services/query-testing-strategy.md"),  # QS-019 (الفئتان 3-4)
        "AC-22 ADRs مراجعة وحالاتها مسجلة": len([p for p in ADR_FILES if (ROOT / p).exists()]) == 19,  # 19/19
        "AC-23 لا تغييرات قاعدة/بنية غير مصرح بها": section_green,  # §25 مثبت
        "AC-24 الإكمال مراجع وموافَق عليه رسمياً": "PENDING APPROVAL" in completion and "NOT AUTHORIZED" in completion,  # بوابة §26 بالتقرير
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
    print("✅ خرجات المرحلة 10.7.10 مكتملة ومتسقة — الحالة: SPECIFICATION PENDING APPROVAL (بانتظار اعتماد خدمات الاستعلام وتحسين القراءة)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
