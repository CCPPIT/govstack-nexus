#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.7.11 — Data Integrity & Concurrency Engineering
GOVSTACK NEXUS — MVB-PH10.7.11 (DI-001..022 + ADR-10711-001..019)
الاستخدام: python scripts/validation/validate-phase-10.7.11.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §26 + معايير القبول 26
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

DI_DOCS = [  # وثائق 10.7.11 الاثنتان والعشرون: (المسار، المعرف، كلمات اتساق)
    ("docs/architecture/data-integrity/data-integrity-architecture.md", "MVB-PH10.7.11-DI-001", ["Defense in Depth", "الحد الأخير للسلامة", "لا امتداد معاملة", "DATABASE CONSTRAINTS"]),
    ("docs/architecture/data-integrity/domain-invariants-specification.md", "MVB-PH10.7.11-DI-002", ["Aggregate Root behavior", "متطلبات المنتج وDDD", "غير مضبوطة", "idempotency بالرفض الصريح"]),
    ("docs/architecture/data-integrity/database-constraint-specification.md", "MVB-PH10.7.11-DI-003", ["NULL بديلاً عن حالة أعمال", "تقييم أثر البيانات القائمة", "تصميم الترحيل", "اعتماد صريح"]),
    ("docs/architecture/data-integrity/primary-key-strategy.md", "MVB-PH10.7.11-DI-004", ["UUID pk (uuid4) في UserModel", "ADR-1073-004", "دون افتراض شامل", "Big Integer"]),
    ("docs/architecture/data-integrity/referential-integrity-specification.md", "MVB-PH10.7.11-DI-005", ["تقييم الامتثال يجب أن يرجع لطلب موجود", "PROTECT", "دورة حياة الأعمال ومتطلبات الاحتفاظ", "Referential Integrity"]),
    ("docs/architecture/data-integrity/unique-constraint-specification.md", "MVB-PH10.7.11-DI-006", ["قبل إدراج أحدهما", "نطاق التفرد", "إدراج-شرطي هشاً", "إعادة تشغيل Idempotent"]),
    ("docs/architecture/data-integrity/check-constraint-specification.md", "MVB-PH10.7.11-DI-007", ["ثابت حقيقي", "لا قواعد إجرائية مؤقتة", "خط الدفاع الأخير", "حوكمة الإضافة الست"]),
    ("docs/architecture/data-integrity/optimistic-locking-specification.md", "MVB-PH10.7.11-DI-008", ["version = 4", "صفر صفوف", "تعارض تزامن لا نجاحاً صامتاً", "ليست قاعدة شاملة معتمدة"]),
    ("docs/architecture/data-integrity/pessimistic-locking-specification.md", "MVB-PH10.7.11-DI-009", ["select_for_update", "لا يصرح بالتنفيذ", "استدعاءات HTTP خارجية", "ترتيب القفل"]),
    ("docs/architecture/data-integrity/race-condition-prevention-specification.md", "MVB-PH10.7.11-DI-010", ["آخر سعة متاحة", "تحديثات شرطية", "قراءة القيمة الحالية", "آلية ذرية أو معاملية"]),
    ("docs/architecture/data-integrity/idempotency-specification.md", "MVB-PH10.7.11-DI-011", ["IDEMPOTENCY KEY", "RETURN STORED", "غير مصرح به في مرحلة التخطيط", "حمولة مختلفة"]),
    ("docs/architecture/data-integrity/isolation-level-specification.md", "MVB-PH10.7.11-DI-012", ["Read Committed", "Repeatable Read", "Serializable", "لا بالافتراض"]),
    ("docs/architecture/data-integrity/deadlock-recovery-specification.md", "MVB-PH10.7.11-DI-013", ["ترتيب متسق", "Serialization failure", "يُعاد", "الآثار الجانبية المكررة"]),
    ("docs/architecture/data-integrity/state-transition-integrity-specification.md", "MVB-PH10.7.11-DI-014", ["CHANGES_REQUESTED", "ليس آلة حالة نهائية معتمدة", "الفاعل ونتيجة الانتقال", "رفض الانتقالات غير الصالحة"]),
    ("docs/architecture/data-integrity/delete-retention-specification.md", "MVB-PH10.7.11-DI-015", ["Soft Delete", "سيادة البيانات", "حلاً تلقائياً", "Retention"]),
    ("docs/architecture/data-integrity/auditability-specification.md", "MVB-PH10.7.11-DI-016", ["Previous state", "Correlation ID", "من التعديل غير المصرح به", "موافقة حوكمة منفصلة"]),
    ("docs/architecture/data-integrity/error-translation-specification.md", "MVB-PH10.7.11-DI-017", ["IntegrityError", "Unique Conflict", "Concurrency Conflict", "دون كشف"]),
    ("docs/architecture/data-integrity/concurrency-testing-strategy.md", "MVB-PH10.7.11-DI-018", ["Lost updates", "حمولة مختلفة", "غير كافية", "TransactionTestCase"]),
    ("docs/architecture/data-integrity/integrity-testing-strategy.md", "MVB-PH10.7.11-DI-019", ["انتقالات الحالة", "قيود التفرد", "ترجمة أخطاء الاستمرارية", "باختبارات الوحدة العادية وحدها"]),
    ("docs/architecture/data-integrity/performance-reliability-assessment.md", "MVB-PH10.7.11-DI-020", ["Deadlock frequency", "Constraint-check overhead", "Connection pool pressure", "الأولوية للصحة"]),
    ("docs/architecture/data-integrity/security-review.md", "MVB-PH10.7.11-DI-021", ["مفاتيح Idempotency", "عبث سجلات التدقيق", "أثناء إعادة المحاولات", "يراجعان معاً"]),
    ("docs/architecture/data-integrity/adr-register.md", "MVB-PH10.7.11-DI-022", ["ADR-10711-001", "ADR-10711-019", "C-24", "D-37"]),
]

