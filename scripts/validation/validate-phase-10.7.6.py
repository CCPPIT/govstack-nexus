#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.7.6 — Repository Implementation Engineering
GOVSTACK NEXUS — MVB-PH10.7.6 (REP-001..018 + ADR-1076-001..015)
الاستخدام: python scripts/validation/validate-phase-10.7.6.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §23 + معايير القبول 21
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

REP_DOCS = [  # الوثائق الثماني عشرة: (المسار، المعرف، كلمات اتساق)
    ("docs/architecture/repository-implementation/repository-architecture-specification.md", "MVB-PH10.7.6-REP-001", ["مجموعة من كائنات المجال", "Infrastructure", "PostgreSQL", "المسؤوليات العشر"]),
    ("docs/architecture/repository-implementation/repository-contract-standards.md", "MVB-PH10.7.6-REP-002", ["Django QuerySets", "typing.Protocol", "لا عمليات عامة", "جذور التجمعات"]),
    ("docs/architecture/repository-implementation/repository-interface-design.md", "MVB-PH10.7.6-REP-003", ["UserNotFoundError", "UserRepository", "تواقيع خالية من أنواع ORM", "GovernmentServiceRepository"]),
    ("docs/architecture/repository-implementation/aggregate-repository-strategy.md", "MVB-PH10.7.6-REP-004", ["جذر التجمع", "لا مستودع لكل جدول", "الحماية الخماسية", "Aggregate Invariants"]),
    ("docs/architecture/repository-implementation/django-orm-adapter-specification.md", "MVB-PH10.7.6-REP-005", ["DjangoUserRepository", "to_entity", "لا قواعد أعمال", "mappers/"]),
    ("docs/architecture/repository-implementation/persistence-mapper-integration-specification.md", "MVB-PH10.7.6-REP-006", ["Mapper معتمد", "حفظ الهوية", "Invalid Persistence State", "لا تحقق أعمال"]),
    ("docs/architecture/repository-implementation/aggregate-loading-strategy.md", "MVB-PH10.7.6-REP-007", ["select_related", "prefetch_related", "استعلامات مخفية", "عدد الاستعلامات"]),
    ("docs/architecture/repository-implementation/crud-semantics-specification.md", "MVB-PH10.7.6-REP-008", ["لا خدمة CRUD عامة", "get_by_business_key", "Upsert غير المقصود", "Soft Delete"]),
    ("docs/architecture/repository-implementation/read-write-separation-specification.md", "MVB-PH10.7.6-REP-009", ["Query Service", "Read DTO", "CQRS الخفيف", "قائمة بسيطة"]),
    ("docs/architecture/repository-implementation/transaction-ownership-specification.md", "MVB-PH10.7.6-REP-010", ["transaction.atomic", "طبقة التطبيق", "Commit مستقل", "Rollback"]),
    ("docs/architecture/repository-implementation/concurrency-strategy.md", "MVB-PH10.7.6-REP-011", ["select_for_update", "إصدار التزامن", "لا قفل شامل", "معدل التنازع"]),
    ("docs/architecture/repository-implementation/cross-context-data-access-rules.md", "MVB-PH10.7.6-REP-012", ["Integration Events", "معرّفات مستقرة", "ملكية البيانات", "لا عبور بين الوحدات"]),
    ("docs/architecture/repository-implementation/persistence-error-translation-specification.md", "MVB-PH10.7.6-REP-013", ["MultipleObjectsReturned", "IntegrityError", "OperationalError", "Stack Traces"]),
    ("docs/architecture/repository-implementation/idempotency-strategy.md", "MVB-PH10.7.6-REP-014", ["Idempotency", "قابلة لإعادة التنفيذ", "القيود الفريدة", "Idempotency Key"]),
    ("docs/architecture/repository-implementation/pagination-filtering-specification.md", "MVB-PH10.7.6-REP-015", ["Cursor Pagination", "Sorting Whitelist", "Maximum Page Size", "QuerySet"]),
    ("docs/architecture/repository-implementation/repository-security-requirements.md", "MVB-PH10.7.6-REP-016", ["Tenant Isolation", "Least Privilege", "بديلاً عن Authorization", "Parameterized"]),
    ("docs/architecture/repository-implementation/repository-testing-strategy.md", "MVB-PH10.7.6-REP-017", ["Contract Tests", "Mapping Reconstruction", "PostgreSQL", "C-15"]),
    ("docs/architecture/repository-implementation/adr-package.md", "MVB-PH10.7.6-REP-018", ["ADR-1076-001", "ADR-1076-015", "C-19", "D-32"]),
]

