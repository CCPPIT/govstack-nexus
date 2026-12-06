#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.7.8 — Transaction Management Engineering
GOVSTACK NEXUS — MVB-PH10.7.8 (TX-001..020 + ADR-1078-001..019)
الاستخدام: python scripts/validation/validate-phase-10.7.8.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §23 + معايير القبول 22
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

TX_DOCS = [  # الوثائق العشرون: (المسار، المعرف، كلمات اتساق)
    ("docs/architecture/transaction/transaction-architecture-specification.md", "MVB-PH10.7.8-TX-001", ["ACID", "Defines Transaction Boundary", "لا يعتمد Django Transaction API", "حالة جزئية غير متسقة"]),
    ("docs/architecture/transaction/transaction-boundary-design.md", "MVB-PH10.7.8-TX-002", ["Business Use Cases", "منفصلة لكل Repository Method", "معاملات طويلة الأمد", "سبب اختيار كل Transaction Boundary"]),
    ("docs/architecture/transaction/django-atomic-strategy.md", "MVB-PH10.7.8-TX-003", ["transaction.atomic", "transaction.on_commit", "Transaction Framework مخصص", "لا ينبغي تسريبها إلى Domain Layer"]),
    ("docs/architecture/transaction/commit-rollback-specification.md", "MVB-PH10.7.8-TX-004", ["Concurrency Conflict", "Persistence Failure", "Error Translation", "غير صالحة لمتابعة الاستعلامات"]),
    ("docs/architecture/transaction/nested-transaction-strategy.md", "MVB-PH10.7.8-TX-005", ["Savepoint", "إلزامية أم اختيارية", "تقسيم الكود إلى Functions", "أثر Savepoints"]),
    ("docs/architecture/transaction/isolation-level-assessment.md", "MVB-PH10.7.8-TX-006", ["Read Committed", "Repeatable Read", "Serializable", "Write Skew"]),
    ("docs/architecture/transaction/optimistic-concurrency-specification.md", "MVB-PH10.7.8-TX-007", ["Compare-and-Swap", "Version Number", "Conditional Update", "Conflict Detected"]),
    ("docs/architecture/transaction/pessimistic-locking-specification.md", "MVB-PH10.7.8-TX-008", ["select_for_update", "Lock Scope", "Lock Duration", "Deadlock Risk"]),
    ("docs/architecture/transaction/deadlock-prevention-strategy.md", "MVB-PH10.7.8-TX-009", ["ترتيب الحصول على Locks", "Deadlock Frequency", "حد أقصى لعدد المحاولات", "Backoff"]),
    ("docs/architecture/transaction/retry-backoff-specification.md", "MVB-PH10.7.8-TX-010", ["Serialization Failure", "غير Idempotent", "بلا حدود", "Retry محدود"]),
    ("docs/architecture/transaction/external-side-effects-strategy.md", "MVB-PH10.7.8-TX-011", ["نجاح Commit وفشل إرسال الرسالة", "Wait for Network Response", "Payment", "أنظمة حكومية مستقلة"]),
    ("docs/architecture/transaction/on-commit-callback-policy.md", "MVB-PH10.7.8-TX-012", ["on_commit", "تعطلت العملية بعد Commit", "ضماناً أقوى للتسليم", "التسليم الدائم"]),
    ("docs/architecture/transaction/transactional-outbox-assessment.md", "MVB-PH10.7.8-TX-013", ["Outbox Dispatcher", "Delivery Status", "الحاجة الفعلية", "D-20"]),
    ("docs/architecture/transaction/saga-distributed-workflow-assessment.md", "MVB-PH10.7.8-TX-014", ["Compensating Actions", "Saga Pattern", "Distributed Transactions", "حاجة مثبتة"]),
    ("docs/architecture/transaction/transactional-domain-events-specification.md", "MVB-PH10.7.8-TX-015", ["Domain Event Creation", "Domain Event Persistence", "Domain Event Publication", "قبل اعتماد Transaction"]),
    ("docs/architecture/transaction/transaction-security-requirements.md", "MVB-PH10.7.8-TX-016", ["Least Privilege", "No Sensitive Data in Logs", "سجلات Audit المطلوبة قانونياً", "Persistence مستقلاً"]),
    ("docs/architecture/transaction/transaction-performance-requirements.md", "MVB-PH10.7.8-TX-017", ["Lock Wait Time", "Rollback Rate", "Connection Pool Usage", "اختبر الأداء على PostgreSQL"]),
    ("docs/architecture/transaction/transaction-testing-plan.md", "MVB-PH10.7.8-TX-018", ["Atomicity Tests", "Savepoint Tests", "TransactionTestCase", "No Callback after Rollback"]),
    ("docs/architecture/transaction/transaction-observability-specification.md", "MVB-PH10.7.8-TX-019", ["Rollback Reason", "Deadlock Events", "SQL Parameters الحساسة", "Distributed Tracing"]),
    ("docs/architecture/transaction/adr-register.md", "MVB-PH10.7.8-TX-020", ["ADR-1078-001", "ADR-1078-019", "C-21", "D-34"]),
]

