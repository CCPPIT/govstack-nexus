#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.7.3 — Django ORM Engineering Standards
GOVSTACK NEXUS — MVB-PH10.7.3 (ORM-001..017 + ADR-1073-001..015)
الاستخدام: python scripts/validation/validate-phase-10.7.3.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §22 + معايير القبول 19
============================================================================
"""
import subprocess  # تشغيل الفاحص المعماري فعلياً
import sys  # رمز الخروج
from pathlib import Path  # المسارات
import re  # استخراج إشارات ADR من الوثائق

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

ORM_DOCS = [  # الوثائق السبع عشرة: (المسار، المعرف، كلمات اتساق)
    ("docs/architecture/orm/orm-architecture-specification.md", "MVB-PH10.7.3-ORM-001", ["Infrastructure", "django.db.models", "§2.2", "Multi-Tenancy", "ADR-1072-012"]),
    ("docs/architecture/orm/orm-model-organization-standard.md", "MVB-PH10.7.3-ORM-002", ["organization_model.py", "OrganizationModel", "C-16", "D-29", "legal_name"]),
    ("docs/architecture/orm/domain-orm-separation-standard.md", "MVB-PH10.7.3-ORM-003", ["activate()", "UserModel", "C-14", "لا يرث كيان المجال Django Model"]),
    ("docs/architecture/orm/persistence-mapping-specification.md", "MVB-PH10.7.3-ORM-004", ["to_persistence", "to_domain", "to_record", "to_entity"]),
    ("docs/architecture/orm/field-design-standard.md", "MVB-PH10.7.3-ORM-005", ["UUIDField", "DecimalField", "JSONField", "max_length"]),
    ("docs/architecture/orm/relationship-modeling-standard.md", "MVB-PH10.7.3-ORM-006", ["ForeignKey", "ManyToManyField", "related_name", "Cross-Context"]),
    ("docs/architecture/orm/database-constraints-standard.md", "MVB-PH10.7.3-ORM-007", ["UniqueConstraint", "CheckConstraint", "org_legal_name_unique"]),
    ("docs/architecture/orm/indexing-standard.md", "MVB-PH10.7.3-ORM-008", ["EXPLAIN", "org_status_idx", "JSONB"]),
    ("docs/architecture/orm/managers-querysets-standard.md", "MVB-PH10.7.3-ORM-009", ["OrganizationManager", "get_active_organizations", "select_related"]),
    ("docs/architecture/orm/repository-integration-standard.md", "MVB-PH10.7.3-ORM-010", ["Aggregate Roots", "Query Services", "UserRepository", "DjangoUserRepository"]),
    ("docs/architecture/orm/transaction-management-standard.md", "MVB-PH10.7.3-ORM-011", ["transaction.atomic", "select_for_update", "Outbox", "D-20", "IntegrityError"]),
    ("docs/architecture/orm/migration-engineering-standard.md", "MVB-PH10.7.3-ORM-012", ["Backfill", "§12.3", "ADR-1071-010", "ADR-1072-008"]),
    ("docs/architecture/orm/query-performance-standard.md", "MVB-PH10.7.3-ORM-013", ["select_related", "prefetch_related", "N+1", "bulk"]),
    ("docs/architecture/orm/orm-security-standard.md", "MVB-PH10.7.3-ORM-014", ["raw", "parameterized", "DOC-09"]),
    ("docs/architecture/orm/persistence-testing-strategy.md", "MVB-PH10.7.3-ORM-015", ["Repository Tests", "Migration Tests", "Architecture Tests", "Integration Tests", "C-15"]),
    ("docs/architecture/orm/adr-package.md", "MVB-PH10.7.3-ORM-016", ["ADR-1073-001", "ADR-1073-015", "الأثر الأدائي"]),
    ("docs/architecture/orm/acceptance-report.md", "MVB-PH10.7.3-ORM-017", ["PENDING APPROVAL", "NOT AUTHORIZED", "§22", "10.7.4", "10.7.3.14"]),
]

ADR_FILES = [  # سلسلة قرارات 10.7.3 الـ 15 بالأسماء المُشار إليها فعلياً في الوثائق
    "docs/decisions/ADR-1073-001-orm-model-organization.md",
    "docs/decisions/ADR-1073-002-domain-orm-separation.md",
    "docs/decisions/ADR-1073-003-persistence-mapping-strategy.md",
    "docs/decisions/ADR-1073-004-identifier-strategy.md",
    "docs/decisions/ADR-1073-005-field-design-standards.md",
    "docs/decisions/ADR-1073-006-relationship-modeling.md",
    "docs/decisions/ADR-1073-007-database-constraint-strategy.md",
    "docs/decisions/ADR-1073-008-indexing-strategy.md",
    "docs/decisions/ADR-1073-009-manager-queryset-policy.md",
    "docs/decisions/ADR-1073-010-repository-implementation-standards.md",
    "docs/decisions/ADR-1073-011-transaction-boundary-strategy.md",
    "docs/decisions/ADR-1073-012-migration-engineering-standards.md",
    "docs/decisions/ADR-1073-013-query-optimization-standards.md",
    "docs/decisions/ADR-1073-014-orm-security-standards.md",
    "docs/decisions/ADR-1073-015-persistence-testing-strategy.md",
]
ADR_SECTIONS = [  # الأقسام التسعة المحددة للمواصفة §18 (الأثر الأدائي — صيغة هذه المرحلة)
    "## السياق",  # Context
    "## بيان المشكلة",  # Problem Statement
    "## محددات القرار",  # Decision Drivers
    "## البدائل",  # Alternatives
    "## القرار المقترح",  # Proposed Decision
    "## العواقب",  # Consequences
    "## الأثر الأمني",  # Security Impact
    "## الأثر الأدائي",  # Performance Impact
    "## حالة الاعتماد",  # Approval Status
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
    print("تدقيق المرحلة 10.7.3 — Django ORM Engineering Standards")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] الوثائق السبع عشرة ----------
    section("1) وثائق المعايير السبع عشرة (ORM-001..ORM-017)")  # عنوان
    for rel, doc_id, keywords in ORM_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-1073 ----------
    section("2) سلسلة قرارات ADR-1073-001..015 (الأقسام التسعة)")  # عنوان
    for rel in ADR_FILES:  # المرور على الـ 15
        content = read(rel)  # المحتوى
        name = Path(rel).stem  # الاسم
        check(f"موجود: {name}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام تسعة: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", "Proposed — Pending Approval" in content, "حالة خاطئة")  # البوابة §23
    referenced: set[str] = set()  # إشارات ADR داخل وثائق ORM
    for rel, _, _ in ORM_DOCS:  # المرور
        referenced |= set(re.findall(r"ADR-1073-\d{3}-[a-z-]+\.md", read(rel) or ""))  # الاستخراج
    missing_refs = [r for r in sorted(referenced) if not (ROOT / "docs/decisions" / r).exists()]  # المفقودة
    check("كل إشارة ADR في وثائق ORM تحل لملف موجود", not missing_refs, f"مفقود: {missing_refs}")  # الحل
    check("سلسلة ADR مكتملة 15 ملفاً", len([p for p in ADR_FILES if (ROOT / p).exists()]) == 15, "عدد ناقص")  # الاكتمال

    # ---------- [3] قيود §22 والفحص المعماري (تشغيل فعلي) ----------
    section("3) قيود §22 — لا نماذج أو ترحيلات غير مصرح بها")  # عنوان
    settings_dir = ROOT / "apps/backend/config/settings"  # مجلد الإعدادات
    settings_files = sorted(p.name for p in settings_dir.glob("*.py") if p.name != "__pycache__")  # الملفات
    check("وحدات الإعدادات كما هي (لا تغيير إعدادات)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"], f"الحالة: {settings_files}")  # §22
    mig_dir = ROOT / "apps/backend/modules/identity_access/infrastructure/persistence/migrations"  # مجلد الترحيلات
    mig_files = [p.name for p in mig_dir.glob("*.py") if p.name != "__init__.py"] if mig_dir.exists() else []  # الملفات
    check("ملف ترحيل واحد كما هو (لا Migrations مصرح بها)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §22
    models_src = read("apps/backend/modules/identity_access/infrastructure/persistence/models.py") or ""  # النموذج الوحيد
    check("لا نماذج ORM جديدة (UserModel كما هو)", 'db_table = "identity_access_users"' in models_src and "class UserModel" in models_src, "نموذج متغير")  # §22
    persist_dir = ROOT / "apps/backend/modules/identity_access/infrastructure/persistence"  # مجلد Persistence
    persist_items = sorted(p.name for p in persist_dir.iterdir() if not p.name.startswith("__") and p.suffix != ".pyc")  # العناصر
    check("هيكل الوحدة المرجعية كما هو (C-16 — لا إعادة تنظيم)", persist_items == ["migrations", "models.py", "repositories"], f"الحالة: {persist_items}")  # §22/C-16
    domain_files = list((ROOT / "apps/backend/modules/identity_access/domain").rglob("*.py"))  # ملفات المجال
    domain_pure = all("django" not in f.read_text(encoding="utf-8") for f in domain_files)  # نقاء المجال
    check("نقاء المجال مستمر (صفر Django في domain/)", domain_pure and len(domain_files) > 0, "تسريب محتمل")  # ADR-1073-002
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص المعماري
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل الفعلي
    check("فاحص طبقات الباك إند يمر (حدود المجال↔ORM قائمة §2)", result.returncode == 0, result.stdout[-120:])  # النتيجة
    check("حظر ORM في المجال مفروض بالفاحص (FORBIDDEN_DOMAIN)", "FORBIDDEN_DOMAIN" in script.read_text(encoding="utf-8"), "غير مفروض")  # §2.1

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # سجل القرارات
    check("التسوية C-16 موثقة (تنظيم النماذج)", "C-16" in dec, "ناقصة")  # C-16
    check("المؤجل D-29 موثق (تسجيل التطبيق/استكشاف الترحيلات)", "D-29" in dec, "ناقص")  # D-29
    check("تقرير التحقق صادر", (ROOT / "docs/validation/phase-10.7.3-validation-report.md").exists(), "غائب")  # التحقق
    check("تقرير الإكمال صادر", (ROOT / "docs/reports/phase-10.7.3-completion-report.md").exists(), "غائب")  # الإكمال

    # ---------- خلاصة معايير القبول (§20 — 19 بنداً) ----------
    section("خلاصة معايير القبول (§20)")  # عنوان
    def doc(rel: str) -> str:  # مساعد قراءة
        return read(rel) or ""  # المحتوى
    ac = {  # خريطة البنود التسعة عشر
        "AC-01 الموضع البنيوي لـ ORM موثق": "Infrastructure" in doc("docs/architecture/orm/orm-architecture-specification.md"),  # ORM-001
        "AC-02 استقلالية المجال صريحة": "django.db.models" in doc("docs/architecture/orm/orm-architecture-specification.md") and "لا يرث كيان المجال Django Model" in doc("docs/architecture/orm/domain-orm-separation-standard.md"),  # ORM-001/003
        "AC-03 تنظيم نماذج ORM معرف": "C-16" in doc("docs/architecture/orm/orm-model-organization-standard.md"),  # ORM-002
        "AC-04 اصطلاحات التسمية موثقة": "OrganizationModel" in doc("docs/architecture/orm/orm-model-organization-standard.md"),  # ORM-002
        "AC-05 معايير تصميم الحقول معرفة": "DecimalField" in doc("docs/architecture/orm/field-design-standard.md"),  # ORM-005
        "AC-06 معايير العلاقات موثقة": "ManyToManyField" in doc("docs/architecture/orm/relationship-modeling-standard.md"),  # ORM-006
        "AC-07 قواعد العلاقات العابرة معرفة": "Cross-Context" in doc("docs/architecture/orm/relationship-modeling-standard.md"),  # ORM-006
        "AC-08 استراتيجية القيود موثقة": "CheckConstraint" in doc("docs/architecture/orm/database-constraints-standard.md"),  # ORM-007
        "AC-09 سياسة الفهرسة موثقة": "org_status_idx" in doc("docs/architecture/orm/indexing-standard.md"),  # ORM-008
        "AC-10 مسؤوليات Managers/QuerySets معرفة": "OrganizationManager" in doc("docs/architecture/orm/managers-querysets-standard.md"),  # ORM-009
        "AC-11 معايير تكامل المستودعات معرفة": "DjangoUserRepository" in doc("docs/architecture/orm/repository-integration-standard.md"),  # ORM-010
        "AC-12 حدود المعاملات موثقة": "transaction.atomic" in doc("docs/architecture/orm/transaction-management-standard.md"),  # ORM-011
        "AC-13 حوكمة الترحيلات معرفة": "Backfill" in doc("docs/architecture/orm/migration-engineering-standard.md"),  # ORM-012
        "AC-14 معايير تحسين الاستعلامات موثقة": "prefetch_related" in doc("docs/architecture/orm/query-performance-standard.md"),  # ORM-013
        "AC-15 متطلبات الأمن معرفة": "parameterized" in doc("docs/architecture/orm/orm-security-standard.md"),  # ORM-014
        "AC-16 افتراضات التعددية مضبوطة": "Multi-Tenancy" in doc("docs/architecture/orm/orm-architecture-specification.md"),  # ORM-001 §15
        "AC-17 متطلبات الاختبار موثقة": "C-15" in doc("docs/architecture/orm/persistence-testing-strategy.md"),  # ORM-015
        "AC-18 ADRs المطلوبة مراجعة": len([p for p in ADR_FILES if (ROOT / p).exists()]) == 15,  # ORM-016
        "AC-19 لا نماذج/ترحيلات غير معتمدة": mig_files == ["0001_initial.py"] and "class UserModel" in models_src,  # §22 مثبت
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
    print("✅ خرجات المرحلة 10.7.3 مكتملة ومتسقة — الحالة: STANDARDS PENDING APPROVAL (بانتظار اعتماد حزمة معايير ORM)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
