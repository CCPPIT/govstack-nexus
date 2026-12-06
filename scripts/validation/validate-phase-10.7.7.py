#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.7.7 — Database Migration Engineering
GOVSTACK NEXUS — MVB-PH10.7.7 (MIG-001..021 + ADR-1077-001..018)
الاستخدام: python scripts/validation/validate-phase-10.7.7.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §24 + معايير القبول 23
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

MIG_DOCS = [  # الوثائق الحادية والعشرون: (المسار، المعرف، كلمات اتساق)
    ("docs/architecture/migration/migration-architecture.md", "MVB-PH10.7.7-MIG-001", ["أنشطة منفصلة", "makemigrations", "Version Controlled", "Reproducible"]),
    ("docs/architecture/migration/django-migration-standards.md", "MVB-PH10.7.7-MIG-002", ["sqlmigrate", "migrate --plan", "showmigrations", "توضيحية للتخطيط وليست تعليمات لتنفيذها الآن"]),
    ("docs/architecture/migration/migration-file-organization.md", "MVB-PH10.7.7-MIG-003", ["0001_initial.py", "Migration Graph", "لا يُنصح بنقل", "MIGRATION_MODULES"]),
    ("docs/architecture/migration/naming-convention.md", "MVB-PH10.7.7-MIG-004", ["0002_add_provider_status", "update_models", "وحدة تغيير مفهومة", "إجراء تصحيحي معتمد"]),
    ("docs/architecture/migration/schema-evolution-specification.md", "MVB-PH10.7.7-MIG-005", ["Expand–Migrate–Contract", "Split Table", "Rename Field", "provider_name"]),
    ("docs/architecture/migration/dependency-governance.md", "MVB-PH10.7.7-MIG-006", ["Circular Dependencies", "Conflicting Migrations", "Data Ownership", "Migration Graph"]),
    ("docs/architecture/migration/data-migration-specification.md", "MVB-PH10.7.7-MIG-007", ["RunPython", "Data Backfill", "Batch Processing", "السلامة التساعية"]),
    ("docs/architecture/migration/historical-model-policy.md", "MVB-PH10.7.7-MIG-008", ["apps.get_model", "Historical Models", "Migration Recorder", "showmigrations"]),
    ("docs/architecture/migration/reversible-migration-policy.md", "MVB-PH10.7.7-MIG-009", ["قابلة للـ Rollback", "Reversal Strategy", "Drop Table", "Irreversible"]),
    ("docs/architecture/migration/destructive-migration-policy.md", "MVB-PH10.7.7-MIG-010", ["موافقة صريحة", "خطة Recovery موثقة", "Drop Column", "Critical"]),
    ("docs/architecture/migration/expand-migrate-contract-specification.md", "MVB-PH10.7.7-MIG-011", ["EXPAND", "MIGRATE", "CONTRACT", "تغيير مستقل ومعتمد"]),
    ("docs/architecture/migration/zero-downtime-migration-strategy.md", "MVB-PH10.7.7-MIG-012", ["CREATE INDEX CONCURRENTLY", "Backward Compatibility", "Monitoring During Migration", "Table Locks"]),
    ("docs/architecture/migration/migration-risk-assessment.md", "MVB-PH10.7.7-MIG-013", ["Critical", "Formal Approval", "Senior Engineering Review", "Table Lock"]),
    ("docs/architecture/migration/migration-review-workflow.md", "MVB-PH10.7.7-MIG-014", ["AUTHORIZED EXECUTION", "POST-MIGRATION VALIDATION", "ENGINEERING APPROVAL", "تولدت آلياً"]),
    ("docs/architecture/migration/environment-execution-strategy.md", "MVB-PH10.7.7-MIG-015", ["Staging", "Local Development", "لا استخدام Production Database في الاختبارات", "Credentials"]),
    ("docs/architecture/migration/production-migration-governance.md", "MVB-PH10.7.7-MIG-016", ["Authorized Operator", "Database Health", "لا تنفيذ تلقائي", "Release Manager"]),
    ("docs/architecture/migration/migration-testing-plan.md", "MVB-PH10.7.7-MIG-017", ["Fresh Database", "Reverse Migration", "Data Integrity Validation", "PostgreSQL"]),
    ("docs/architecture/migration/audit-observability-plan.md", "MVB-PH10.7.7-MIG-018", ["Migration Identifier", "Approval Reference", "أسرار اتصال", "Migration Recorder"]),
    ("docs/architecture/migration/backup-recovery-requirements.md", "MVB-PH10.7.7-MIG-019", ["RPO", "RTO", "Restore Procedure", "اختبار إمكانية الاستعادة"]),
    ("docs/architecture/migration/cicd-validation-specification.md", "MVB-PH10.7.7-MIG-020", ["makemigrations --check", "CI Approval Gates", "Pull Request", "SQL Review"]),
    ("docs/architecture/migration/adr-register.md", "MVB-PH10.7.7-MIG-021", ["ADR-1077-001", "ADR-1077-018", "C-20", "D-33"]),
]

