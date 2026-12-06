#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.7.2 — PostgreSQL Integration Planning
GOVSTACK NEXUS — MVB-PH10.7.2 (PG-001..015 + ADR-1072-001..014)
الاستخدام: python scripts/validation/validate-phase-10.7.2.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §19 + معايير القبول 17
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

PG_DOCS = [  # الوثائق الخمس عشرة: (المسار، المعرف، كلمات اتساق)
    ("docs/architecture/postgresql/postgresql-integration-architecture.md", "MVB-PH10.7.2-PG-001", ["Domain → Application → Infrastructure → PostgreSQL", "{module}_*", "10.7.2.2", "PG-015"]),
    ("docs/architecture/postgresql/version-compatibility-report.md", "MVB-PH10.7.2-PG-002", ["PostgreSQL 14", "psycopg", "D-23", "PG 16", "§3.2"]),
    ("docs/architecture/postgresql/environment-strategy.md", "MVB-PH10.7.2-PG-003", ["development.py", "testing.py", "production.py", "Staging", "C-15", "D-24"]),
    ("docs/architecture/postgresql/connectivity-specification.md", "MVB-PH10.7.2-PG-004", ["host", "SSL", ".env.example", "SELECT 1"]),
    ("docs/architecture/postgresql/security-specification.md", "MVB-PH10.7.2-PG-005", ["Superuser", "§6.3", "§6.4", "TLS"]),
    ("docs/architecture/postgresql/roles-permissions-matrix.md", "MVB-PH10.7.2-PG-006", ["Application Role", "Migration Role", "Backup Role", "Superuser"]),
    ("docs/architecture/postgresql/connection-pooling-decision.md", "MVB-PH10.7.2-PG-007", ["PgBouncer", "CONN_MAX_AGE", "D-25", "Celery"]),
    ("docs/architecture/postgresql/migration-governance.md", "MVB-PH10.7.2-PG-008", ["§8.1", "§8.2", "§8.3", "ADR-1071-010", "0001_initial"]),
    ("docs/architecture/postgresql/backup-recovery-strategy.md", "MVB-PH10.7.2-PG-009", ["PITR", "RPO", "RTO", "§9.3"]),
    ("docs/architecture/postgresql/rpo-rto-requirements.md", "MVB-PH10.7.2-PG-010", ["15 دقيقة", "4 ساعات", "D-26", "غير معتمدة"]),
    ("docs/architecture/postgresql/observability-specification.md", "MVB-PH10.7.2-PG-011", ["Deadlocks", "عتبات", "§10.3", "DOC-09"]),
    ("docs/architecture/postgresql/multi-tenancy-evaluation.md", "MVB-PH10.7.2-PG-012", ["Shared Database", "Separate Schemas", "D-22", "D-27", "مستأجر واحد"]),
    ("docs/architecture/postgresql/data-residency-requirements.md", "MVB-PH10.7.2-PG-013", ["السيادة", "D-28", "الاختصاصات"]),
    ("docs/architecture/postgresql/adr-package.md", "MVB-PH10.7.2-PG-014", ["ADR-1072-001", "ADR-1072-014", "Approval Status"]),
    ("docs/architecture/postgresql/acceptance-report.md", "MVB-PH10.7.2-PG-015", ["PENDING APPROVAL", "NOT STARTED", "NOT AUTHORIZED", "10.7.2.10"]),
]

