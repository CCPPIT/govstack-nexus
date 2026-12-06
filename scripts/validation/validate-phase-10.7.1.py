#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.7.1 — Infrastructure Architecture Review
GOVSTACK NEXUS — MVB-PH10.7.1 (DOC-01..16 + ADR-1071-001..011)
الاستخدام: python scripts/validation/validate-phase-10.7.1.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + القيود الصلبة §21 + معايير القبول 17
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

INFRA_DOCS = [  # الوثائق الست عشرة: (المسار، المعرف، كلمات اتساق)
    ("docs/architecture/infrastructure/infrastructure-architecture-review.md", "MVB-PH10.7.1-DOC-01", ["AR-001", "AR-015", "الخيار A (Django atomic)", "البنية التحتية الأربع", "ADR-1071-001-infrastructure-style"]),
    ("docs/architecture/infrastructure/dependency-boundary-spec.md", "MVB-PH10.7.1-DOC-02", ["Dependency Direction", "المصفوفة", "الاتجاه النقائي"]),
    ("docs/architecture/infrastructure/data-ownership-model.md", "MVB-PH10.7.1-DOC-03", ["{module}_*", "D-22", "identity_access"]),
    ("docs/architecture/infrastructure/postgresql-architecture-decision.md", "MVB-PH10.7.1-DOC-04", ["PostgreSQL — قاعدة واحدة", "D-22", "10.7.2", "psycopg"]),
    ("docs/architecture/infrastructure/django-orm-isolation.md", "MVB-PH10.7.1-DOC-05", ["القواعد الثماني", "UserModel", "Query Performance"]),
    ("docs/architecture/infrastructure/repository-strategy.md", "MVB-PH10.7.1-DOC-06", ["Selective Repository", "Query Services", "مسؤوليات المستودع السبع", "ADR-1071-005"]),
    ("docs/architecture/infrastructure/domain-mapping-strategy.md", "MVB-PH10.7.1-DOC-07", ["Selective Mapping", "C-14", "Mapper الستة", "ADR-1071-006"]),
    ("docs/architecture/infrastructure/transaction-strategy.md", "MVB-PH10.7.1-DOC-08", ["Audit", "Atomicity مشتركة", "لا معاملة مفتوحة", "ADR-1071-007"]),
    ("docs/architecture/infrastructure/unit-of-work-decision.md", "MVB-PH10.7.1-DOC-09", ["Option A", "Option C", "Fakes", "ADR-1071-008"]),
    ("docs/architecture/infrastructure/query-architecture.md", "MVB-PH10.7.1-DOC-10", ["Read DTO", "CQRS", "ADR-1071-009"]),
    ("docs/architecture/infrastructure/migration-governance.md", "MVB-PH10.7.1-DOC-11", ["Backfill", "Locking", "MIGRATION_MODULES", "ADR-1071-010"]),
    ("docs/architecture/infrastructure/external-adapter-architecture.md", "MVB-PH10.7.1-DOC-12", ["Port", "Timeouts", "Correlation", "ADR-1071-011"]),
    ("docs/architecture/infrastructure/security-review.md", "MVB-PH10.7.1-DOC-13", ["Multi-Tenancy", "D-22", "Secret Management"]),
    ("docs/architecture/infrastructure/architecture-risk-register.md", "MVB-PH10.7.1-DOC-14", ["R-01", "R-09", "ORM Leakage"]),
    ("docs/architecture/infrastructure/adr-registry.md", "MVB-PH10.7.1-DOC-15", ["ADR-1071-001-infrastructure-style", "السلسلتين", "Proposed"]),
    ("docs/architecture/infrastructure/architecture-review-report.md", "MVB-PH10.7.1-DOC-16", ["10.7.2", "Proposed", "Architecture Baseline"]),
]

