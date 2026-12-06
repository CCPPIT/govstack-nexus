#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.7.5 — Domain–Persistence Mapper Engineering
GOVSTACK NEXUS — MVB-PH10.7.5 (MAP-001..018 + ADR-1075-001..015)
الاستخدام: python scripts/validation/validate-phase-10.7.5.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §26 + معايير القبول 20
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

MAP_DOCS = [  # الوثائق الثماني عشرة: (المسار، المعرف، كلمات اتساق)
    ("docs/architecture/mapper/mapper-architecture-specification.md", "MVB-PH10.7.5-MAP-001", ["Infrastructure", "الترجمة لا اتخاذ قرارات أعمال", "لا تعتمد على Mapper", "FORBIDDEN_DOMAIN"]),
    ("docs/architecture/mapper/domain-to-persistence-mapping-standard.md", "MVB-PH10.7.5-MAP-002", ["organization_id → id", "mappers/", "C-18", "organization_mapper.py"]),
    ("docs/architecture/mapper/persistence-to-domain-reconstruction-standard.md", "MVB-PH10.7.5-MAP-003", ["دون تجاوز التحقق الإلزامي", "دلالي", "to_record"]),
    ("docs/architecture/mapper/entity-mapping-specification.md", "MVB-PH10.7.5-MAP-004", ["لا يصنع Mapper هوية جديدة", "بمُعرّفه", "pending_activation"]),
    ("docs/architecture/mapper/value-object-mapping-specification.md", "MVB-PH10.7.5-MAP-005", ["EmailAddress", "بقصد صريح", "لا فقدان دقة", "لا تجاوز منشئي"]),
    ("docs/architecture/mapper/aggregate-reconstruction-specification.md", "MVB-PH10.7.5-MAP-006", ["تحميل سجل الجذر", "N+1", "INV-IA-01..06", "المسار السباعي"]),
    ("docs/architecture/mapper/relationship-mapping-specification.md", "MVB-PH10.7.5-MAP-007", ["Many-to-Many", "معرّفات مستقرة", "لا يعاد بناء تجمع سياق آخر"]),
    ("docs/architecture/mapper/identifier-mapping-specification.md", "MVB-PH10.7.5-MAP-008", ["OrganizationId", "ProviderId", "قابلاً للتبادل مع كل UUID", "UserId"]),
    ("docs/architecture/mapper/enum-state-mapping-specification.md", "MVB-PH10.7.5-MAP-009", ["القيم القانونية", "بقصد", "لا ينتقل Mapper كياناً بين الحالات تلقائياً", "UserStatus"]),
    ("docs/architecture/mapper/nullability-mapping-specification.md", "MVB-PH10.7.5-MAP-010", ["فارغة صراحة", "غير معروف", "لا ينطبق", "updated_at"]),
    ("docs/architecture/mapper/date-time-money-mapping-specification.md", "MVB-PH10.7.5-MAP-011", ["UTC", "Decimal", "إلى فواصل عائمة", "إصدارات"]),
    ("docs/architecture/mapper/persistence-state-handling-specification.md", "MVB-PH10.7.5-MAP-012", ["سجل جديد", "تملك دورة حياة الـ Persistence", "التحديثات المتعارضة", "add()"]),
    ("docs/architecture/mapper/read-model-mapping-specification.md", "MVB-PH10.7.5-MAP-013", ["Query DTO", "CQRS الخفيف", "كائنات غير مكتملة كتجمعات مجالية صالحة", "get_by_email"]),
    ("docs/architecture/mapper/mapping-error-handling-standard.md", "MVB-PH10.7.5-MAP-014", ["تعداد مجهولة", "فشل التحقق المجالي مفترق", "NexusError", "توافق مخطط"]),
    ("docs/architecture/mapper/mapping-performance-standard.md", "MVB-PH10.7.5-MAP-015", ["select_related", "prefetch_related", "استعلامات قاعدة غير متحكم بها", "الاستعلامات"]),
    ("docs/architecture/mapper/mapper-testing-specification.md", "MVB-PH10.7.5-MAP-016", ["Round-Trip", "Invalid Data", "Integration Tests", "Architecture Tests", "C-15"]),
    ("docs/architecture/mapper/adr-package.md", "MVB-PH10.7.5-MAP-017", ["ADR-1075-001", "ADR-1075-015", "C-18"]),
    ("docs/architecture/mapper/mapping-validation-report.md", "MVB-PH10.7.5-MAP-018", ["PENDING APPROVAL", "NOT AUTHORIZED", "10.7.6", "10.7.5.14"]),
]

