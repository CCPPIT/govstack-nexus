#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.7.4 — Persistence Model Design
GOVSTACK NEXUS — MVB-PH10.7.4 (PM-001..020 + ADR-1074-001..015)
الاستخدام: python scripts/validation/validate-phase-10.7.4.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §27 + معايير القبول 20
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

PM_DOCS = [  # الوثائق العشرون: (المسار، المعرف، كلمات اتساق)
    ("docs/architecture/persistence-model/persistence-model-architecture.md", "MVB-PH10.7.4-PM-001", ["DDD أولاً", "لا تعقيد مبكر", "Event Sourcing", "C-17", "10.7.4.13"]),
    ("docs/architecture/persistence-model/domain-to-persistence-mapping.md", "MVB-PH10.7.4-PM-002", ["Persistence Mapper", "Domain Service", "لا جدول تلقائي"]),
    ("docs/architecture/persistence-model/aggregate-persistence-mapping.md", "MVB-PH10.7.4-PM-003", ["organizations_organization", "D-20", "C-14", "استعراضي"]),
    ("docs/architecture/persistence-model/entity-persistence-specification.md", "MVB-PH10.7.4-PM-004", ["دورة حياة مستقلة", "get_by_email", "الأسئلة الستة"]),
    ("docs/architecture/persistence-model/value-object-persistence-specification.md", "MVB-PH10.7.4-PM-005", ["Email", "Embedded", "JSONB", "المعايير السبعة"]),
    ("docs/architecture/persistence-model/data-ownership-matrix.md", "MVB-PH10.7.4-PM-006", ["Identity & Access", "Compliance", "C-12", "مرشح", "لا تخلق ملكية"]),
    ("docs/architecture/persistence-model/table-naming-standard.md", "MVB-PH10.7.4-PM-007", ["organizations_organization", "identity_access_users", "snake_case", "تعتمد قبل تنفيذ"]),
    ("docs/architecture/persistence-model/column-naming-standard.md", "MVB-PH10.7.4-PM-008", ["legal_name", "created_at", "deleted_at", "version_number"]),
    ("docs/architecture/persistence-model/primary-foreign-key-strategy.md", "MVB-PH10.7.4-PM-009", ["UUID", "BigAutoField", "Dual Identifier", "أسرار تفويض", "PROTECT", "CASCADE"]),
    ("docs/architecture/persistence-model/constraints-specification.md", "MVB-PH10.7.4-PM-010", ["رقم تسجيل المؤسسة", "حساسية الأحرف", "NULL", "email unique", "UniqueConstraint"]),
    ("docs/architecture/persistence-model/index-design-specification.md", "MVB-PH10.7.4-PM-011", ["db_index", "partial", "كلفة الكتابة", "الانتقائية"]),
    ("docs/architecture/persistence-model/audit-lifecycle-specification.md", "MVB-PH10.7.4-PM-012", ["created_by", "updated_by", "deleted_at", "ليست إلزامية لكل جدول", "قدرة تدقيق مخصصة"]),
    ("docs/architecture/persistence-model/retention-deletion-specification.md", "MVB-PH10.7.4-PM-013", ["أرشفة", "إخفاء الهوية", "الحوكمة والقانون", "لا يطبق آلياً"]),
    ("docs/architecture/persistence-model/concurrency-versioning-specification.md", "MVB-PH10.7.4-PM-014", ["تفاؤلي", "قفل صف", "select_for_update", "API"]),
    ("docs/architecture/persistence-model/jsonb-usage-specification.md", "MVB-PH10.7.4-PM-015", ["لا يستبدل النمذجة العلائقية", "GIN", "المخطط المتوقع", "حساس"]),
    ("docs/architecture/persistence-model/conceptual-erd.md", "MVB-PH10.7.4-PM-016", ["Identity & Access", "UUID", "لا FK عابر", "دورانية"]),
    ("docs/architecture/persistence-model/logical-erd.md", "MVB-PH10.7.4-PM-017", ["erDiagram", "USER", "INV-IA", "password_hash", "D-20"]),
    ("docs/architecture/persistence-model/physical-erd.md", "MVB-PH10.7.4-PM-018", ["identity_access_users", "0001_initial", "Pending Approval", "uuid4", "db_index"]),
    ("docs/architecture/persistence-model/adr-package.md", "MVB-PH10.7.4-PM-019", ["ADR-1074-001", "ADR-1074-015", "Outbox"]),
    ("docs/architecture/persistence-model/persistence-model-validation-report.md", "MVB-PH10.7.4-PM-020", ["PENDING APPROVAL", "NOT APPROVED", "10.7.5", "10.7.4.13"]),
]

