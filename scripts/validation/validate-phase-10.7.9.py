#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.7.9 — Unit of Work Engineering
GOVSTACK NEXUS — MVB-PH10.7.9 (UOW-001..018 + ADR-1079-001..016)
الاستخدام: python scripts/validation/validate-phase-10.7.9.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §22 + معايير القبول 20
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

UOW_DOCS = [  # الوثائق الثماني عشرة: (المسار، المعرف، كلمات اتساق)
    ("docs/architecture/unit-of-work/unit-of-work-architecture-specification.md", "MVB-PH10.7.9-UOW-001", ["وحدة عمل واحدة", "بيانات جزئية", "لا تمرير Django Connection", "Option A"]),
    ("docs/architecture/unit-of-work/unit-of-work-contract-specification.md", "MVB-PH10.7.9-UOW-002", ["Application-Oriented", "Application Layer", "Commit صريح", "توضيحي وليس كوداً معتمداً"]),
    ("docs/architecture/unit-of-work/unit-of-work-lifecycle-design.md", "MVB-PH10.7.9-UOW-003", ["Discard Uncommitted Changes", "منع الاستخدام بعد الإغلاق", "وفق استراتيجية موثوقة", "Close Unit of Work"]),
    ("docs/architecture/unit-of-work/transaction-ownership-specification.md", "MVB-PH10.7.9-UOW-004", ["مستقلة بصورة متضاربة", "دون امتلاك Commit مستقل", "Application Use Case يحدد حدود العمل", "Django Infrastructure تنفذ Transaction"]),
    ("docs/architecture/unit-of-work/repository-coordination-specification.md", "MVB-PH10.7.9-UOW-005", ["نجح أو تفشل معاً", "نفس PostgreSQL Database Connection", "لا يجوز افتراض", "Consistency Requirements"]),
    ("docs/architecture/unit-of-work/django-atomic-integration-design.md", "MVB-PH10.7.9-UOW-006", ["transaction.atomic", "ليس قراراً نهائياً", "Post-Commit Callbacks", "تنظيم مقترح"]),
    ("docs/architecture/unit-of-work/repository-registration-strategy.md", "MVB-PH10.7.9-UOW-007", ["Composition Root", "طريقة واحدة متسقة", "غير مرتبطة بالـ Transaction الحالية", "Repository Factory"]),
    ("docs/architecture/unit-of-work/change-tracking-strategy.md", "MVB-PH10.7.9-UOW-008", ["Explicit Save", "Automatic Dirty Tracking", "حاجة مثبتة", "Identity Map"]),
    ("docs/architecture/unit-of-work/identity-map-assessment.md", "MVB-PH10.7.9-UOW-009", ["Scope محدد لكل Unit of Work", "عدم مشاركة Identity Map بين Requests", "Cache عامة كبديل", "Object Identity"]),
    ("docs/architecture/unit-of-work/commit-rollback-coordination.md", "MVB-PH10.7.9-UOW-010", ["مرة واحدة وفق Lifecycle محدد", "Outbox Records", "حالة غير صالحة", "كائنات Python"]),
    ("docs/architecture/unit-of-work/domain-event-collection-strategy.md", "MVB-PH10.7.9-UOW-011", ["Domain Event Generation", "Event Persistence", "Event Bus أو Message Broker", "GovernmentServiceSubmitted"]),
    ("docs/architecture/unit-of-work/transactional-outbox-integration-assessment.md", "MVB-PH10.7.9-UOW-012", ["Save Outbox", "Outbox Dispatcher", "قبل نجاح Commit", "ADRs الخاصة بـ Phase 10.7.8"]),
    ("docs/architecture/unit-of-work/cross-context-coordination-rules.md", "MVB-PH10.7.9-UOW-013", ["Process Manager", "Saga", "Compensating Actions", "لمجرد وجودها داخل Monolith"]),
    ("docs/architecture/unit-of-work/idempotency-integration-strategy.md", "MVB-PH10.7.9-UOW-014", ["لا توفر Idempotency تلقائياً", "Idempotency Key", "Unique Constraints", "Submission مكررة"]),
    ("docs/architecture/unit-of-work/security-isolation-requirements.md", "MVB-PH10.7.9-UOW-015", ["Tenant Isolation", "No Shared Mutable State", "No Cross-Request Unit of Work Reuse", "Scope وعمر محددان"]),
    ("docs/architecture/unit-of-work/unit-of-work-testing-plan.md", "MVB-PH10.7.9-UOW-016", ["Invalid Lifecycle Operations", "لا نشر قبل الـCommit", "لا UoW State مشترك", "TransactionTestCase"]),
    ("docs/architecture/unit-of-work/performance-resource-management.md", "MVB-PH10.7.9-UOW-017", ["Lock Wait Time", "Rollback Frequency", "Connection Usage", "قراءة تقارير ضخمة"]),
    ("docs/architecture/unit-of-work/adr-register.md", "MVB-PH10.7.9-UOW-018", ["ADR-1079-001", "ADR-1079-016", "C-22", "D-35"]),
]