ADR_FILES = [  # سلسلة قرارات 10.7.5 الـ 15 بالأسماء المُشار إليها فعلياً في الوثائق
    "docs/decisions/ADR-1075-001-mapper-architectural-position.md",
    "docs/decisions/ADR-1075-002-mapping-direction-strategy.md",
    "docs/decisions/ADR-1075-003-entity-mapping-strategy.md",
    "docs/decisions/ADR-1075-004-value-object-mapping-strategy.md",
    "docs/decisions/ADR-1075-005-aggregate-reconstruction-strategy.md",
    "docs/decisions/ADR-1075-006-relationship-mapping-strategy.md",
    "docs/decisions/ADR-1075-007-identifier-mapping-strategy.md",
    "docs/decisions/ADR-1075-008-enum-state-mapping.md",
    "docs/decisions/ADR-1075-009-nullability-mapping.md",
    "docs/decisions/ADR-1075-010-date-time-money-mapping.md",
    "docs/decisions/ADR-1075-011-persistence-state-handling.md",
    "docs/decisions/ADR-1075-012-read-model-mapping.md",
    "docs/decisions/ADR-1075-013-mapping-error-strategy.md",
    "docs/decisions/ADR-1075-014-mapping-performance-standards.md",
    "docs/decisions/ADR-1075-015-mapper-testing-strategy.md",
]
ADR_SECTIONS = [  # أقسام السلسلة الموحدة التسعة (تغطي العناصر السبعة المطلوبة §22)
    "## السياق",  # Context (مطلوب)
    "## بيان المشكلة",  # Problem Statement (مطلوب)
    "## محددات القرار",  # امتداد السلسلة
    "## البدائل",  # Alternatives (مطلوب)
    "## القرار المقترح",  # Proposed Decision (مطلوب)
    "## العواقب",  # Consequences (مطلوب)
    "## الأثر الأمني",  # Security Impact (مطلوب)
    "## الأثر الأدائي",  # Performance Impact (مطلوب)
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
    print("تدقيق المرحلة 10.7.5 — Domain–Persistence Mapper Engineering")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] الوثائق الثماني عشرة ----------
    section("1) وثائق المواصفة الثماني عشرة (MAP-001..MAP-018)")  # عنوان
    for rel, doc_id, keywords in MAP_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-1075 ----------
    section("2) سلسلة قرارات ADR-1075-001..015 (الأقسام التسعة)")  # عنوان
    for rel in ADR_FILES:  # المرور على الـ 15
        content = read(rel)  # المحتوى
        name = Path(rel).stem  # الاسم
        check(f"موجود: {name}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام تسعة: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", "Proposed — Pending Approval" in content, "حالة خاطئة")  # البوابة §27
    referenced: set[str] = set()  # إشارات ADR داخل وثائق MAP
    for rel, _, _ in MAP_DOCS:  # المرور
        referenced |= set(re.findall(r"ADR-1075-\d{3}-[a-z-]+\.md", read(rel) or ""))  # الاستخراج
    missing_refs = [r for r in sorted(referenced) if not (ROOT / "docs/decisions" / r).exists()]  # المفقودة
    check("كل إشارة ADR في وثائق MAP تحل لملف موجود", not missing_refs, f"مفقود: {missing_refs}")  # الحل
    check("سلسلة ADR مكتملة 15 ملفاً", len([p for p in ADR_FILES if (ROOT / p).exists()]) == 15, "عدد ناقص")  # الاكتمال

    # ---------- [3] قيود §26 والفحص المعماري (تشغيل فعلي) ----------
    section("3) قيود §26 — لا تنفيذ Mapper أو نماذج أو ترحيلات")  # عنوان
    persist_dir = ROOT / "apps/backend/modules/identity_access/infrastructure/persistence"  # مجلد Persistence
    persist_items = sorted(p.name for p in persist_dir.iterdir() if not p.name.startswith("__") and p.suffix != ".pyc")  # العناصر
    check("لا حزمة mappers/ جديدة (Mapper Implementation NOT AUTHORIZED)", persist_items == ["migrations", "models.py", "repositories"], f"الحالة: {persist_items}")  # §26
    repo_src = read("apps/backend/modules/identity_access/infrastructure/persistence/repositories/django_user_repository.py") or ""  # المستودع المرجعي
    check("الترجمة المرجعية كما هي (to_entity/to_record — C-18)", "to_entity" in repo_src and "to_record" in repo_src, "مقيمة")  # C-18
    mig_dir = persist_dir / "migrations"  # مجلد الترحيلات
    mig_files = [p.name for p in mig_dir.glob("*.py") if p.name != "__init__.py"] if mig_dir.exists() else []  # الملفات
    check("ملف ترحيل واحد كما هو (لا Migrations مصرح بها)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §26
    models_src = read("apps/backend/modules/identity_access/infrastructure/persistence/models.py") or ""  # النموذج الوحيد
    check("لا نماذج ORM جديدة (UserModel كما هو)", 'db_table = "identity_access_users"' in models_src and "class UserModel" in models_src, "نموذج متغير")  # §26
    settings_dir = ROOT / "apps/backend/config/settings"  # مجلد الإعدادات
    settings_files = sorted(p.name for p in settings_dir.glob("*.py") if p.name != "__pycache__")  # الملفات
    check("وحدات الإعدادات كما هي (لا تغيير إعدادات)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"], f"الحالة: {settings_files}")  # §26
    domain_files = list((ROOT / "apps/backend/modules/identity_access/domain").rglob("*.py"))  # ملفات المجال
    domain_pure = all("django" not in f.read_text(encoding="utf-8") and "mapper" not in f.read_text(encoding="utf-8").lower() for f in domain_files)  # نقاء المجال من ORM وMapper
    check("استقلالية المجال مستمرة (صفر Django وMapper في domain/)", domain_pure and len(domain_files) > 0, "تسريب محتمل")  # §2.3
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص المعماري
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل الفعلي
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # النتيجة
    check("حظر ORM في المجال مفروض بالفاحص (FORBIDDEN_DOMAIN)", "FORBIDDEN_DOMAIN" in script.read_text(encoding="utf-8"), "غير مفروض")  # §2.3

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # سجل القرارات
    check("التسوية C-18 موثقة (تنظيم Mapper)", "C-18" in dec, "ناقصة")  # C-18
    check("المؤجل D-31 موثق (ملفات Mappers المستقلة)", "D-31" in dec, "ناقص")  # D-31
    check("تقرير التحقق صادر", (ROOT / "docs/validation/phase-10.7.5-validation-report.md").exists(), "غائب")  # التحقق
    check("تقرير الإكمال صادر", (ROOT / "docs/reports/phase-10.7.5-completion-report.md").exists(), "غائب")  # الإكمال

    # ---------- خلاصة معايير القبول (§24 — 20 بنداً) ----------
    section("خلاصة معايير القبول (§24)")  # عنوان
    def doc(rel: str) -> str:  # مساعد قراءة
        return read(rel) or ""  # المحتوى
    ac = {  # خريطة البنود العشرين
        "AC-01 الموضع المعماري للـ Mapper موثق": "Infrastructure" in doc("docs/architecture/mapper/mapper-architecture-specification.md"),  # MAP-001
        "AC-02 استقلالية المجال محفوظة": "FORBIDDEN_DOMAIN" in doc("docs/architecture/mapper/mapper-architecture-specification.md"),  # MAP-001 §2.3
        "AC-03 اتجاهات الترجمة معرفة": "organization_id → id" in doc("docs/architecture/mapper/domain-to-persistence-mapping-standard.md") and "دلالي" in doc("docs/architecture/mapper/persistence-to-domain-reconstruction-standard.md"),  # MAP-002/003
        "AC-04 قواعد ترجمة الكيانات موثقة": "لا يصنع Mapper هوية جديدة" in doc("docs/architecture/mapper/entity-mapping-specification.md"),  # MAP-004
        "AC-05 قواعد ترجمة كائنات القيمة موثقة": "لا تجاوز منشئي" in doc("docs/architecture/mapper/value-object-mapping-specification.md"),  # MAP-005
        "AC-06 إعادة بناء التجمعات محددة": "المسار السباعي" in doc("docs/architecture/mapper/aggregate-reconstruction-specification.md"),  # MAP-006
        "AC-07 الحفاظ على الهوية معالج": "لا يصنع Mapper هوية جديدة" in doc("docs/architecture/mapper/entity-mapping-specification.md"),  # MAP-004 §2
        "AC-08 ترجمة العلاقات معرفة": "Many-to-Many" in doc("docs/architecture/mapper/relationship-mapping-specification.md"),  # MAP-007
        "AC-09 حدود المراجع العابرة موثقة": "لا يعاد بناء تجمع سياق آخر" in doc("docs/architecture/mapper/relationship-mapping-specification.md"),  # MAP-007 §3
        "AC-10 تحويل التعدادات والحالة محدد": "لا ينتقل Mapper كياناً بين الحالات تلقائياً" in doc("docs/architecture/mapper/enum-state-mapping-specification.md"),  # MAP-009
        "AC-11 سلوك القابلية للفراغ موثق": "فارغة صراحة" in doc("docs/architecture/mapper/nullability-mapping-specification.md"),  # MAP-010
        "AC-12 ترجمة الزمن والنقود محددة": "إلى فواصل عائمة" in doc("docs/architecture/mapper/date-time-money-mapping-specification.md"),  # MAP-011
        "AC-13 معالجة حالة الـ Persistence معرفة": "تملك دورة حياة الـ Persistence" in doc("docs/architecture/mapper/persistence-state-handling-specification.md"),  # MAP-012
        "AC-14 نماذج القراءة مفترقة عن إعادة البناء": "Query DTO" in doc("docs/architecture/mapper/read-model-mapping-specification.md"),  # MAP-013
        "AC-15 أخطاء الترجمة مصنفة": "توافق مخطط" in doc("docs/architecture/mapper/mapping-error-handling-standard.md"),  # MAP-014
        "AC-16 معايير الأداء موثقة": "استعلامات قاعدة غير متحكم بها" in doc("docs/architecture/mapper/mapping-performance-standard.md"),  # MAP-015
        "AC-17 اعتبارات الأمن موثقة": "حجب صارم" in doc("docs/architecture/mapper/mapping-error-handling-standard.md") or "حساسيات" in doc("docs/architecture/mapper/mapping-error-handling-standard.md"),  # §18 عبر MAP-014
        "AC-18 اختبار الرحلة الدائرية معرف": "Round-Trip" in doc("docs/architecture/mapper/mapper-testing-specification.md"),  # MAP-016
        "AC-19 اختبار حدود المعمارية معرف": "Architecture Tests" in doc("docs/architecture/mapper/mapper-testing-specification.md"),  # MAP-016
        "AC-20 لا نماذج/ترحيلات غير معتمدة": mig_files == ["0001_initial.py"] and 'db_table = "identity_access_users"' in models_src,  # §26 مثبت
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
    print("✅ خرجات المرحلة 10.7.5 مكتملة ومتسقة — الحالة: SPECIFICATION PENDING APPROVAL (بانتظار اعتماد مواصفة الترجمة)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