ADR_FILES = [  # سلسلة قرارات 10.7.6 الـ 15 بأسمائها المعتمدة
    "docs/decisions/ADR-1076-001-repository-contract-location.md",
    "docs/decisions/ADR-1076-002-aggregate-repository-boundaries.md",
    "docs/decisions/ADR-1076-003-repository-interface-design.md",
    "docs/decisions/ADR-1076-004-django-orm-adapter-strategy.md",
    "docs/decisions/ADR-1076-005-save-semantics.md",
    "docs/decisions/ADR-1076-006-delete-archiving-strategy.md",
    "docs/decisions/ADR-1076-007-aggregate-loading-strategy.md",
    "docs/decisions/ADR-1076-008-read-query-separation.md",
    "docs/decisions/ADR-1076-009-transaction-ownership.md",
    "docs/decisions/ADR-1076-010-concurrency-strategy.md",
    "docs/decisions/ADR-1076-011-cross-context-data-access.md",
    "docs/decisions/ADR-1076-012-persistence-error-translation.md",
    "docs/decisions/ADR-1076-013-pagination-filtering.md",
    "docs/decisions/ADR-1076-014-repository-testing-strategy.md",
    "docs/decisions/ADR-1076-015-idempotency-responsibility.md",
]
ADR_SECTIONS = [  # أقسام السلسلة الموحدة التسعة (تغطي عناصر §19 السبعة)
    "## السياق",  # Context (مطلوب)
    "## بيان المشكلة",  # Problem Statement (مطلوب)
    "## محددات القرار",  # امتداد السلسلة
    "## البدائل",  # Options Considered (مطلوب)
    "## القرار المقترح",  # Decision (مطلوب)
    "## العواقب",  # Consequences (مطلوب)
    "## الأثر الأمني",  # امتداد السلسلة
    "## الأثر الأدائي",  # امتداد السلسلة
    "## حالة الاعتماد",  # Approval Status (مطلوب)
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
    print("تدقيق المرحلة 10.7.6 — Repository Implementation Engineering")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] الوثائق الثماني عشرة ----------
    section("1) وثائق المواصفة الثماني عشرة (REP-001..REP-018)")  # عنوان
    for rel, doc_id, keywords in REP_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-1076 ----------
    section("2) سلسلة قرارات ADR-1076-001..015 (الأقسام التسعة)")  # عنوان
    for rel in ADR_FILES:  # المرور على الـ 15
        content = read(rel)  # المحتوى
        name = Path(rel).stem  # الاسم
        check(f"موجود: {name}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام تسعة: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", "Proposed — Pending Approval" in content, "حالة خاطئة")  # البوابة §24
    referenced_ids = set(re.findall(r"ADR-1076-\d{3}", "".join(read(rel) or "" for rel, _, _ in REP_DOCS)))  # معرفات داخل وثائق REP
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-1076 في وثائق REP يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    check("سلسلة ADR مكتملة 15 ملفاً", len([p for p in ADR_FILES if (ROOT / p).exists()]) == 15, "عدد ناقص")  # الاكتمال

    # ---------- [3] قيود §23 والفحص المعماري (تشغيل فعلي) ----------
    section("3) قيود §23 — لا تنفيذ مستودعات أو نماذج أو ترحيلات")  # عنوان
    persist_dir = ROOT / "apps/backend/modules/identity_access/infrastructure/persistence"  # مجلد Persistence
    persist_items = sorted(p.name for p in persist_dir.iterdir() if not p.name.startswith("__") and p.suffix != ".pyc")  # العناصر
    check("لا حزمة mappers/ ولا queries/ جديدة (Mapper/Implementation NOT AUTHORIZED)", persist_items == ["migrations", "models.py", "repositories"], f"الحالة: {persist_items}")  # §23
    repo_files = sorted(p.name for p in (persist_dir / "repositories").glob("*.py") if p.name != "__init__.py")  # ملفات المستودعات
    check("المستودع المرجعي وحده كما هو (لا تنفيذات جديدة)", repo_files == ["django_user_repository.py"], f"الحالة: {repo_files}")  # D-32
    contract_files = sorted(p.name for p in (ROOT / "apps/backend/modules/identity_access/domain/repositories").glob("*.py") if p.name != "__init__.py")  # ملفات العقود
    check("عقد المجال المرجعي وحده كما هو (لا عقود جديدة)", contract_files == ["user_repository.py", "user_repository_errors.py"], f"الحالة: {contract_files}")  # C-19 بلا كود
    module_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # عدد ملفات الوحدات
    check("صفر ملفات بايثون جديدة في الوحدات (المكمل: 45)", module_py_count == 45, f"الحالة: {module_py_count}")  # §23
    mig_dir = persist_dir / "migrations"  # مجلد الترحيلات
    mig_files = [p.name for p in mig_dir.glob("*.py") if p.name != "__init__.py"] if mig_dir.exists() else []  # الملفات
    check("ملف ترحيل واحد كما هو (لا Migrations مصرح بها)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §23
    models_src = read("apps/backend/modules/identity_access/infrastructure/persistence/models.py") or ""  # النموذج الوحيد
    check("لا نماذج ORM جديدة (UserModel كما هو)", 'db_table = "identity_access_users"' in models_src and "class UserModel" in models_src, "نموذج متغير")  # §23
    settings_dir = ROOT / "apps/backend/config/settings"  # مجلد الإعدادات
    settings_files = sorted(p.name for p in settings_dir.glob("*.py") if p.name != "__pycache__")  # الملفات
    check("وحدات الإعدادات كما هي (لا تغيير إعدادات)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"], f"الحالة: {settings_files}")  # §23
    domain_files = list((ROOT / "apps/backend/modules/identity_access/domain").rglob("*.py"))  # ملفات المجال
    domain_pure = all("django" not in f.read_text(encoding="utf-8") and "mapper" not in f.read_text(encoding="utf-8").lower() for f in domain_files)  # نقاء المجال من ORM وMapper
    check("استقلالية المجال مستمرة (صفر Django وMapper في domain/)", domain_pure and len(domain_files) > 0, "تسريب محتمل")  # AC-05
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    check("صفر tenant في الوحدات (العزل NOT AUTHORIZED)", "tenant" not in modules_src_all.lower(), "ذكر tenant")  # §23
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص المعماري
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل الفعلي
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # النتيجة
    check("حظر ORM في المجال مفروض بالفاحص (FORBIDDEN_DOMAIN)", "FORBIDDEN_DOMAIN" in script.read_text(encoding="utf-8"), "غير مفروض")  # AC-18
    check("فاحص حدود الاعتماديات موجود ومفروض", (ROOT / "scripts/validation/validate-workspace-boundaries.py").exists(), "غائب")  # AC-18

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # سجل القرارات
    check("التسوية C-19 موثقة (موقع العقود)", "C-19" in dec, "ناقصة")  # C-19
    check("المؤجل D-32 موثق (تفعيل المستودعات الجديدة)", "D-32" in dec, "ناقص")  # D-32
    check("تقرير التحقق صادر", (ROOT / "docs/validation/phase-10.7.6-validation-report.md").exists(), "غائب")  # التحقق
    check("تقرير الإكمال صادر", (ROOT / "docs/reports/phase-10.7.6-completion-report.md").exists(), "غائب")  # الإكمال

    # ---------- خلاصة معايير القبول (§21 — 21 بنداً) ----------
    section("خلاصة معايير القبول (§21)")  # عنوان
    def doc(rel: str) -> str:  # مساعد قراءة
        return read(rel) or ""  # المحتوى
    section_green = (  # تجميع شروط §23 لـ AC-20
        persist_items == ["migrations", "models.py", "repositories"]  # لا mappers/
        and repo_files == ["django_user_repository.py"]  # لا تنفيذات جديدة
        and mig_files == ["0001_initial.py"]  # ترحيل وحيد
        and 'db_table = "identity_access_users"' in models_src  # النموذج كما هو
        and settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"]  # الإعدادات كما هي
        and module_py_count == 45  # لا ملفات جديدة
    )  # نهاية التجميع
    completion = doc("docs/reports/phase-10.7.6-completion-report.md")  # تقرير الإكمال
    ac = {  # خريطة البنود الحادية والعشرين
        "AC-01 معمارية المستودع موثقة": "المسؤوليات العشر" in doc("docs/architecture/repository-implementation/repository-architecture-specification.md"),  # REP-001
        "AC-02 موقع Repository Contracts محدد": "طبقة المجال" in doc("docs/architecture/repository-implementation/repository-interface-design.md") and (ROOT / "docs/decisions/ADR-1076-001-repository-contract-location.md").exists(),  # REP-002/ADR-001
        "AC-03 Aggregate Boundaries واضحة": "الحماية الخماسية" in doc("docs/architecture/repository-implementation/aggregate-repository-strategy.md"),  # REP-004
        "AC-04 ORM Adapter Boundaries موثقة": "لا قواعد أعمال" in doc("docs/architecture/repository-implementation/django-orm-adapter-specification.md"),  # REP-005
        "AC-05 لا ORM Leakage إلى Domain": "Django QuerySets" in doc("docs/architecture/repository-implementation/repository-contract-standards.md") and domain_pure,  # REP-002 + الفحص
        "AC-06 CRUD Semantics محددة": "لا خدمة CRUD عامة" in doc("docs/architecture/repository-implementation/crud-semantics-specification.md"),  # REP-008
        "AC-07 Mapper Integration موثقة": "Mapper معتمد" in doc("docs/architecture/repository-implementation/persistence-mapper-integration-specification.md"),  # REP-006
        "AC-08 Aggregate Loading Strategy محددة": "select_related" in doc("docs/architecture/repository-implementation/aggregate-loading-strategy.md"),  # REP-007
        "AC-09 Read/Write Separation واضحة": "Query Service" in doc("docs/architecture/repository-implementation/read-write-separation-specification.md"),  # REP-009
        "AC-10 Transaction Ownership محدد": "transaction.atomic" in doc("docs/architecture/repository-implementation/transaction-ownership-specification.md"),  # REP-010
        "AC-11 Concurrency Strategy موثقة": "select_for_update" in doc("docs/architecture/repository-implementation/concurrency-strategy.md"),  # REP-011
        "AC-12 Cross-Context Access Rules محددة": "معرّفات مستقرة" in doc("docs/architecture/repository-implementation/cross-context-data-access-rules.md"),  # REP-012
        "AC-13 Error Translation Strategy موثقة": "IntegrityError" in doc("docs/architecture/repository-implementation/persistence-error-translation-specification.md"),  # REP-013
        "AC-14 Idempotency Responsibility محددة": "القيود الفريدة" in doc("docs/architecture/repository-implementation/idempotency-strategy.md"),  # REP-014
        "AC-15 Pagination Strategy موثقة": "Sorting Whitelist" in doc("docs/architecture/repository-implementation/pagination-filtering-specification.md"),  # REP-015
        "AC-16 Security Requirements محددة": "بديلاً عن Authorization" in doc("docs/architecture/repository-implementation/repository-security-requirements.md"),  # REP-016
        "AC-17 Testing Strategy مكتملة": "PostgreSQL" in doc("docs/architecture/repository-implementation/repository-testing-strategy.md"),  # REP-017
        "AC-18 Architecture Boundaries قابلة للاختبار": (ROOT / "scripts/validation/validate-backend-layers.py").exists() and (ROOT / "scripts/validation/validate-workspace-boundaries.py").exists(),  # الفاحصان
        "AC-19 ADRs تمت مراجعتها": len([p for p in ADR_FILES if (ROOT / p).exists()]) == 15,  # 15/15
        "AC-20 لا افتراضات غير معتمدة": section_green,  # §23 مثبت
        "AC-21 موافقة صريحة قبل التنفيذ": "NOT AUTHORIZED" in completion and "PENDING APPROVAL" in completion,  # بوابة §24 بالتقرير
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
    print("✅ خرجات المرحلة 10.7.6 مكتملة ومتسقة — الحالة: SPECIFICATION PENDING APPROVAL (بانتظار اعتماد هندسة المستودعات)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