ADR_FILES = [  # سلسلة قرارات 10.7.4 الـ 15 بالأسماء المُشار إليها فعلياً في الوثائق
    "docs/decisions/ADR-1074-001-aggregate-to-table-mapping.md",
    "docs/decisions/ADR-1074-002-entity-persistence-strategy.md",
    "docs/decisions/ADR-1074-003-value-object-persistence-strategy.md",
    "docs/decisions/ADR-1074-004-bounded-context-data-ownership.md",
    "docs/decisions/ADR-1074-005-physical-schema-organization.md",
    "docs/decisions/ADR-1074-006-primary-key-strategy.md",
    "docs/decisions/ADR-1074-007-foreign-key-strategy.md",
    "docs/decisions/ADR-1074-008-deletion-retention-strategy.md",
    "docs/decisions/ADR-1074-009-audit-metadata-strategy.md",
    "docs/decisions/ADR-1074-010-business-uniqueness-strategy.md",
    "docs/decisions/ADR-1074-011-indexing-strategy.md",
    "docs/decisions/ADR-1074-012-jsonb-usage-policy.md",
    "docs/decisions/ADR-1074-013-concurrency-versioning.md",
    "docs/decisions/ADR-1074-014-domain-event-persistence.md",
    "docs/decisions/ADR-1074-015-file-metadata-persistence.md",
]
ADR_SECTIONS = [  # أقسام السلسلة الموحدة التسعة (تغطي العناصر الستة المطلوبة §23)
    "## السياق",  # Context (مطلوب)
    "## بيان المشكلة",  # Problem Statement
    "## محددات القرار",  # Decision Drivers
    "## البدائل",  # Alternatives (مطلوب)
    "## القرار المقترح",  # Proposed Decision (مطلوب)
    "## العواقب",  # Consequences (مطلوب)
    "## الأثر الأمني",  # Security Impact (مطلوب)
    "## الأثر الأدائي",  # Performance Impact (امتداد السلسلة)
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
    print("تدقيق المرحلة 10.7.4 — Persistence Model Design")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] الوثائق العشرون ----------
    section("1) وثائق التصميم العشرون (PM-001..PM-020)")  # عنوان
    for rel, doc_id, keywords in PM_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-1074 ----------
    section("2) سلسلة قرارات ADR-1074-001..015 (الأقسام التسعة)")  # عنوان
    for rel in ADR_FILES:  # المرور على الـ 15
        content = read(rel)  # المحتوى
        name = Path(rel).stem  # الاسم
        check(f"موجود: {name}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام تسعة: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", "Proposed — Pending Approval" in content, "حالة خاطئة")  # البوابة §28
    referenced: set[str] = set()  # إشارات ADR داخل وثائق PM
    for rel, _, _ in PM_DOCS:  # المرور
        referenced |= set(re.findall(r"ADR-1074-\d{3}-[a-z-]+\.md", read(rel) or ""))  # الاستخراج
    missing_refs = [r for r in sorted(referenced) if not (ROOT / "docs/decisions" / r).exists()]  # المفقودة
    check("كل إشارة ADR في وثائق PM تحل لملف موجود", not missing_refs, f"مفقود: {missing_refs}")  # الحل
    check("سلسلة ADR مكتملة 15 ملفاً", len([p for p in ADR_FILES if (ROOT / p).exists()]) == 15, "عدد ناقص")  # الاكتمال

    # ---------- [3] قيود §27 والفحص المعماري (تشغيل فعلي) ----------
    section("3) قيود §27 — لا نماذج أو مخطط أو ترحيلات")  # عنوان
    settings_dir = ROOT / "apps/backend/config/settings"  # مجلد الإعدادات
    settings_files = sorted(p.name for p in settings_dir.glob("*.py") if p.name != "__pycache__")  # الملفات
    check("وحدات الإعدادات كما هي (لا تغيير إعدادات)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"], f"الحالة: {settings_files}")  # §27
    mig_dir = ROOT / "apps/backend/modules/identity_access/infrastructure/persistence/migrations"  # مجلد الترحيلات
    mig_files = [p.name for p in mig_dir.glob("*.py") if p.name != "__init__.py"] if mig_dir.exists() else []  # الملفات
    check("ملف ترحيل واحد كما هو (لا Migrations مصرح بها)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §27
    models_src = read("apps/backend/modules/identity_access/infrastructure/persistence/models.py") or ""  # النموذج الوحيد
    check("لا نماذج ORM جديدة (UserModel كما هو)", 'db_table = "identity_access_users"' in models_src and "class UserModel" in models_src, "نموذج متغير")  # §27
    persist_dir = ROOT / "apps/backend/modules/identity_access/infrastructure/persistence"  # مجلد Persistence
    persist_items = sorted(p.name for p in persist_dir.iterdir() if not p.name.startswith("__") and p.suffix != ".pyc")  # العناصر
    check("هيكل الوحدة المرجعية كما هو (لا مستودعات جديدة)", persist_items == ["migrations", "models.py", "repositories"], f"الحالة: {persist_items}")  # §27
    tenant_hits = []  # فحص تعددية غير مصرح بها
    for f in (ROOT / "apps/backend/modules").rglob("*.py"):  # المرور
        if "tenant" in f.read_text(encoding="utf-8").lower():  # كلمة مستأجر
            tenant_hits.append(str(f.relative_to(ROOT)))  # التسجيل
    check("لا تنفيذ تعددية (صفر tenant في كود الوحدات)", not tenant_hits, f"نواقص: {tenant_hits[:3]}")  # §27
    domain_files = list((ROOT / "apps/backend/modules/identity_access/domain").rglob("*.py"))  # ملفات المجال
    domain_pure = all("django" not in f.read_text(encoding="utf-8") for f in domain_files)  # نقاء المجال
    check("استقلالية Persistence مستمرة (نقاء المجال)", domain_pure and len(domain_files) > 0, "تسريب محتمل")  # §2.2
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص المعماري
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل الفعلي
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # النتيجة

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # سجل القرارات
    check("التسوية C-17 موثقة (النطاق المعتمد)", "C-17" in dec, "ناقصة")  # C-17
    check("المؤجل D-30 موثق (المخطط الفيزيائي)", "D-30" in dec, "ناقص")  # D-30
    check("تقرير التحقق صادر", (ROOT / "docs/validation/phase-10.7.4-validation-report.md").exists(), "غائب")  # التحقق
    check("تقرير الإكمال صادر", (ROOT / "docs/reports/phase-10.7.4-completion-report.md").exists(), "غائب")  # الإكمال

    # ---------- خلاصة معايير القبول (§25 — 20 بنداً) ----------
    section("خلاصة معايير القبول (§25)")  # عنوان
    def doc(rel: str) -> str:  # مساعد قراءة
        return read(rel) or ""  # المحتوى
    ac = {  # خريطة البنود العشرين
        "AC-01 مفاهيم المجال مصدر التصميم": "DDD أولاً" in doc("docs/architecture/persistence-model/persistence-model-architecture.md"),  # PM-001
        "AC-02 جذور التجمعات للنطاق معرفة": "تجمع **User** المنفذ" in doc("docs/architecture/persistence-model/aggregate-persistence-mapping.md"),  # PM-003
        "AC-03 متطلبات تخزين الكيانات موثقة": "الأسئلة الستة" in doc("docs/architecture/persistence-model/entity-persistence-specification.md"),  # PM-004
        "AC-04 استراتيجيات كائنات القيمة معرفة": "المعايير السبعة" in doc("docs/architecture/persistence-model/value-object-persistence-specification.md"),  # PM-005
        "AC-05 ملكية السياقات صريحة": "Identity & Access" in doc("docs/architecture/persistence-model/data-ownership-matrix.md"),  # PM-006
        "AC-06 المراجع العابرة مراجعة": "لا FK عابر" in doc("docs/architecture/persistence-model/conceptual-erd.md"),  # PM-016
        "AC-07 اصطلاحات تسمية الجداول موثقة": "identity_access_users" in doc("docs/architecture/persistence-model/table-naming-standard.md"),  # PM-007
        "AC-08 اصطلاحات تسمية الأعمدة موثقة": "version_number" in doc("docs/architecture/persistence-model/column-naming-standard.md"),  # PM-008
        "AC-09 استراتيجية المفتاح الأساسي مقيّمة": "Dual Identifier" in doc("docs/architecture/persistence-model/primary-foreign-key-strategy.md"),  # PM-009
        "AC-10 العلاقات الأجنبية موثقة": "PROTECT" in doc("docs/architecture/persistence-model/primary-foreign-key-strategy.md"),  # PM-009
        "AC-11 سلوك الحذف معرف": "لا CASCADE عشوائياً" in doc("docs/architecture/persistence-model/primary-foreign-key-strategy.md"),  # PM-009
        "AC-12 القيود الفريدة محددة": "UniqueConstraint" in doc("docs/architecture/persistence-model/constraints-specification.md"),  # PM-010
        "AC-13 الفهارس موثقة المبرر": "كلفة الكتابة" in doc("docs/architecture/persistence-model/index-design-specification.md"),  # PM-011
        "AC-14 حقول التدقيق مقيّمة": "ليست إلزامية لكل جدول" in doc("docs/architecture/persistence-model/audit-lifecycle-specification.md"),  # PM-012
        "AC-15 متطلبات الاحتفاظ محددة": "الحوكمة والقانون" in doc("docs/architecture/persistence-model/retention-deletion-specification.md"),  # PM-013
        "AC-16 استراتيجية التزامن مقيّمة": "تفاؤلي" in doc("docs/architecture/persistence-model/concurrency-versioning-specification.md"),  # PM-014
        "AC-17 حدود JSONB موثقة": "لا يستبدل النمذجة العلائقية" in doc("docs/architecture/persistence-model/jsonb-usage-specification.md"),  # PM-015
        "AC-18 المفاهيمي والمنطقي مراجَعان": "ملكية بيانات بالسياقات" in doc("docs/architecture/persistence-model/conceptual-erd.md") and "erDiagram" in doc("docs/architecture/persistence-model/logical-erd.md"),  # PM-016/017
        "AC-19 ADRs المطلوبة مراجعة": len([p for p in ADR_FILES if (ROOT / p).exists()]) == 15,  # PM-019
        "AC-20 لا تغيير مخطط/ترحيل": mig_files == ["0001_initial.py"] and 'db_table = "identity_access_users"' in models_src,  # §27 مثبت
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
    print("✅ خرجات المرحلة 10.7.4 مكتملة ومتسقة — الحالة: DESIGN PENDING APPROVAL (بانتظار اعتماد حزمة تصميم Persistence)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