ADR_FILES = [  # سلسلة قرارات 10.7.1 الـ 11 بالأسماء المُشار إليها فعلياً في الوثائق
    "docs/decisions/ADR-1071-001-infrastructure-style.md",
    "docs/decisions/ADR-1071-002-data-ownership.md",
    "docs/decisions/ADR-1071-003-postgresql-deployment.md",
    "docs/decisions/ADR-1071-004-orm-isolation.md",
    "docs/decisions/ADR-1071-005-repository-strategy.md",
    "docs/decisions/ADR-1071-006-domain-mapping.md",
    "docs/decisions/ADR-1071-007-transaction-management.md",
    "docs/decisions/ADR-1071-008-unit-of-work.md",
    "docs/decisions/ADR-1071-009-query-services.md",
    "docs/decisions/ADR-1071-010-migration-governance.md",
    "docs/decisions/ADR-1071-011-external-adapters.md",
]
ADR_SECTIONS = ["## السياق", "## المشكلة", "## الخيارات", "## القرار", "## المبرر", "## العواقب", "## الحالة", "## الاعتماد"]  # الأقسام الثمانية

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
    print("تدقيق المرحلة 10.7.1 — Infrastructure Architecture Review")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] الوثائق الست عشرة ----------
    section("1) وثائق البنية التحتية الست عشرة (DOC-01..DOC-16)")  # عنوان
    for rel, doc_id, keywords in INFRA_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-1071 ----------
    section("2) سلسلة قرارات ADR-1071-001..011")  # عنوان
    for rel in ADR_FILES:  # المرور على الـ 11
        content = read(rel)  # المحتوى
        name = Path(rel).stem  # الاسم
        check(f"موجود: {name}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام ثمانية: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"الحالة Proposed غير معتمد: {name}", "Proposed" in content and "غير معتمد بعد" in content, "حالة خاطئة")  # البوابة §22
    # حل إشارات ADR داخل وثائق البنية التحتية (إسناد ثنائي الاتجاه)
    referenced: set[str] = set()  # المجموعة
    for rel, _, _ in INFRA_DOCS:  # المرور
        content = read(rel) or ""  # المحتوى
        referenced |= set(re.findall(r"ADR-1071-\d{3}-[a-z-]+\.md", content))  # الاستخراج
    missing_refs = [r for r in sorted(referenced) if not (ROOT / "docs/decisions" / r).exists()]  # المفقودة
    check("كل إشارة ADR في الوثائق تحل لملف موجود", not missing_refs, f"مفقود: {missing_refs}")  # الحل
    check("سلسلة ADR مكتملة 11 ملفاً", len([p for p in ADR_FILES if (ROOT / p).exists()]) == 11, "عدد ناقص")  # الاكتمال

    # ---------- [3] القيود الصلبة §21 والفحص المعماري (تشغيل فعلي) ----------
    section("3) القيود الصلبة §21 والفحص المعماري")  # عنوان
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # السكربت المعماري
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل الفعلي
    check("فاحص طبقات الباك إند يمر (صفر مخالفات — الباك إند لم يُمس)", result.returncode == 0, result.stdout[-120:])  # النتيجة
    mig_dir = ROOT / "apps/backend/modules/identity_access/infrastructure/persistence/migrations"  # مجلد الترحيلات
    mig_files = [p.name for p in mig_dir.glob("*.py") if p.name != "__init__.py"] if mig_dir.exists() else []  # الملفات
    check("ملف ترحيل واحد كما هو (0001_initial — لا تغيير §21)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # القيد
    models_src = read("apps/backend/modules/identity_access/infrastructure/persistence/models.py") or ""  # النموذج
    check("جدول identity_access_users لم يتغير", 'db_table = "identity_access_users"' in models_src, "غياب الربط")  # الملكية
    repo_src = read("apps/backend/modules/identity_access/infrastructure/persistence/repositories/django_user_repository.py") or ""  # المستودع
    check("المستودع المرجعي بالترجمة الحقلية موجود (Selective Mapping القائم — C-14)", "get_by_email" in repo_src, "المستودع متغير")  # C-14

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # سجل القرارات
    check("التسوية C-14 موثقة (الفصل الكامل القائم)", "C-14" in dec, "ناقصة")  # C-14
    check("القرار المؤجل D-22 موثق (→ 10.7.2)", "D-22" in dec, "ناقص")  # D-22
    check("تقرير التحقق صادر", (ROOT / "docs/validation/phase-10.7.1-validation-report.md").exists(), "غائب")  # تقرير التحقق
    check("تقرير الإكمال صادر", (ROOT / "docs/reports/phase-10.7.1-completion-report.md").exists(), "غائب")  # تقرير الإكمال

    # ---------- خلاصة معايير القبول (§20 — 17 بنداً) ----------
    section("خلاصة معايير القبول (§20)")  # عنوان
    def doc(rel: str) -> str:  # مساعد قراءة
        return read(rel) or ""  # المحتوى
    ac = {  # خريطة البنود السبعة عشر
        "AC-01 مراجعة المعمارية السابقة": "AR-001" in doc("docs/architecture/infrastructure/infrastructure-architecture-review.md") and "AR-015" in doc("docs/architecture/infrastructure/infrastructure-architecture-review.md"),  # DOC-01
        "AC-02 حدود البنية التحتية": "البنية التحتية الأربع" in doc("docs/architecture/infrastructure/infrastructure-architecture-review.md"),  # DOC-01 §5
        "AC-03 اتجاه الاعتماديات": "Dependency Direction" in doc("docs/architecture/infrastructure/dependency-boundary-spec.md"),  # DOC-02
        "AC-04 ملكية البيانات": "{module}_*" in doc("docs/architecture/infrastructure/data-ownership-model.md"),  # DOC-03
        "AC-05 استراتيجية PostgreSQL": "PostgreSQL — قاعدة واحدة" in doc("docs/architecture/infrastructure/postgresql-architecture-decision.md"),  # DOC-04
        "AC-06 قواعد عزل ORM": "القواعد الثماني" in doc("docs/architecture/infrastructure/django-orm-isolation.md"),  # DOC-05
        "AC-07 استراتيجية المستودعات": "Selective Repository" in doc("docs/architecture/infrastructure/repository-strategy.md"),  # DOC-06
        "AC-08 استراتيجية الـ Mapping": "C-14" in doc("docs/architecture/infrastructure/domain-mapping-strategy.md"),  # DOC-07
        "AC-09 حدود المعاملات": "Begin Transaction" in doc("docs/architecture/infrastructure/transaction-strategy.md"),  # DOC-08
        "AC-10 قرار Unit of Work": "الخيار A" in doc("docs/architecture/infrastructure/infrastructure-architecture-review.md") and "Option A" in doc("docs/architecture/infrastructure/unit-of-work-decision.md"),  # DOC-01 §6 + DOC-09
        "AC-11 استراتيجية الاستعلامات": "Read DTO" in doc("docs/architecture/infrastructure/query-architecture.md"),  # DOC-10
        "AC-12 حوكمة Migrations": "Backward Compatibility" in doc("docs/architecture/infrastructure/migration-governance.md"),  # DOC-11
        "AC-13 Adapters الخارجية": "Port" in doc("docs/architecture/infrastructure/external-adapter-architecture.md"),  # DOC-12
        "AC-14 مراجعة الأمن": "Multi-Tenancy" in doc("docs/architecture/infrastructure/security-review.md"),  # DOC-13
        "AC-15 سجل المخاطر": "R-09" in doc("docs/architecture/infrastructure/architecture-risk-register.md"),  # DOC-14
        "AC-16 تسجيل قرارات ADR": len([p for p in ADR_FILES if (ROOT / p).exists()]) == 11,  # 11 ملفاً
        "AC-17 تقرير المراجعة": "Architecture Baseline" in doc("docs/architecture/infrastructure/architecture-review-report.md"),  # DOC-16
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
    print("✅ خرجات المرحلة 10.7.1 مكتملة ومتسقة — الحالة: READY FOR APPROVAL (بانتظار اعتماد Architecture Baseline)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