ADR_FILES = [  # سلسلة قرارات 10.7.2 الـ 14 بالأسماء المُشار إليها فعلياً في الوثائق
    "docs/decisions/ADR-1072-001-postgresql-version-selection.md",
    "docs/decisions/ADR-1072-002-database-environment-strategy.md",
    "docs/decisions/ADR-1072-003-local-vs-docker.md",
    "docs/decisions/ADR-1072-004-database-connection-strategy.md",
    "docs/decisions/ADR-1072-005-database-roles-permissions.md",
    "docs/decisions/ADR-1072-006-tls-encryption-requirements.md",
    "docs/decisions/ADR-1072-007-connection-pooling-strategy.md",
    "docs/decisions/ADR-1072-008-migration-governance.md",
    "docs/decisions/ADR-1072-009-backup-recovery-strategy.md",
    "docs/decisions/ADR-1072-010-rpo-rto-requirements.md",
    "docs/decisions/ADR-1072-011-database-observability.md",
    "docs/decisions/ADR-1072-012-multi-tenancy-strategy.md",
    "docs/decisions/ADR-1072-013-data-residency-sovereignty.md",
    "docs/decisions/ADR-1072-014-postgresql-performance-strategy.md",
]
ADR_SECTIONS = [  # الأقسام التسعة المحددة للمواصفة §15
    "## السياق",  # Context
    "## بيان المشكلة",  # Problem Statement
    "## محددات القرار",  # Decision Drivers
    "## البدائل المدروسة",  # Considered Alternatives
    "## القرار المقترح",  # Proposed Decision
    "## العواقب",  # Consequences
    "## الأثر الأمني",  # Security Impact
    "## الأثر التشغيلي",  # Operational Impact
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
    print("تدقيق المرحلة 10.7.2 — PostgreSQL Integration Planning")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] الوثائق الخمس عشرة ----------
    section("1) وثائق التخطيط الخمس عشرة (PG-001..PG-015)")  # عنوان
    for rel, doc_id, keywords in PG_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-1072 ----------
    section("2) سلسلة قرارات ADR-1072-001..014 (الأقسام التسعة)")  # عنوان
    for rel in ADR_FILES:  # المرور على الـ 14
        content = read(rel)  # المحتوى
        name = Path(rel).stem  # الاسم
        check(f"موجود: {name}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام تسعة: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", "Proposed — Pending Approval" in content, "حالة خاطئة")  # البوابة §20
    referenced: set[str] = set()  # إشارات ADR داخل وثائق PG
    for rel, _, _ in PG_DOCS:  # المرور
        referenced |= set(re.findall(r"ADR-1072-\d{3}-[a-z-]+\.md", read(rel) or ""))  # الاستخراج
    missing_refs = [r for r in sorted(referenced) if not (ROOT / "docs/decisions" / r).exists()]  # المفقودة
    check("كل إشارة ADR في وثائق PG تحل لملف موجود", not missing_refs, f"مفقود: {missing_refs}")  # الحل
    check("سلسلة ADR مكتملة 14 ملفاً", len([p for p in ADR_FILES if (ROOT / p).exists()]) == 14, "عدد ناقص")  # الاكتمال

    # ---------- [3] قيود §19 والفحص المعماري (تشغيل فعلي) ----------
    section("3) قيود §19 — لا تغييرات قاعدة بيانات غير مصرح بها")  # عنوان
    settings_dir = ROOT / "apps/backend/config/settings"  # مجلد الإعدادات
    settings_files = sorted(p.name for p in settings_dir.glob("*.py") if p.name != "__pycache__")  # الملفات
    check("وحدات الإعدادات الأربع كما هي (لا وحدة Staging غير مصرح بها)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"], f"الحالة: {settings_files}")  # §19
    testing_src = read("apps/backend/config/settings/testing.py") or ""  # إعدادات الاختبار
    check("محرك الاختبار لم يُبدَّل صمتاً (SQLite كما هو — C-15)", "django.db.backends.sqlite3" in testing_src, "محرك متغير")  # §4.3
    mig_dir = ROOT / "apps/backend/modules/identity_access/infrastructure/persistence/migrations"  # مجلد الترحيلات
    mig_files = [p.name for p in mig_dir.glob("*.py") if p.name != "__init__.py"] if mig_dir.exists() else []  # الملفات
    check("ملف ترحيل واحد كما هو (لا Migrations مصرح بها)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §19
    models_src = read("apps/backend/modules/identity_access/infrastructure/persistence/models.py") or ""  # النموذج
    check("جدول identity_access_users لم يتغير (لا Models جديدة)", 'db_table = "identity_access_users"' in models_src, "غياب الربط")  # §19
    pyproject = read("apps/backend/pyproject.toml") or ""  # الاعتماديات
    check("لا تجمّع خارجي مضاف للاعتماديات (لا PgBouncer)", "pgbouncer" not in pyproject.lower(), "اعتماد جديد")  # D-25
    env_example = read(".env.example")  # نموذج المتغيرات
    check("‎.env.example موجود يوثق أسماء المتغيرات", env_example is not None, "غائب")  # §5.3
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص المعماري
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل الفعلي
    check("فاحص طبقات الباك إند يمر (حدود Domain↔PostgreSQL قائمة §2.1)", result.returncode == 0, result.stdout[-120:])  # النتيجة

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # سجل القرارات
    check("التسوية C-15 موثقة (SQLite/PostgreSQL)", "C-15" in dec, "ناقصة")  # C-15
    check("D-22 محدثة بالتقييم (10.7.2)", "تقييم 10.7.2" in dec, "غير محدثة")  # D-22
    check("المؤجلات D-23..D-28 مسجلة", all(f"D-{n}" in dec for n in range(23, 29)), "ناقصة")  # الست
    check("تقرير التحقق صادر", (ROOT / "docs/validation/phase-10.7.2-validation-report.md").exists(), "غائب")  # التحقق
    check("تقرير الإكمال صادر", (ROOT / "docs/reports/phase-10.7.2-completion-report.md").exists(), "غائب")  # الإكمال

    # ---------- خلاصة معايير القبول (§17 — 17 بنداً) ----------
    section("خلاصة معايير القبول (§17)")  # عنوان
    def doc(rel: str) -> str:  # مساعد قراءة
        return read(rel) or ""  # المحتوى
    ac = {  # خريطة البنود السبعة عشر
        "AC-01 معايير اختيار الإصدار موثقة": "PG 16" in doc("docs/architecture/postgresql/version-compatibility-report.md") and "D-23" in doc("docs/architecture/postgresql/version-compatibility-report.md"),  # PG-002
        "AC-02 تدقيق توافق Django/PostgreSQL مخطط": "قائمة التدقيق الثمانية" in doc("docs/architecture/postgresql/version-compatibility-report.md"),  # 10.7.2.2
        "AC-03 البيئات معرفة": "Staging" in doc("docs/architecture/postgresql/environment-strategy.md"),  # PG-003
        "AC-04 استراتيجية بيئة التطوير موثقة": "Docker" in doc("docs/architecture/postgresql/environment-strategy.md"),  # §4.2
        "AC-05 عزل بيئة الاختبار معرف": "C-15" in doc("docs/architecture/postgresql/environment-strategy.md"),  # §4.3
        "AC-06 متطلبات الاتصال موثقة": "§5.1" in doc("docs/architecture/postgresql/connectivity-specification.md") or "تدفق الاتصال" in doc("docs/architecture/postgresql/connectivity-specification.md"),  # PG-004
        "AC-07 متطلبات الأمن موثقة": "Superuser" in doc("docs/architecture/postgresql/security-specification.md"),  # PG-005
        "AC-08 الأدوار والصلاحيات محددة": "Migration Role" in doc("docs/architecture/postgresql/roles-permissions-matrix.md"),  # PG-006
        "AC-09 استراتيجية التجمّع مقيّمة": "PgBouncer" in doc("docs/architecture/postgresql/connection-pooling-decision.md"),  # PG-007
        "AC-10 حوكمة Migrations موثقة": "§8.3" in doc("docs/architecture/postgresql/migration-governance.md"),  # PG-008
        "AC-11 متطلبات النسخ معرفة": "PITR" in doc("docs/architecture/postgresql/backup-recovery-strategy.md"),  # PG-009
        "AC-12 RPO/RTO محددة للاعتماد": "D-26" in doc("docs/architecture/postgresql/rpo-rto-requirements.md"),  # PG-010
        "AC-13 متطلبات الرصد موثقة": "Deadlocks" in doc("docs/architecture/postgresql/observability-specification.md"),  # PG-011
        "AC-14 بدائل التعددية مقيّمة": "Separate Schemas" in doc("docs/architecture/postgresql/multi-tenancy-evaluation.md"),  # PG-012
        "AC-15 حدود ملكية البيانات موثقة": "{module}_*" in doc("docs/architecture/postgresql/postgresql-integration-architecture.md"),  # PG-001
        "AC-16 ADRs المطلوبة مراجعة": len([p for p in ADR_FILES if (ROOT / p).exists()]) == 14,  # PG-014
        "AC-17 لا تغييرات قاعدة غير مصرح بها": settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"] and mig_files == ["0001_initial.py"],  # §19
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
    print("✅ خرجات المرحلة 10.7.2 مكتملة ومتسقة — الحالة: PLANNING PENDING APPROVAL (بانتظار اعتماد حزمة PostgreSQL)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
