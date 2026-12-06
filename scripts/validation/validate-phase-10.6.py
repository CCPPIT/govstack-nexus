#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.6 — Domain & Application Layer Validation
GOVSTACK NEXUS — MVB-PH10.6 (DA-017)
الاستخدام: python scripts/validation/validate-phase-10.6.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + فحص معماري ممتد فعلياً + معايير القبول 19
============================================================================
"""
import subprocess  # تشغيل الفاحص المعماري فعلياً
import sys  # رمز الخروج
from pathlib import Path  # المسارات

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

SPEC_DOCS = [  # الوثائق الست عشرة: (المسار، المعرف، كلمات اتساق)
    ("docs/architecture/domain/ddd-strategy.md", "MVB-PH10.6-DOC-01", ["Government Digital Service Engineering", "ValueObject", "AggregateRoot", "User.register"]),
    ("docs/architecture/domain/domain-classification.md", "MVB-PH10.6-DOC-02", ["Core Candidate", "Generic Candidate", "C-12"]),
    ("docs/architecture/domain/bounded-context-catalog.md", "MVB-PH10.6-DOC-03", ["Identity & Access", "UserRepository", "UC-IA-001"]),
    ("docs/architecture/domain/context-map.md", "MVB-PH10.6-DOC-04", ["Public Contracts", "Domain Events", "Anti-Corruption", "D-20"]),
    ("docs/architecture/domain/ubiquitous-language.md", "MVB-PH10.6-DOC-05", ["EmailAddress", "pending_activation", "المرشحة"]),
    ("docs/architecture/domain/domain-modeling-standards.md", "MVB-PH10.6-DOC-06", ["frozen=True", "utc_now", "دون تشغيل Django"]),
    ("docs/architecture/domain/aggregate-standards.md", "MVB-PH10.6-DOC-07", ["register_event", "collect_events", "بالمعرّف"]),
    ("docs/architecture/domain/invariants-catalog.md", "MVB-PH10.6-DOC-08", ["INV-IA-01", "INV-IA-06", "pending_activation"]),
    ("docs/architecture/domain/application-layer-spec.md", "MVB-PH10.6-DOC-09", ["NexusError", "422", "Multi-Tenancy"]),
    ("docs/architecture/domain/use-case-catalog.md", "MVB-PH10.6-DOC-10", ["UC-SD-001", "UC-MK-001", "متطلبات المنتج"]),
    ("docs/architecture/domain/command-query-contracts.md", "MVB-PH10.6-DOC-11", ["frozen", "GetUserQuery", "حقن عبر الباني", "D-21"]),
    ("docs/architecture/domain/repository-contracts.md", "MVB-PH10.6-DOC-12", ["exists_by_email", "QuerySet", "Generic Repository"]),
    ("docs/architecture/domain/domain-events-catalog.md", "MVB-PH10.6-DOC-13", ["UserRegisteredEvent", "Idempotency", "Integration Event", "Outbox"]),
    ("docs/architecture/domain/transaction-strategy.md", "MVB-PH10.6-DOC-14", ["Handler.handle", "select_for_update", "خارج"]),
    ("docs/architecture/domain/dependency-rules.md", "MVB-PH10.6-DOC-15", ["دوران الوحدات", "النواة المشتركة", "validate-backend-layers"]),
    ("docs/architecture/domain/testing-spec.md", "MVB-PH10.6-DOC-16", ["دون Django أو PostgreSQL", "Fakes", "AST"]),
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
    """فاصل بصري."""
    print(f"\n[{title}]")  # العنوان

def main() -> int:  # الرئيسية
    """تنفيذ مجموعات الفحص وخلاصة AC."""
    print("=" * 64)  # فاصل
    print("تدقيق المرحلة 10.6 — Domain & Application Layer (DA-001..017)")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] الوثائق الست عشرة ----------
    section("1) وثائق المواصفات الست عشرة (DA-001..DA-016)")  # عنوان
    for rel, doc_id, keywords in SPEC_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] الفحص المعماري الممتد (تشغيل فعلي) ----------
    section("2) الفحص المعماري الممتد (تشغيل فعلي)")  # عنوان
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # السكربت الممتد
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل الفعلي
    check("فاحص الحدود الممتد يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # النتيجة
    script_src = script.read_text(encoding="utf-8") if script.exists() else ""  # مصدره
    check("كشف دوران الوحدات منفذ بالسكربت", "detect_module_cycles" in script_src, "غائب")  # الامتداد 1
    check("اتجاه النواة المشتركة منفذ بالسكربت", "check_shared_direction" in script_src, "غائب")  # الامتداد 2
    graph_tests = ROOT / "apps/backend/tests/architecture/test_module_graph.py"  # اختبارات الرسم
    check("اختبار دوران الوحدات موجود", graph_tests.exists() and "test_no_circular_module_dependencies" in graph_tests.read_text(encoding="utf-8"), "غائب")  # pytest 1
    check("اختبار اتجاه النواة موجود", graph_tests.exists() and "test_shared_kernel_does_not_depend_on_modules" in graph_tests.read_text(encoding="utf-8"), "غائب")  # pytest 2

    # ---------- [3] الأساسات المرجعية الموثقة (مطابقة كود ↔ فهرس) ----------
    section("3) مطابقة الفهارس مع الكود المرجعي")  # عنوان
    base_src = read("apps/backend/shared/domain/base.py") or ""  # النواة
    check("أساسات النواة موثقة في DA-001", all(c in base_src for c in ("ValueObject", "Entity", "AggregateRoot", "DomainEvent")), "أساس ناقص")  # DOC-01
    events_src = read("apps/backend/modules/identity_access/domain/events/user_events.py") or ""  # الأحداث
    catalog = read("docs/architecture/domain/domain-events-catalog.md") or ""  # الفهرس
    check("حدثا المجال في الفهرس مطابقان للكود", "UserRegisteredEvent" in events_src and "UserRegisteredEvent" in catalog and "UserActivatedEvent" in catalog, "عدم تطابق")  # DA-013
    repo_src = read("apps/backend/modules/identity_access/domain/repositories/user_repository.py") or ""  # العقد
    repo_doc = read("docs/architecture/domain/repository-contracts.md") or ""  # الموثق
    check("عمليات عقد المستودع مطابقة للفهرس", all(op in repo_src and op in repo_doc for op in ("add", "get_by_id", "get_by_email", "exists_by_email")), "عدم تطابق")  # DA-012
    invariants = read("docs/architecture/domain/invariants-catalog.md") or ""  # الثوابت
    check("فهرس الثوابت يغطي السياسة والبريد والاسم والحالة", all(k in invariants for k in ("PasswordPolicy", "EmailAddress", "FullName", "UserStatus")), "ناقص")  # DA-008
    status_src = read("apps/backend/modules/identity_access/domain/enums/user_status.py") or ""  # الحالات
    check("حالات دورة الحياة مطابقة للقاموس", all(s in status_src for s in ("pending_activation", "active", "suspended", "deactivated")), "عدم تطابق")  # DA-005

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # السجل
    check("التسويات C-12/C-13 موثقة", "C-12" in dec and "C-13" in dec, "ناقصة")  # §22 التوثيق
    check("قرارا D-20/D-21 موثقان", "D-20" in dec and "D-21" in dec, "ناقصان")  # المؤجل
    check("تقرير التحقق صادر", (ROOT / "docs/validation/phase-10.6-validation-report.md").exists(), "غائب")  # DA-017
    check("تقرير الإكمال صادر", (ROOT / "docs/reports/phase-10.6-completion-report.md").exists(), "غائب")  # البوابة

    # ---------- خلاصة معايير القبول (§20 — 19 بنداً) ----------
    section("خلاصة معايير القبول (§20)")  # عنوان
    report = read("docs/validation/phase-10.6-validation-report.md") or ""  # التقرير
    ac = {  # خريطة البنود التسعة عشر
        "AC-01 تحديد Domain Strategy": (ROOT / "docs/architecture/domain/ddd-strategy.md").exists(),  # DA-001
        "AC-02 مراجعة Classification": "فرضية" in (read("docs/architecture/domain/domain-classification.md") or ""),  # DA-002
        "AC-03 حدود السياقات": (ROOT / "docs/architecture/domain/bounded-context-catalog.md").exists(),  # DA-003
        "AC-04 Context Map": (ROOT / "docs/architecture/domain/context-map.md").exists(),  # DA-004
        "AC-05 قاموس اللغة": (ROOT / "docs/architecture/domain/ubiquitous-language.md").exists(),  # DA-005
        "AC-06 معايير النمذجة": (ROOT / "docs/architecture/domain/domain-modeling-standards.md").exists(),  # DA-006
        "AC-07 قواعد التجمعات": (ROOT / "docs/architecture/domain/aggregate-standards.md").exists(),  # DA-007
        "AC-08 فهرس الثوابت": "INV-IA-06" in (read("docs/architecture/domain/invariants-catalog.md") or ""),  # DA-008
        "AC-09 مسؤوليات Application": (ROOT / "docs/architecture/domain/application-layer-spec.md").exists(),  # DA-009
        "AC-10 معايير Use Cases": (ROOT / "docs/architecture/domain/use-case-catalog.md").exists(),  # DA-010
        "AC-11 Command/Query Strategy": "CQRS" in (read("docs/architecture/domain/command-query-contracts.md") or ""),  # DA-011
        "AC-12 عقود المستودعات": (ROOT / "docs/architecture/domain/repository-contracts.md").exists(),  # DA-012
        "AC-13 استراتيجية الأحداث": (ROOT / "docs/architecture/domain/domain-events-catalog.md").exists(),  # DA-013
        "AC-14 حدود المعاملات": (ROOT / "docs/architecture/domain/transaction-strategy.md").exists(),  # DA-014
        "AC-15 قواعد الاعتماد": result.returncode == 0,  # DA-015 — مفروضة آلياً
        "AC-16 تصميم Architecture Tests": (ROOT / "apps/backend/tests/architecture/test_module_graph.py").exists(),  # DA-016
        "AC-17 مراجعة أمن Application": "Multi-Tenancy" in (read("docs/architecture/domain/application-layer-spec.md") or ""),  # §15
        "AC-18 توثيق القرارات والقيود": "D-20" in (read("docs/architecture/repository/repository-decisions.md") or ""),  # §17/§22
        "AC-19 تقرير التحقق": (ROOT / "docs/validation/phase-10.6-validation-report.md").exists(),  # DA-017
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
    print("✅ خرجات المرحلة 10.6 مكتملة ومتسقة — الحالة: READY FOR APPROVAL (جاهزة للاعتماد)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