ADR_FILES = [  # سلسلة قرارات 10.7.11 الـ 19 بأسمائها المعتمدة
    "docs/decisions/ADR-10711-001-data-integrity-architecture.md",
    "docs/decisions/ADR-10711-002-domain-invariant-enforcement.md",
    "docs/decisions/ADR-10711-003-database-constraint-strategy.md",
    "docs/decisions/ADR-10711-004-primary-key-strategy.md",
    "docs/decisions/ADR-10711-005-foreign-key-referential-integrity.md",
    "docs/decisions/ADR-10711-006-unique-constraint-strategy.md",
    "docs/decisions/ADR-10711-007-check-constraint-strategy.md",
    "docs/decisions/ADR-10711-008-optimistic-locking-strategy.md",
    "docs/decisions/ADR-10711-009-pessimistic-locking-strategy.md",
    "docs/decisions/ADR-10711-010-race-condition-prevention.md",
    "docs/decisions/ADR-10711-011-idempotency-architecture.md",
    "docs/decisions/ADR-10711-012-transaction-isolation-strategy.md",
    "docs/decisions/ADR-10711-013-deadlock-prevention-recovery.md",
    "docs/decisions/ADR-10711-014-state-transition-integrity.md",
    "docs/decisions/ADR-10711-015-deletion-retention-strategy.md",
    "docs/decisions/ADR-10711-016-auditability-change-history.md",
    "docs/decisions/ADR-10711-017-persistence-error-translation.md",
    "docs/decisions/ADR-10711-018-concurrency-testing-strategy.md",
    "docs/decisions/ADR-10711-019-retry-recovery-strategy.md",
]
ADR_SECTIONS = [  # أقسام السلسلة الإحدى عشرة — §22 يضيف متطلبات الاختبار حرفياً إلى العناصر المطلوبة
    "## السياق",  # Context (مطلوب)
    "## بيان المشكلة",  # Problem (مطلوب)
    "## محددات القرار",  # امتداد السلسلة
    "## البدائل",  # Alternatives (مطلوب)
    "## القرار المقترح",  # Proposed decision (مطلوب)
    "## العواقب",  # Consequences (مطلوب)
    "## المخاطر",  # امتداد السلسلة
    "## الأثر الأمني",  # Security implications (مطلوب)
    "## الأثر الأدائي",  # Performance implications (مطلوب)
    "## متطلبات الاختبار",  # Testing requirements (مطلوب §22 حرفياً)
    "## حالة الاعتماد",  # Approval status (مطلوب)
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
    print("تدقيق المرحلة 10.7.11 — Data Integrity & Concurrency Engineering")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق DI الاثنتان والعشرون ----------
    section("1) وثائق المواصفة الاثنتان والعشرون (DI-001..DI-022)")  # عنوان
    for rel, doc_id, keywords in DI_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-10711 ----------
    section("2) سلسلة قرارات ADR-10711-001..019 (الأقسام الإحدى عشرة)")  # عنوان
    for rel in ADR_FILES:  # المرور على الـ 19
        content = read(rel)  # المحتوى
        name = Path(rel).stem  # الاسم
        check(f"موجود: {name}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام إحدى عشرة: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", "Proposed — Pending Approval" in content, "حالة خاطئة")  # البوابة §27
    referenced_ids = set(re.findall(r"ADR-10711-\d{3}", "".join(read(rel) or "" for rel, _, _ in DI_DOCS)))  # معرفات داخل وثائق DI
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-10711 في وثائق DI يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    check("سلسلة ADR مكتملة 19 ملفاً", len([p for p in ADR_FILES if (ROOT / p).exists()]) == 19, "عدد ناقص")  # الاكتمال
    check("مراس القفل والإصدار موجود (PM-014)", (ROOT / "docs/architecture/persistence-model/concurrency-versioning-specification.md").exists(), "غائبة")  # المرساة

    # ---------- [3] قيود §26 والفحص المعماري (تشغيل فعلي) ----------
    section("3) قيود §26 — لا سلامة أو تزامن فعلي ولا نموذج/قيد/ترحيلة متغيرة")  # عنوان
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    check("لا Locking Mechanisms فعلية (صفر select_for_update)", "select_for_update" not in modules_src_all, "أثر تنفيذ")  # §26
    check("لا بنية Idempotency فعلية (صفر مفاتيح وIdempotencyKey)", "idempotency_key" not in modules_src_all.lower() and "IdempotencyKey" not in modules_src_all, "أثر بنية")  # §26
    check("لا أعمدة إصدار تفاؤلي فعلية (صفر version بالحقل)", "version = models" not in modules_src_all, "أثر نموذج")  # §26
    check("لا جداول Audit (لا class Audit) ولا تعديل تنفيذ المعاملات (صفر atomic)", "class Audit" not in modules_src_all and "transaction.atomic" not in modules_src_all, "أثر بنية")  # §26 — (تعبير Audit في docstring أحداث المجال القائم ليس بنية)
    persist_dir = ROOT / "apps/backend/modules/identity_access/infrastructure/persistence"  # مجلد Persistence
    persist_items = sorted(p.name for p in persist_dir.iterdir() if not p.name.startswith("__") and p.suffix != ".pyc")  # العناصر
    check("لا حزمة جديدة (بنية كما هي)", persist_items == ["migrations", "models.py", "repositories"], f"الحالة: {persist_items}")  # §26
    module_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # عدد ملفات الوحدات
    check("صفر ملفات بايثون جديدة في الوحدات (المكمل: 45)", module_py_count == 45, f"الحالة: {module_py_count}")  # §26
    mig_files = [p.name for p in (persist_dir / "migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو (لا Migration Execution)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §26
    models_src = read("apps/backend/modules/identity_access/infrastructure/persistence/models.py") or ""  # النموذج الوحيد
    check("لا ORM Model Changes (UserModel كما هو بPK UUID)", 'db_table = "identity_access_users"' in models_src and "UUIDField" in models_src, "نموذج متغير")  # §26
    settings_dir = ROOT / "apps/backend/config/settings"  # مجلد الإعدادات
    settings_files = sorted(p.name for p in settings_dir.glob("*.py") if p.name != "__pycache__")  # الملفات
    settings_src_all = "".join((settings_dir / f).read_text(encoding="utf-8") for f in ["base.py", "development.py", "production.py", "testing.py"])  # نصوص الإعدادات
    check("لا تعديل PostgreSQL Configuration (الإعدادات كما هي)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"] and "ATOMIC_REQUESTS" not in settings_src_all, "إعداد متغير")  # §26
    domain_files = list((ROOT / "apps/backend/modules/identity_access/domain").rglob("*.py"))  # ملفات المجال
    domain_pure = all(("django" not in f.read_text(encoding="utf-8")) and ("mapper" not in f.read_text(encoding="utf-8").lower()) and ("transaction" not in f.read_text(encoding="utf-8").lower()) and ("unit of work" not in f.read_text(encoding="utf-8").lower()) and ("queryset" not in f.read_text(encoding="utf-8").lower()) for f in domain_files)  # نقاء المجال (بدلالة مدققات 10.7.5..10)
    check("استقلالية المجال مستمرة (صفر Django وMapper وTransaction وUoW وQuerySet في domain/)", domain_pure and len(domain_files) > 0, "تسريب محتمل")  # §4.3
    check("صفر tenant في الوحدات", "tenant" not in modules_src_all.lower(), "ذكر tenant")  # §26
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص المعماري
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل الفعلي
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # النتيجة

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # سجل القرارات
    check("التسوية C-24 موثقة (Defense in Depth)", "C-24" in dec, "ناقصة")  # C-24
    check("المؤجل D-37 موثق (بنية السلامة والتزامن الفعلية)", "D-37" in dec, "ناقص")  # D-37
    check("تقرير التحقق صادر", (ROOT / "docs/validation/phase-10.7.11-validation-report.md").exists(), "غائب")  # التحقق
    check("تقرير الإكمال صادر", (ROOT / "docs/reports/phase-10.7.11-completion-report.md").exists(), "غائب")  # الإكمال

    # ---------- خلاصة معايير القبول (§24 — 26 بنداً) ----------
    section("خلاصة معايير القبول (§24)")  # عنوان
    def doc(rel: str) -> str:  # مساعد قراءة
        return read(rel) or ""  # المحتوى
    section_green = (  # تجميع شروط §26 لـ AC-25
        "select_for_update" not in modules_src_all  # لا أقفال فعلية
        and "class Audit" not in modules_src_all  # لا جداول تدقيق
        and persist_items == ["migrations", "models.py", "repositories"]  # بنية كما هي
        and mig_files == ["0001_initial.py"]  # ترحيل وحيد
        and 'db_table = "identity_access_users"' in models_src  # النموذج كما هو
        and settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"]  # الإعدادات كما هي
        and module_py_count == 45  # لا ملفات جديدة
        and domain_pure  # المجال نقي
    )  # نهاية التجميع
    completion = doc("docs/reports/phase-10.7.11-completion-report.md")  # تقرير الإكمال
    ac = {  # خريطة البنود الستة والعشرين
        "AC-01 Data Integrity Architecture موثقة": "Defense in Depth" in doc("docs/architecture/data-integrity/data-integrity-architecture.md"),  # DI-001
        "AC-02 مسؤوليات المجال والاستمرارية منفصلة": "لا تستبدل سلوك المجال" in doc("docs/architecture/data-integrity/data-integrity-architecture.md"),  # DI-001/002
        "AC-03 Domain invariants معرفة وموثقة": "متطلبات المنتج وDDD" in doc("docs/architecture/data-integrity/domain-invariants-specification.md"),  # DI-002
        "AC-04 Database constraint strategy معرفة": "حوكمة إضافة القيود الست" in doc("docs/architecture/data-integrity/database-constraint-specification.md"),  # DI-003
        "AC-05 Primary key strategy مقيَّمة": "UUID pk (uuid4) في UserModel" in doc("docs/architecture/data-integrity/primary-key-strategy.md"),  # DI-004
        "AC-06 Foreign-key/referential behavior محدد": "دورة حياة الأعمال ومتطلبات الاحتفاظ" in doc("docs/architecture/data-integrity/referential-integrity-specification.md"),  # DI-005
        "AC-07 Unique constraint requirements موثقة": "قبل إدراج أحدهما" in doc("docs/architecture/data-integrity/unique-constraint-specification.md"),  # DI-006
        "AC-08 Check constraint requirements موثقة": "ثابت حقيقي" in doc("docs/architecture/data-integrity/check-constraint-specification.md"),  # DI-007
        "AC-09 Nullability rules معرفة": "NULL بديلاً عن حالة أعمال" in doc("docs/architecture/data-integrity/database-constraint-specification.md"),  # DI-003 §5.5
        "AC-10 Optimistic locking strategy موثقة": "تعارض تزامن لا نجاحاً صامتاً" in doc("docs/architecture/data-integrity/optimistic-locking-specification.md"),  # DI-008
        "AC-11 Pessimistic locking strategy موثقة": "select_for_update" in doc("docs/architecture/data-integrity/pessimistic-locking-specification.md"),  # DI-009
        "AC-12 Race conditions ومنعها معرفة": "آلية ذرية أو معاملية" in doc("docs/architecture/data-integrity/race-condition-prevention-specification.md"),  # DI-010
        "AC-13 Idempotency requirements معرفة": "غير مصرح به في مرحلة التخطيط" in doc("docs/architecture/data-integrity/idempotency-specification.md"),  # DI-011
        "AC-14 Transaction isolation مقيَّمة": "لا بالافتراض" in doc("docs/architecture/data-integrity/isolation-level-specification.md"),  # DI-012
        "AC-15 Deadlock prevention/recovery موثقة": "الآثار الجانبية المكررة" in doc("docs/architecture/data-integrity/deadlock-recovery-specification.md"),  # DI-013
        "AC-16 State transition integrity محددة": "ليس آلة حالة نهائية معتمدة" in doc("docs/architecture/data-integrity/state-transition-integrity-specification.md"),  # DI-014
        "AC-17 Deletion/retention policies مقيَّمة": "حلاً تلقائياً" in doc("docs/architecture/data-integrity/delete-retention-specification.md"),  # DI-015
        "AC-18 Auditability requirements موثقة": "موافقة حوكمة منفصلة" in doc("docs/architecture/data-integrity/auditability-specification.md"),  # DI-016
        "AC-19 Database error translation معرفة": "Unique Conflict" in doc("docs/architecture/data-integrity/error-translation-specification.md"),  # DI-017
        "AC-20 Concurrency testing strategy مؤسسة": "TransactionTestCase" in doc("docs/architecture/data-integrity/concurrency-testing-strategy.md"),  # DI-018
        "AC-21 PostgreSQL-specific testing معرفة": "غير كافية" in doc("docs/architecture/data-integrity/concurrency-testing-strategy.md"),  # §19.5 حرفياً
        "AC-22 Performance/reliability impacts مقيَّمة": "الأولوية للصحة" in doc("docs/architecture/data-integrity/performance-reliability-assessment.md"),  # DI-020
        "AC-23 Security requirements مراجعة": "يراجعان معاً" in doc("docs/architecture/data-integrity/security-review.md"),  # DI-021
        "AC-24 ADRs مراجعة وحالاتها مسجلة": len([p for p in ADR_FILES if (ROOT / p).exists()]) == 19,  # 19/19
        "AC-25 لا تغييرات قاعدة/مستودع غير مصرح بها": section_green,  # §26 مثبت
        "AC-26 الإكمال مراجع وموافَق عليه رسمياً": "PENDING APPROVAL" in completion and "NOT AUTHORIZED" in completion,  # بوابة §27 بالتقرير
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
    print("✅ خرجات المرحلة 10.7.11 مكتملة ومتسقة — الحالة: SPECIFICATION PENDING APPROVAL (بانتظار اعتماد سلامة البيانات والتزامن)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