ADR_FILES = [  # سلسلة قرارات 10.7.8 الـ 19 بأسمائها المعتمدة
    "docs/decisions/ADR-1078-001-transaction-management-architecture.md",
    "docs/decisions/ADR-1078-002-transaction-boundary-ownership.md",
    "docs/decisions/ADR-1078-003-django-atomic-transaction-strategy.md",
    "docs/decisions/ADR-1078-004-commit-rollback-policy.md",
    "docs/decisions/ADR-1078-005-nested-transactions-savepoints.md",
    "docs/decisions/ADR-1078-006-postgresql-isolation-level.md",
    "docs/decisions/ADR-1078-007-optimistic-concurrency-strategy.md",
    "docs/decisions/ADR-1078-008-pessimistic-locking-strategy.md",
    "docs/decisions/ADR-1078-009-deadlock-prevention-recovery.md",
    "docs/decisions/ADR-1078-010-retry-backoff-policy.md",
    "docs/decisions/ADR-1078-011-external-side-effects-management.md",
    "docs/decisions/ADR-1078-012-on-commit-callback-policy.md",
    "docs/decisions/ADR-1078-013-transactional-outbox-strategy.md",
    "docs/decisions/ADR-1078-014-distributed-workflow-saga-strategy.md",
    "docs/decisions/ADR-1078-015-transactional-domain-events.md",
    "docs/decisions/ADR-1078-016-transaction-security.md",
    "docs/decisions/ADR-1078-017-transaction-performance-monitoring.md",
    "docs/decisions/ADR-1078-018-transaction-testing-strategy.md",
    "docs/decisions/ADR-1078-019-transaction-observability.md",
]
ADR_SECTIONS = [  # أقسام السلسلة العشرة — §19 يضيف المخاطر صراحة إلى العناصر المطلوبة
    "## السياق",  # Context (مطلوب)
    "## بيان المشكلة",  # Problem Statement (مطلوب)
    "## محددات القرار",  # امتداد السلسلة
    "## البدائل",  # Options Considered (مطلوب)
    "## القرار المقترح",  # Decision (مطلوب)
    "## العواقب",  # Consequences (مطلوب)
    "## المخاطر",  # Risks (مطلوب §19 حرفياً)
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
    print("تدقيق المرحلة 10.7.8 — Transaction Management Engineering")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] الوثائق العشرون ----------
    section("1) وثائق المواصفة العشرون (TX-001..TX-020)")  # عنوان
    for rel, doc_id, keywords in TX_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-1078 ----------
    section("2) سلسلة قرارات ADR-1078-001..019 (الأقسام العشرة)")  # عنوان
    for rel in ADR_FILES:  # المرور على الـ 19
        content = read(rel)  # المحتوى
        name = Path(rel).stem  # الاسم
        check(f"موجود: {name}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام عشرة: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", "Proposed — Pending Approval" in content, "حالة خاطئة")  # البوابة §24
    referenced_ids = set(re.findall(r"ADR-1078-\d{3}", "".join(read(rel) or "" for rel, _, _ in TX_DOCS)))  # معرفات داخل وثائق TX
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-1078 في وثائق TX يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    check("سلسلة ADR مكتملة 19 ملفاً", len([p for p in ADR_FILES if (ROOT / p).exists()]) == 19, "عدد ناقص")  # الاكتمال

    # ---------- [3] قيود §23 والفحص المعماري (تشغيل فعلي) ----------
    section("3) قيود §23 — لا بنية معاملات فعلية ولا تغيير قاعدة بيانات")  # عنوان
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    check("لا transaction.atomic في كود الوحدات (لا Transaction Manager فعلي)", "transaction.atomic" not in modules_src_all and "from django.db import transaction" not in modules_src_all, "أثر تنفيذ")  # §23
    settings_src_all = "".join((ROOT / "apps/backend/config/settings" / f).read_text(encoding="utf-8") for f in ["base.py", "development.py", "production.py", "testing.py"])  # نصوص الإعدادات
    check("لا ATOMIC_REQUESTS ولا تغيير إعدادات معاملات", "ATOMIC_REQUESTS" not in settings_src_all, "إعداد متغير")  # §23
    persist_dir = ROOT / "apps/backend/modules/identity_access/infrastructure/persistence"  # مجلد Persistence
    persist_items = sorted(p.name for p in persist_dir.iterdir() if not p.name.startswith("__") and p.suffix != ".pyc")  # العناصر
    check("لا جداول Outbox ولا mappers/ ولا queries/ (بنية persistence كما هي)", persist_items == ["migrations", "models.py", "repositories"], f"الحالة: {persist_items}")  # §23
    module_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # عدد ملفات الوحدات
    check("صفر ملفات بايثون جديدة في الوحدات (المكمل: 45)", module_py_count == 45, f"الحالة: {module_py_count}")  # §23
    mig_files = [p.name for p in (persist_dir / "migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو (لا Migrations مصرح بها)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §23
    models_src = read("apps/backend/modules/identity_access/infrastructure/persistence/models.py") or ""  # النموذج الوحيد
    check("لا نماذج ORM جديدة (UserModel كما هو)", 'db_table = "identity_access_users"' in models_src and "class UserModel" in models_src, "نموذج متغير")  # §23
    settings_dir = ROOT / "apps/backend/config/settings"  # مجلد الإعدادات
    settings_files = sorted(p.name for p in settings_dir.glob("*.py") if p.name != "__pycache__")  # الملفات
    check("وحدات الإعدادات كما هي (لا Database Changes)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"], f"الحالة: {settings_files}")  # §23
    domain_files = list((ROOT / "apps/backend/modules/identity_access/domain").rglob("*.py"))  # ملفات المجال
    domain_src_all = "".join(f.read_text(encoding="utf-8") for f in domain_files)  # نصوص المجال
    domain_pure = all(("django" not in f.read_text(encoding="utf-8")) and ("mapper" not in f.read_text(encoding="utf-8").lower()) and ("transaction" not in f.read_text(encoding="utf-8").lower()) for f in domain_files)  # نقاء المجال من ORM وMapper وTransaction API (بدلالة مدققات 10.7.5/6/7)
    check("استقلالية المجال مستمرة (صفر Django وMapper وtransaction في domain/)", domain_pure and len(domain_files) > 0, "تسريب محتمل")  # §3.2
    check("صفر tenant في الوحدات", "tenant" not in modules_src_all.lower(), "ذكر tenant")  # §23
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص المعماري
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل الفعلي
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # النتيجة

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # سجل القرارات
    check("التسوية C-21 موثقة (استراتيجية المعاملات الذرية)", "C-21" in dec, "ناقصة")  # C-21
    check("المؤجل D-34 موثق (بنية المعاملات الفعلية)", "D-34" in dec, "ناقص")  # D-34
    check("تقرير التحقق صادر", (ROOT / "docs/validation/phase-10.7.8-validation-report.md").exists(), "غائب")  # التحقق
    check("تقرير الإكمال صادر", (ROOT / "docs/reports/phase-10.7.8-completion-report.md").exists(), "غائب")  # الإكمال

    # ---------- خلاصة معايير القبول (§21 — 22 بنداً) ----------
    section("خلاصة معايير القبول (§21)")  # عنوان
    def doc(rel: str) -> str:  # مساعد قراءة
        return read(rel) or ""  # المحتوى
    section_green = (  # تجميع شروط §23 لـ AC-21
        "transaction.atomic" not in modules_src_all  # لا تنفيذ معاملات
        and "ATOMIC_REQUESTS" not in settings_src_all  # لا إعدادات معاملات
        and persist_items == ["migrations", "models.py", "repositories"]  # بنية كما هي
        and mig_files == ["0001_initial.py"]  # ترحيل وحيد
        and 'db_table = "identity_access_users"' in models_src  # النموذج كما هو
        and settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"]  # الإعدادات كما هي
        and module_py_count == 45  # لا ملفات جديدة
        and domain_pure  # المجال نقي
    )  # نهاية التجميع
    completion = doc("docs/reports/phase-10.7.8-completion-report.md")  # تقرير الإكمال
    ac = {  # خريطة البنود الثانية والعشرين
        "AC-01 Transaction Architecture موثقة": "Defines Transaction Boundary" in doc("docs/architecture/transaction/transaction-architecture-specification.md"),  # TX-001
        "AC-02 Transaction Boundary Ownership محدد": "Business Use Cases" in doc("docs/architecture/transaction/transaction-boundary-design.md"),  # TX-002
        "AC-03 Django Atomic Strategy واضحة": "Transaction Framework مخصص" in doc("docs/architecture/transaction/django-atomic-strategy.md"),  # TX-003
        "AC-04 Commit/Rollback Semantics محددة": "Concurrency Conflict" in doc("docs/architecture/transaction/commit-rollback-specification.md"),  # TX-004
        "AC-05 Nested Transactions Strategy موثقة": "Savepoint" in doc("docs/architecture/transaction/nested-transaction-strategy.md"),  # TX-005
        "AC-06 Isolation Level Assessment مكتمل": "Write Skew" in doc("docs/architecture/transaction/isolation-level-assessment.md"),  # TX-006
        "AC-07 Optimistic Concurrency Strategy محددة": "Compare-and-Swap" in doc("docs/architecture/transaction/optimistic-concurrency-specification.md"),  # TX-007
        "AC-08 Pessimistic Locking Policy واضحة": "select_for_update" in doc("docs/architecture/transaction/pessimistic-locking-specification.md"),  # TX-008
        "AC-09 Deadlock Strategy موثقة": "ترتيب الحصول على Locks" in doc("docs/architecture/transaction/deadlock-prevention-strategy.md"),  # TX-009
        "AC-10 Retry Policy محددة": "Serialization Failure" in doc("docs/architecture/transaction/retry-backoff-specification.md"),  # TX-010
        "AC-11 External Side Effects Strategy واضحة": "Wait for Network Response" in doc("docs/architecture/transaction/external-side-effects-strategy.md"),  # TX-011
        "AC-12 On-Commit Policy موثقة": "ضماناً أقوى للتسليم" in doc("docs/architecture/transaction/on-commit-callback-policy.md"),  # TX-012
        "AC-13 Outbox Pattern تم تقييمه": "Outbox Dispatcher" in doc("docs/architecture/transaction/transactional-outbox-assessment.md"),  # TX-013
        "AC-14 Distributed Workflow Strategy تم تقييمها": "Compensating Actions" in doc("docs/architecture/transaction/saga-distributed-workflow-assessment.md"),  # TX-014
        "AC-15 Domain Events Consistency موثقة": "قبل اعتماد Transaction" in doc("docs/architecture/transaction/transactional-domain-events-specification.md"),  # TX-015
        "AC-16 Security Requirements محددة": "سجلات Audit المطلوبة قانونياً" in doc("docs/architecture/transaction/transaction-security-requirements.md"),  # TX-016
        "AC-17 Performance Requirements محددة": "Connection Pool Usage" in doc("docs/architecture/transaction/transaction-performance-requirements.md"),  # TX-017
        "AC-18 Transaction Testing Strategy مكتملة": "TransactionTestCase" in doc("docs/architecture/transaction/transaction-testing-plan.md"),  # TX-018
        "AC-19 Observability Requirements محددة": "Rollback Reason" in doc("docs/architecture/transaction/transaction-observability-specification.md"),  # TX-019
        "AC-20 ADRs تمت مراجعتها": len([p for p in ADR_FILES if (ROOT / p).exists()]) == 19,  # 19/19
        "AC-21 لا توجد افتراضات غير معتمدة": section_green,  # §23 مثبت
        "AC-22 موافقة صريحة قبل التنفيذ": "NOT AUTHORIZED" in completion and "PENDING APPROVAL" in completion,  # بوابة §24 بالتقرير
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
    print("✅ خرجات المرحلة 10.7.8 مكتملة ومتسقة — الحالة: SPECIFICATION PENDING APPROVAL (بانتظار اعتماد هندسة المعاملات)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