ADR_FILES = [  # سلسلة قرارات 10.7.7 الـ 18 بأسمائها المعتمدة
    "docs/decisions/ADR-1077-001-django-migration-architecture.md",
    "docs/decisions/ADR-1077-002-migration-file-organization.md",
    "docs/decisions/ADR-1077-003-migration-naming-convention.md",
    "docs/decisions/ADR-1077-004-migration-dependency-governance.md",
    "docs/decisions/ADR-1077-005-schema-evolution-strategy.md",
    "docs/decisions/ADR-1077-006-data-migration-strategy.md",
    "docs/decisions/ADR-1077-007-historical-model-usage.md",
    "docs/decisions/ADR-1077-008-reversible-migration-policy.md",
    "docs/decisions/ADR-1077-009-destructive-migration-approval.md",
    "docs/decisions/ADR-1077-010-expand-migrate-contract-strategy.md",
    "docs/decisions/ADR-1077-011-zero-downtime-migration-strategy.md",
    "docs/decisions/ADR-1077-012-migration-risk-classification.md",
    "docs/decisions/ADR-1077-013-environment-migration-workflow.md",
    "docs/decisions/ADR-1077-014-production-execution-governance.md",
    "docs/decisions/ADR-1077-015-migration-testing-strategy.md",
    "docs/decisions/ADR-1077-016-migration-audit-observability.md",
    "docs/decisions/ADR-1077-017-backup-recovery-requirements.md",
    "docs/decisions/ADR-1077-018-cicd-migration-validation.md",
]
ADR_SECTIONS = [  # أقسام السلسلة العشرة — §20 يضيف المخاطر صراحة إلى العناصر المطلوبة
    "## السياق",  # Context (مطلوب)
    "## بيان المشكلة",  # Problem Statement (مطلوب)
    "## محددات القرار",  # امتداد السلسلة
    "## البدائل",  # Options Considered (مطلوب)
    "## القرار المقترح",  # Decision (مطلوب)
    "## العواقب",  # Consequences (مطلوب)
    "## المخاطر",  # Risks (مطلوب §20 حرفياً)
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
    print("تدقيق المرحلة 10.7.7 — Database Migration Engineering")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] الوثائق الحادية والعشرون ----------
    section("1) وثائق المواصفة الحادية والعشرون (MIG-001..MIG-021)")  # عنوان
    for rel, doc_id, keywords in MIG_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-1077 ----------
    section("2) سلسلة قرارات ADR-1077-001..018 (الأقسام العشرة)")  # عنوان
    for rel in ADR_FILES:  # المرور على الـ 18
        content = read(rel)  # المحتوى
        name = Path(rel).stem  # الاسم
        check(f"موجود: {name}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام عشرة: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", "Proposed — Pending Approval" in content, "حالة خاطئة")  # البوابة §25
    referenced_ids = set(re.findall(r"ADR-1077-\d{3}", "".join(read(rel) or "" for rel, _, _ in MIG_DOCS)))  # معرفات داخل وثائق MIG
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-1077 في وثائق MIG يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    check("سلسلة ADR مكتملة 18 ملفاً", len([p for p in ADR_FILES if (ROOT / p).exists()]) == 18, "عدد ناقص")  # الاكتمال

    # ---------- [3] قيود §24 والفحص المعماري (تشغيل فعلي) ----------
    section("3) قيود §24 — لا ملفات ترحيل ولا نماذج ولا تغيير مخطط")  # عنوان
    mig_dir = ROOT / "apps/backend/modules/identity_access/infrastructure/persistence/migrations"  # مجلد الترحيلات
    mig_files = sorted(p.name for p in mig_dir.glob("*.py") if p.name != "__pycache__")  # الملفات
    check("الترحيلة المرجعية وحدها كما هي (لا Migration Files فعلية)", mig_files == ["0001_initial.py", "__init__.py"], f"الحالة: {mig_files}")  # §24
    mig_src = (mig_dir / "0001_initial.py").read_text(encoding="utf-8")  # محتوى المرجع
    check("0001_initial كما هو (لا تطبيق ولا تعديل)", "CreateModel" in mig_src and "name='UserModel'" in mig_src, "مرجع متغير")  # §24
    other_migs = [str(p.relative_to(ROOT)) for p in (ROOT / "apps/backend").rglob("migrations/*.py") if "identity_access" not in str(p) and p.name != "__init__.py"]  # ترحيلات أخرى
    check("لا مجلدات ترحيلات جديدة في أي وحدة", not other_migs, f"الحالة: {other_migs}")  # §24
    persist_dir = mig_dir.parent  # مجلد persistence
    persist_items = sorted(p.name for p in persist_dir.iterdir() if not p.name.startswith("__") and p.suffix != ".pyc")  # العناصر
    check("بنية persistence كما هي (لا mappers/ ولا queries/)", persist_items == ["migrations", "models.py", "repositories"], f"الحالة: {persist_items}")  # اتساق 10.7.6
    module_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # عدد ملفات الوحدات
    check("صفر ملفات بايثون جديدة في الوحدات (المكمل: 45)", module_py_count == 45, f"الحالة: {module_py_count}")  # §24
    models_src = read("apps/backend/modules/identity_access/infrastructure/persistence/models.py") or ""  # النموذج الوحيد
    check("لا نماذج ORM جديدة (UserModel كما هو)", 'db_table = "identity_access_users"' in models_src and "class UserModel" in models_src, "نموذج متغير")  # §24
    settings_dir = ROOT / "apps/backend/config/settings"  # مجلد الإعدادات
    settings_files = sorted(p.name for p in settings_dir.glob("*.py") if p.name != "__pycache__")  # الملفات
    check("وحدات الإعدادات كما هي (لا تغيير Database Configuration)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"], f"الحالة: {settings_files}")  # §24
    check("MIGRATION_MODULES القائم كما هو (C-20 — لا تعديل)", "MIGRATION_MODULES" in (settings_dir / "base.py").read_text(encoding="utf-8"), "توجيه متغير")  # §24/C-20
    domain_files = list((ROOT / "apps/backend/modules/identity_access/domain").rglob("*.py"))  # ملفات المجال
    domain_pure = all("django" not in f.read_text(encoding="utf-8") and "mapper" not in f.read_text(encoding="utf-8").lower() for f in domain_files)  # نقاء المجال
    check("استقلالية المجال مستمرة (صفر Django وMapper في domain/)", domain_pure and len(domain_files) > 0, "تسريب محتمل")  # اتساق
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    check("صفر tenant في الوحدات", "tenant" not in modules_src_all.lower(), "ذكر tenant")  # اتساق
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص المعماري
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل الفعلي
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # النتيجة

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # سجل القرارات
    check("التسوية C-20 موثقة (تنظيم ملفات الترحيل)", "C-20" in dec, "ناقصة")  # C-20
    check("المؤجل D-33 موثق (تأجيل التوليد والتطبيق)", "D-33" in dec, "ناقص")  # D-33
    check("تقرير التحقق صادر", (ROOT / "docs/validation/phase-10.7.7-validation-report.md").exists(), "غائب")  # التحقق
    check("تقرير الإكمال صادر", (ROOT / "docs/reports/phase-10.7.7-completion-report.md").exists(), "غائب")  # الإكمال

    # ---------- خلاصة معايير القبول (§22 — 23 بنداً) ----------
    section("خلاصة معايير القبول (§22)")  # عنوان
    def doc(rel: str) -> str:  # مساعد قراءة
        return read(rel) or ""  # المحتوى
    section_green = (  # تجميع شروط §24 لـ AC-22
        mig_files == ["0001_initial.py", "__init__.py"]  # ترحيلة وحيدة
        and "CreateModel" in mig_src  # المرجع كما هو
        and not other_migs  # لا ترحيلات أخرى
        and 'db_table = "identity_access_users"' in models_src  # النموذج كما هو
        and settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"]  # الإعدادات كما هي
        and module_py_count == 45  # لا ملفات جديدة
    )  # نهاية التجميع
    completion = doc("docs/reports/phase-10.7.7-completion-report.md")  # تقرير الإكمال
    ac = {  # خريطة البنود الثلاثة والعشرين
        "AC-01 Migration Architecture موثقة": "أنشطة منفصلة" in doc("docs/architecture/migration/migration-architecture.md"),  # MIG-001
        "AC-02 Django Migration Standards محددة": "sqlmigrate" in doc("docs/architecture/migration/django-migration-standards.md"),  # MIG-002
        "AC-03 Migration File Organization محدد": "0001_initial.py" in doc("docs/architecture/migration/migration-file-organization.md"),  # MIG-003
        "AC-04 Naming Convention معتمد": "update_models" in doc("docs/architecture/migration/naming-convention.md"),  # MIG-004
        "AC-05 Schema Evolution Strategy موثقة": "Expand–Migrate–Contract" in doc("docs/architecture/migration/schema-evolution-specification.md"),  # MIG-005
        "AC-06 Dependency Management واضح": "Circular Dependencies" in doc("docs/architecture/migration/dependency-governance.md"),  # MIG-006
        "AC-07 Data Migration Strategy مكتملة": "RunPython" in doc("docs/architecture/migration/data-migration-specification.md"),  # MIG-007
        "AC-08 Historical Model Policy محددة": "apps.get_model" in doc("docs/architecture/migration/historical-model-policy.md"),  # MIG-008
        "AC-09 Reversal Strategy موثقة": "Reversal Strategy" in doc("docs/architecture/migration/reversible-migration-policy.md"),  # MIG-009
        "AC-10 Destructive Migration Policy واضحة": "خطة Recovery موثقة" in doc("docs/architecture/migration/destructive-migration-policy.md"),  # MIG-010
        "AC-11 Expand–Migrate–Contract Strategy محددة": "CONTRACT" in doc("docs/architecture/migration/expand-migrate-contract-specification.md"),  # MIG-011
        "AC-12 Zero-Downtime Requirements موثقة": "CREATE INDEX CONCURRENTLY" in doc("docs/architecture/migration/zero-downtime-migration-strategy.md"),  # MIG-012
        "AC-13 Migration Risk Classification محدد": "Formal Approval" in doc("docs/architecture/migration/migration-risk-assessment.md"),  # MIG-013
        "AC-14 Review Workflow مكتمل": "POST-MIGRATION VALIDATION" in doc("docs/architecture/migration/migration-review-workflow.md"),  # MIG-014
        "AC-15 Environment Strategy محددة": "لا استخدام Production Database في الاختبارات" in doc("docs/architecture/migration/environment-execution-strategy.md"),  # MIG-015
        "AC-16 Production Execution Governance موثق": "Authorized Operator" in doc("docs/architecture/migration/production-migration-governance.md"),  # MIG-016
        "AC-17 Testing Strategy مكتملة": "Reverse Migration" in doc("docs/architecture/migration/migration-testing-plan.md"),  # MIG-017
        "AC-18 Audit & Observability Requirements واضحة": "Migration Identifier" in doc("docs/architecture/migration/audit-observability-plan.md"),  # MIG-018
        "AC-19 Backup & Recovery Requirements موثقة": "RPO" in doc("docs/architecture/migration/backup-recovery-requirements.md"),  # MIG-019
        "AC-20 CI/CD Validation Strategy محددة": "makemigrations --check" in doc("docs/architecture/migration/cicd-validation-specification.md"),  # MIG-020
        "AC-21 ADRs تمت مراجعتها": len([p for p in ADR_FILES if (ROOT / p).exists()]) == 18,  # 18/18
        "AC-22 لا توجد افتراضات غير معتمدة": section_green,  # §24 مثبت
        "AC-23 موافقة صريحة قبل التنفيذ": "NOT AUTHORIZED" in completion and "PENDING APPROVAL" in completion,  # بوابة §25 بالتقرير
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
    print("✅ خرجات المرحلة 10.7.7 مكتملة ومتسقة — الحالة: SPECIFICATION PENDING APPROVAL (بانتظار اعتماد هندسة الترحيل)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