ADR_FILES = [  # سلسلة قرارات 10.7.9 الـ 16 بأسمائها المعتمدة
    "docs/decisions/ADR-1079-001-uow-architectural-position.md",
    "docs/decisions/ADR-1079-002-uow-contract-location.md",
    "docs/decisions/ADR-1079-003-uow-lifecycle.md",
    "docs/decisions/ADR-1079-004-commit-rollback-ownership.md",
    "docs/decisions/ADR-1079-005-repository-coordination-strategy.md",
    "docs/decisions/ADR-1079-006-django-atomic-integration.md",
    "docs/decisions/ADR-1079-007-repository-registration-strategy.md",
    "docs/decisions/ADR-1079-008-change-tracking-strategy.md",
    "docs/decisions/ADR-1079-009-identity-map-strategy.md",
    "docs/decisions/ADR-1079-010-domain-event-collection.md",
    "docs/decisions/ADR-1079-011-outbox-integration.md",
    "docs/decisions/ADR-1079-012-cross-context-coordination.md",
    "docs/decisions/ADR-1079-013-idempotency-responsibility.md",
    "docs/decisions/ADR-1079-014-uow-scope-isolation.md",
    "docs/decisions/ADR-1079-015-uow-testing-strategy.md",
    "docs/decisions/ADR-1079-016-resource-lifecycle-performance.md",
]
ADR_SECTIONS = [  # أقسام السلسلة العشرة — §18 يضيف المخاطر صراحة إلى العناصر المطلوبة
    "## السياق",  # Context (مطلوب)
    "## بيان المشكلة",  # Problem Statement (مطلوب)
    "## محددات القرار",  # امتداد السلسلة
    "## البدائل",  # Options Considered (مطلوب)
    "## القرار المقترح",  # Decision (مطلوب)
    "## العواقب",  # Consequences (مطلوب)
    "## المخاطر",  # Risks (مطلوب §18 حرفياً)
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
    print("تدقيق المرحلة 10.7.9 — Unit of Work Engineering")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] الوثائق الثماني عشرة ----------
    section("1) وثائق المواصفة الثماني عشرة (UOW-001..UOW-018)")  # عنوان
    for rel, doc_id, keywords in UOW_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-1079 ----------
    section("2) سلسلة قرارات ADR-1079-001..016 (الأقسام العشرة)")  # عنوان
    for rel in ADR_FILES:  # المرور على الـ 16
        content = read(rel)  # المحتوى
        name = Path(rel).stem  # الاسم
        check(f"موجود: {name}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام عشرة: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", "Proposed — Pending Approval" in content, "حالة خاطئة")  # البوابة §23
    referenced_ids = set(re.findall(r"ADR-1079-\d{3}", "".join(read(rel) or "" for rel, _, _ in UOW_DOCS)))  # معرفات داخل وثائق UOW
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-1079 في وثائق UOW يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    check("سلسلة ADR مكتملة 16 ملفاً", len([p for p in ADR_FILES if (ROOT / p).exists()]) == 16, "عدد ناقص")  # الاكتمال
    check("مرساة القرار القائم موجودة (ADR-1071-008)", (ROOT / "docs/decisions/ADR-1071-008-unit-of-work.md").exists(), "غائبة")  # Option A

    # ---------- [3] قيود §22 والفحص المعماري (تشغيل فعلي) ----------
    section("3) قيود §22 — لا Unit of Work فعلية ولا نماذج ولا ترحيلات")  # عنوان
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    check("لا Unit of Work Classes فعلية (لا atomic ولا unit_of_work بالكود)", "transaction.atomic" not in modules_src_all and "unit_of_work" not in modules_src_all.lower(), "أثر تنفيذ")  # §22
    persist_dir = ROOT / "apps/backend/modules/identity_access/infrastructure/persistence"  # مجلد Persistence
    persist_items = sorted(p.name for p in persist_dir.iterdir() if not p.name.startswith("__") and p.suffix != ".pyc")  # العناصر
    check("لا حزمة unit_of_work/ ولا Outbox ولا mappers/ (بنية كما هي)", persist_items == ["migrations", "models.py", "repositories"], f"الحالة: {persist_items}")  # §22
    module_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # عدد ملفات الوحدات
    check("صفر ملفات بايثون جديدة في الوحدات (المكمل: 45)", module_py_count == 45, f"الحالة: {module_py_count}")  # §22
    mig_files = [p.name for p in (persist_dir / "migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو (لا Migrations مصرح بها)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §22
    models_src = read("apps/backend/modules/identity_access/infrastructure/persistence/models.py") or ""  # النموذج الوحيد
    check("لا نماذج ORM جديدة (UserModel كما هو)", 'db_table = "identity_access_users"' in models_src and "class UserModel" in models_src, "نموذج متغير")  # §22
    settings_dir = ROOT / "apps/backend/config/settings"  # مجلد الإعدادات
    settings_files = sorted(p.name for p in settings_dir.glob("*.py") if p.name != "__pycache__")  # الملفات
    settings_src_all = "".join((settings_dir / f).read_text(encoding="utf-8") for f in ["base.py", "development.py", "production.py", "testing.py"])  # نصوص الإعدادات
    check("لا تعديل PostgreSQL Configuration (الإعدادات كما هي)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"] and "ATOMIC_REQUESTS" not in settings_src_all, "إعداد متغير")  # §22
    domain_files = list((ROOT / "apps/backend/modules/identity_access/domain").rglob("*.py"))  # ملفات المجال
    domain_pure = all(("django" not in f.read_text(encoding="utf-8")) and ("mapper" not in f.read_text(encoding="utf-8").lower()) and ("transaction" not in f.read_text(encoding="utf-8").lower()) and ("unit of work" not in f.read_text(encoding="utf-8").lower()) for f in domain_files)  # نقاء المجال (بدلالة مدققات 10.7.5..8)
    check("استقلالية المجال مستمرة (صفر Django وMapper وTransaction وUoW في domain/)", domain_pure and len(domain_files) > 0, "تسريب محتمل")  # §3.2
    check("صفر tenant في الوحدات", "tenant" not in modules_src_all.lower(), "ذكر tenant")  # §22
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص المعماري
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل الفعلي
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # النتيجة

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # سجل القرارات
    check("التسوية C-22 موثقة (استراتيجية UoW)", "C-22" in dec, "ناقصة")  # C-22
    check("المؤجل D-35 موثق (حزمة unit_of_work الفعلية)", "D-35" in dec, "ناقص")  # D-35
    check("تقرير التحقق صادر", (ROOT / "docs/validation/phase-10.7.9-validation-report.md").exists(), "غائب")  # التحقق
    check("تقرير الإكمال صادر", (ROOT / "docs/reports/phase-10.7.9-completion-report.md").exists(), "غائب")  # الإكمال

    # ---------- خلاصة معايير القبول (§20 — 20 بنداً) ----------
    section("خلاصة معايير القبول (§20)")  # عنوان
    def doc(rel: str) -> str:  # مساعد قراءة
        return read(rel) or ""  # المحتوى
    section_green = (  # تجميع شروط §22 لـ AC-19
        "transaction.atomic" not in modules_src_all  # لا UoW فعلي
        and persist_items == ["migrations", "models.py", "repositories"]  # بنية كما هي
        and mig_files == ["0001_initial.py"]  # ترحيل وحيد
        and 'db_table = "identity_access_users"' in models_src  # النموذج كما هو
        and settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"]  # الإعدادات كما هي
        and module_py_count == 45  # لا ملفات جديدة
        and domain_pure  # المجال نقي
    )  # نهاية التجميع
    completion = doc("docs/reports/phase-10.7.9-completion-report.md")  # تقرير الإكمال
    ac = {  # خريطة البنود العشرين
        "AC-01 Unit of Work Architecture موثقة": "وحدة عمل واحدة" in doc("docs/architecture/unit-of-work/unit-of-work-architecture-specification.md"),  # UOW-001
        "AC-02 Contract Location محدد": "Application Layer" in doc("docs/architecture/unit-of-work/unit-of-work-contract-specification.md"),  # UOW-002
        "AC-03 Lifecycle محدد": "Discard Uncommitted Changes" in doc("docs/architecture/unit-of-work/unit-of-work-lifecycle-design.md"),  # UOW-003
        "AC-04 Commit/Rollback Ownership واضح": "دون امتلاك Commit مستقل" in doc("docs/architecture/unit-of-work/transaction-ownership-specification.md"),  # UOW-004
        "AC-05 Repository Coordination Strategy مكتملة": "لا يجوز افتراض" in doc("docs/architecture/unit-of-work/repository-coordination-specification.md"),  # UOW-005
        "AC-06 Django Atomic Integration موثقة": "Post-Commit Callbacks" in doc("docs/architecture/unit-of-work/django-atomic-integration-design.md"),  # UOW-006
        "AC-07 Repository Registration Strategy محددة": "طريقة واحدة متسقة" in doc("docs/architecture/unit-of-work/repository-registration-strategy.md"),  # UOW-007
        "AC-08 Change Tracking Strategy موثقة": "حاجة مثبتة" in doc("docs/architecture/unit-of-work/change-tracking-strategy.md"),  # UOW-008
        "AC-09 Identity Map تم تقييمها": "Cache عامة كبديل" in doc("docs/architecture/unit-of-work/identity-map-assessment.md"),  # UOW-009
        "AC-10 Domain Event Collection Strategy واضحة": "Event Bus أو Message Broker" in doc("docs/architecture/unit-of-work/domain-event-collection-strategy.md"),  # UOW-011
        "AC-11 Outbox Integration تم تقييمه": "قبل نجاح Commit" in doc("docs/architecture/unit-of-work/transactional-outbox-integration-assessment.md"),  # UOW-012
        "AC-12 Cross-Context Coordination Rules محددة": "لمجرد وجودها داخل Monolith" in doc("docs/architecture/unit-of-work/cross-context-coordination-rules.md"),  # UOW-013
        "AC-13 Idempotency Responsibility واضحة": "لا توفر Idempotency تلقائياً" in doc("docs/architecture/unit-of-work/idempotency-integration-strategy.md"),  # UOW-014
        "AC-14 Security & Isolation Requirements محددة": "Scope وعمر محددان" in doc("docs/architecture/unit-of-work/security-isolation-requirements.md"),  # UOW-015
        "AC-15 Testing Strategy مكتملة": "TransactionTestCase" in doc("docs/architecture/unit-of-work/unit-of-work-testing-plan.md"),  # UOW-016
        "AC-16 Performance Requirements محددة": "Connection Usage" in doc("docs/architecture/unit-of-work/performance-resource-management.md"),  # UOW-017
        "AC-17 Resource Lifecycle موثق": "Close Unit of Work" in doc("docs/architecture/unit-of-work/unit-of-work-lifecycle-design.md"),  # UOW-003
        "AC-18 ADRs تمت مراجعتها": len([p for p in ADR_FILES if (ROOT / p).exists()]) == 16,  # 16/16
        "AC-19 لا توجد افتراضات معمارية غير معتمدة": section_green,  # §22 مثبت
        "AC-20 موافقة صريحة قبل التنفيذ": "NOT AUTHORIZED" in completion and "PENDING APPROVAL" in completion,  # بوابة §23 بالتقرير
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
    print("✅ خرجات المرحلة 10.7.9 مكتملة ومتسقة — الحالة: SPECIFICATION PENDING APPROVAL (بانتظار اعتماد هندسة Unit of Work)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
