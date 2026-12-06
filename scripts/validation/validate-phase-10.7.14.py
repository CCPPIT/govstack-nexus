#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.7.14 — Infrastructure Security Audit
GOVSTACK NEXUS — MVB-PH10.7.14 (ISA-001..025 + ADR-10714-001..022)
الاستخدام: python scripts/validation/validate-phase-10.7.14.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §30 + معايير القبول 27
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

ISA_DOCS = [  # وثائق 10.7.14 الخمس والعشرون: (المسار، المعرف، كلمات اتساق)
    ("docs/architecture/security-audit/infrastructure-security-architecture.md", "MVB-PH10.7.14-ISA-001", ["كل حد بنية", "لا تفويضه لمكوّن أمني واحد", "SECURITY MONITORING"]),
    ("docs/architecture/security-audit/security-principles-specification.md", "MVB-PH10.7.14-ISA-002", ["Privacy by Design", "Fail Securely", "Separation of Duties", "Complete Mediation", "Zero Trust"]),
    ("docs/architecture/security-audit/threat-model.md", "MVB-PH10.7.14-ISA-003", ["STRIDE", "Elevation of Privilege", "SECURITY APPROVAL", "لكل أصل مالك وتصنيف ومتطلبات حماية وسياسة احتفاظ"]),
    ("docs/architecture/security-audit/asset-inventory.md", "MVB-PH10.7.14-ISA-004", ["مفاتيح التشفير", "أرشيف النسخ الاحتياطية", "Restricted"]),
    ("docs/architecture/security-audit/database-security-specification.md", "MVB-PH10.7.14-ISA-005", ["superuser وقت تشغيل التطبيق", "Django ORM يقلل بعض مخاطر SQL Injection الشائعة لكنه لا يلغيها", "ليست مكشوفة-عامياً"]),
    ("docs/architecture/security-audit/persistence-security-specification.md", "MVB-PH10.7.14-ISA-006", ["Mass Assignment", "لا تفترض أبداً أن حقلاً آمن للتحديث", "فلتر الواجهة الأمامية ليس حداً أمنياً"]),
    ("docs/architecture/security-audit/tenant-isolation-security-assessment.md", "MVB-PH10.7.14-ISA-007", ["organization_id أو tenant_id", "النهائي غير محسوم", "Database-per-tenant"]),
    ("docs/architecture/security-audit/external-integration-security.md", "MVB-PH10.7.14-ISA-008", ["SSRF", "خدمة metadata", "استثناءات معتمدة-صراحة"]),
    ("docs/architecture/security-audit/object-storage-security.md", "MVB-PH10.7.14-ISA-009", ["private-بالتقصير", "لا تعامل مفاتيح الكائنات كتخويل", "متوافق-S3"]),
    ("docs/architecture/security-audit/cache-security.md", "MVB-PH10.7.14-ISA-010", ["tenant:{tenant_id}:user:{user_id}:permissions:v1", "تسميم التخزين المؤقت", "لا يتجاوز متطلبات التخويل الحالية"]),
    ("docs/architecture/security-audit/network-security-architecture.md", "MVB-PH10.7.14-ISA-011", ["EDGE/INGRESS", "تجنب الوصول العام المباشر لقاعدة البيانات", "وصول طوارئ محكوم"]),
    ("docs/architecture/security-audit/secret-management-specification.md", "MVB-PH10.7.14-ISA-012", ["HashiCorp Vault", "لا حل منتخب", "متغيرات البيئة وحدها لا تعامل استراتيجية أسرار إنتاجية كاملة", "ROTATION/REVOCATION"]),
    ("docs/architecture/security-audit/encryption-architecture.md", "MVB-PH10.7.14-ISA-013", ["مفوَّضة-ولكن-مخترقة", "فصل عن البيانات المشفرة", "مراقبة انتهاء صلاحيتها"]),
    ("docs/architecture/security-audit/backup-security-specification.md", "MVB-PH10.7.14-ISA-014", ["فصل صلاحيات النسخ عن صلاحيات التشغيل", "CONTROLLED RESTORATION TEST", "متطلبات استمرارية الأعمال"]),
    ("docs/architecture/security-audit/configuration-hardening-baseline.md", "MVB-PH10.7.14-ISA-015", ["DEBUG=False", "ALLOWED_HOSTS", "SECURE_SSL_REDIRECT", "بروكسي عكسي"]),
    ("docs/architecture/security-audit/supply-chain-security-specification.md", "MVB-PH10.7.14-ISA-016", ["SCA", "SBOM", "SAST", "الأدوات تنتقى بعد مراجعة توافق وتشغيلية"]),
    ("docs/architecture/security-audit/logging-monitoring-security.md", "MVB-PH10.7.14-ISA-017", ["مقاومة عبث", "Correlation ID", "لا كلمات مرور ولا رموز ولا مفاتيح خاصة"]),
    ("docs/architecture/security-audit/vulnerability-management-policy.md", "MVB-PH10.7.14-ISA-018", ["Critical", "CLOSURE / ACCEPTED RISK", "مالكاً مخولاً ومبرراً وتاريخ مراجعة"]),
    ("docs/architecture/security-audit/security-testing-strategy.md", "MVB-PH10.7.14-ISA-019", ["لا اختبار اختراق مصرح به بهذا المستند التخطيطي", "تخويل صريح مكتوب", "SAST"]),
    ("docs/architecture/security-audit/framework-alignment-assessment.md", "MVB-PH10.7.14-ISA-020", ["NIST Cybersecurity Framework 2.0", "OWASP ASVS", "لا دليل على اعتماد أو امتثال"]),
    ("docs/architecture/security-audit/data-protection-sovereignty-assessment.md", "MVB-PH10.7.14-ISA-021", ["إقامة البيانات", "النقل العابر-للحدود", "سياسة استضافة عالمية موحدة"]),
    ("docs/architecture/security-audit/incident-response-specification.md", "MVB-PH10.7.14-ISA-022", ["DETECT", "ERADICATE", "POST-INCIDENT REVIEW", "مواعيد الإبلاغ تعتمد القوانين المنطبقة"]),
    ("docs/architecture/security-audit/security-risk-register.md", "MVB-PH10.7.14-ISA-023", ["SEC-001", "SEC-012", "مخاطر محتملة لا مخالفات مؤكدة", "تاريخ المراجعة"]),
    ("docs/architecture/security-audit/adr-register.md", "MVB-PH10.7.14-ISA-024", ["ADR-10714-001", "ADR-10714-022", "C-27", "D-40"]),
    ("docs/architecture/security-audit/audit-report.md", "MVB-PH10.7.14-ISA-025", ["NOT STARTED", "NOT AUTHORIZED", "مرشحة لا مؤكدة", "أدلة"]),
]

ADR_FILES = [  # سلسلة قرارات 10.7.14 الاثنتان والعشرون بأسمائها المعتمدة
    "docs/decisions/ADR-10714-001-infrastructure-security-principles.md",
    "docs/decisions/ADR-10714-002-defense-in-depth-strategy.md",
    "docs/decisions/ADR-10714-003-threat-modeling-methodology.md",
    "docs/decisions/ADR-10714-004-database-security-architecture.md",
    "docs/decisions/ADR-10714-005-django-persistence-security.md",
    "docs/decisions/ADR-10714-006-tenant-isolation-security.md",
    "docs/decisions/ADR-10714-007-external-integration-security.md",
    "docs/decisions/ADR-10714-008-object-storage-security.md",
    "docs/decisions/ADR-10714-009-cache-security.md",
    "docs/decisions/ADR-10714-010-network-segmentation-strategy.md",
    "docs/decisions/ADR-10714-011-secret-management-strategy.md",
    "docs/decisions/ADR-10714-012-encryption-architecture.md",
    "docs/decisions/ADR-10714-013-backup-security-strategy.md",
    "docs/decisions/ADR-10714-014-infrastructure-configuration-hardening.md",
    "docs/decisions/ADR-10714-015-dependency-supply-chain-security.md",
    "docs/decisions/ADR-10714-016-logging-security-monitoring.md",
    "docs/decisions/ADR-10714-017-vulnerability-management.md",
    "docs/decisions/ADR-10714-018-security-testing-strategy.md",
    "docs/decisions/ADR-10714-019-security-framework-alignment.md",
    "docs/decisions/ADR-10714-020-data-protection-sovereignty.md",
    "docs/decisions/ADR-10714-021-incident-response-architecture.md",
    "docs/decisions/ADR-10714-022-security-risk-acceptance-governance.md",
]
ADR_SECTIONS = [  # أقسام §26 التسعة المطلوبة + امتدادات السلسلة — §26 لهذه المرحلة يرفع الأثر الأمني والتشغيلي حرفياً
    "## السياق",  # Context (مطلوب)
    "## بيان المشكلة",  # Problem (مطلوب)
    "## محددات القرار",  # امتداد السلسلة
    "## البدائل",  # Alternatives (مطلوب)
    "## القرار المقترح",  # Proposed Decision (مطلوب)
    "## العواقب",  # Consequences (مطلوب)
    "## المخاطر",  # امتداد السلسلة
    "## الأثر الأمني",  # Security Impact (مطلوب)
    "## الأثر التشغيلي",  # Operational Impact (مطلوب)
    "## متطلبات الاختبار",  # Testing Requirements (مطلوب)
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
    print("تدقيق المرحلة 10.7.14 — Infrastructure Security Audit")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق ISA الخمس والعشرون ----------
    section("1) وثائق المواصفة الخمس والعشرون (ISA-001..ISA-025)")  # عنوان
    for rel, doc_id, keywords in ISA_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-10714 ----------
    section("2) سلسلة قرارات ADR-10714-001..022 (الأقسام الإحدى عشرة)")  # عنوان
    for rel in ADR_FILES:  # المرور على الـ 22
        content = read(rel)  # المحتوى
        name = Path(rel).stem  # الاسم
        check(f"موجود: {name}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام إحدى عشرة: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", "Proposed — Pending Approval" in content, "حالة خاطئة")  # البوابة §31
    referenced_ids = set(re.findall(r"ADR-10714-\d{3}", "".join(read(rel) or "" for rel, _, _ in ISA_DOCS)))  # معرفات داخل وثائق ISA
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-10714 في وثائق ISA يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    check("سلسلة ADR مكتملة 22 ملفاً", len([p for p in ADR_FILES if (ROOT / p).exists()]) == 22, "عدد ناقص")  # الاكتمال
    check("مرساة الأمن المعمرة موجودة (REP-011 security-standards)", (ROOT / "docs/architecture/repository/security-standards.md").exists(), "غائبة")  # السلسلة

    # ---------- [3] قيود §30 والفحص المعماري (تشغيل فعلي) ----------
    section("3) قيود §30 — لا اختبار أمني نشط ولا تعديل بنية/مصدر")  # عنوان
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    test_tool_markers = ["bandit", "safety", "pip-audit", "semgrep", "nuclei", "zap", "pentest", "penetration"]  # أدوات/آثار اختبار نشط
    check("لا أدوات أو آثار اختبار أمني نشط بالكود", not any(m in modules_src_all.lower() for m in test_tool_markers), "أثر فحص")  # §30
    security_tools = ["bandit", "safety", "pip-audit", "semgrep", "snyk"]  # أدوات أمنية بالاعتماديات
    pyproject = read("apps/backend/pyproject.toml") or ""  # الاعتماديات
    check("لا أدوات أمنية مثبتة (pyproject كما هو)", not any(t in pyproject for t in security_tools), "أداة مثبتة")  # §30
    persist_dir = ROOT / "apps/backend/modules/identity_access/infrastructure/persistence"  # مجلد Persistence
    persist_items = sorted(p.name for p in persist_dir.iterdir() if not p.name.startswith("__") and p.suffix != ".pyc")  # العناصر
    check("بنية persistence كما هي (لا تعديل مصدر)", persist_items == ["migrations", "models.py", "repositories"], f"الحالة: {persist_items}")  # §30
    module_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # عدد ملفات الوحدات
    check("صفر تعديل كود مصدر (45 ملفاً كما هي)", module_py_count == 45, f"الحالة: {module_py_count}")  # §30
    mig_files = [p.name for p in (persist_dir / "migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §30
    models_src = read("apps/backend/modules/identity_access/infrastructure/persistence/models.py") or ""  # النموذج
    check("النموذج كما هو (لا تغيير مخطط)", 'db_table = "identity_access_users"' in models_src and "UUIDField" in models_src, "نموذج متغير")  # §30
    settings_dir = ROOT / "apps/backend/config/settings"  # الإعدادات
    settings_files = sorted(p.name for p in settings_dir.glob("*.py") if p.name != "__pycache__")  # الملفات
    settings_src_all = "".join((settings_dir / f).read_text(encoding="utf-8") for f in ["base.py", "development.py", "production.py", "testing.py"])  # النصوص
    check("الإعدادات كما هي (لا hardening مطبق ولا TLS/keys متغيرة)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"] and "AWS_" not in settings_src_all and "SECURE_HSTS" in settings_src_all, "إعداد متغير")  # §30 (الخط القائم مستمر)
    check("raw SQL بالوحدات صفر (معلمية ORM حصراً)", ".raw(" not in modules_src_all and "RawSQL" not in modules_src_all, "أثر SQL خام")  # ISA-005 §6.4
    domain_files = list((ROOT / "apps/backend/modules/identity_access/domain").rglob("*.py"))  # ملفات المجال
    domain_pure = all(("django" not in f.read_text(encoding="utf-8")) and ("mapper" not in f.read_text(encoding="utf-8").lower()) and ("transaction" not in f.read_text(encoding="utf-8").lower()) and ("unit of work" not in f.read_text(encoding="utf-8").lower()) and ("queryset" not in f.read_text(encoding="utf-8").lower()) for f in domain_files)  # نقاء المجال (بدلالة مدققات 10.7.5..13)
    check("استقلالية المجال مستمرة (صفر Django وMapper وTransaction وUoW وQuerySet في domain/)", domain_pure and len(domain_files) > 0, "تسريب محتمل")  # حدود §7
    check("صفر tenant في الوحدات", "tenant" not in modules_src_all.lower(), "ذكر tenant")  # §30
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص المعماري
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل الفعلي
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # النتيجة

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # سجل القرارات
    check("التسوية C-27 موثقة (استراتيجية أمن البنية)", "C-27" in dec, "ناقصة")  # C-27
    check("المؤجل D-40 موثق (التنفيذ النشط)", "D-40" in dec, "ناقص")  # D-40
    check("تقرير التحقق صادر", (ROOT / "docs/validation/phase-10.7.14-validation-report.md").exists(), "غائب")  # التحقق
    check("تقرير الإكمال صادر", (ROOT / "docs/reports/phase-10.7.14-completion-report.md").exists(), "غائب")  # الإكمال

    # ---------- خلاصة معايير القبول (§28 — 27 بنداً) ----------
    section("خلاصة معايير القبول (§28)")  # عنوان
    def doc(rel: str) -> str:  # مساعد قراءة
        return read(rel) or ""  # المحتوى
    section_green = (  # تجميع شروط §30 لـ AC-26
        not any(m in modules_src_all.lower() for m in test_tool_markers)  # لا اختبار نشط
        and not any(t in pyproject for t in security_tools)  # لا أدوات
        and module_py_count == 45  # لا تعديل مصدر
        and persist_items == ["migrations", "models.py", "repositories"]  # بنية كما هي
        and mig_files == ["0001_initial.py"]  # ترحيل وحيد
        and 'db_table = "identity_access_users"' in models_src  # النموذج كما هو
        and settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"]  # الإعدادات كما هي
        and domain_pure  # المجال نقي
    )  # نهاية التجميع
    completion = doc("docs/reports/phase-10.7.14-completion-report.md")  # تقرير الإكمال
    ac = {  # خريطة البنود السبعة والعشرين
        "AC-01 مبادئ أمن البنية موثقة": "Privacy by Design" in doc("docs/architecture/security-audit/security-principles-specification.md"),  # ISA-002
        "AC-02 Defense in Depth معرفة": "لا تفويضه لمكوّن أمني واحد" in doc("docs/architecture/security-audit/infrastructure-security-architecture.md"),  # ISA-001
        "AC-03 منهجية النمذجة مقترحة": "STRIDE" in doc("docs/architecture/security-audit/threat-model.md"),  # ISA-003
        "AC-04 الأصول الحرجة محددة": "مفاتيح التشفير" in doc("docs/architecture/security-audit/asset-inventory.md"),  # ISA-004
        "AC-05 حدود الثقة موثقة": "SECURITY APPROVAL" in doc("docs/architecture/security-audit/threat-model.md"),  # ISA-003
        "AC-06 متطلبات أمن PostgreSQL معرفة": "superuser وقت تشغيل التطبيق" in doc("docs/architecture/security-audit/database-security-specification.md"),  # ISA-005
        "AC-07 متطلبات أمن الاستمرارية موثقة": "فلتر الواجهة الأمامية ليس حداً أمنياً" in doc("docs/architecture/security-audit/persistence-security-specification.md"),  # ISA-006
        "AC-08 مخاطر عزل المستأجرين مقيَّمة": "النهائي غير محسوم" in doc("docs/architecture/security-audit/tenant-isolation-security-assessment.md"),  # ISA-007
        "AC-09 متطلبات أمن التكاملات موثقة": "استثناءات معتمدة-صراحة" in doc("docs/architecture/security-audit/external-integration-security.md"),  # ISA-008
        "AC-10 متطلبات أمن التخزين الكائني معرفة": "لا تعامل مفاتيح الكائنات كتخويل" in doc("docs/architecture/security-audit/object-storage-security.md"),  # ISA-009
        "AC-11 متطلبات أمن التخزين المؤقت موثقة": "لا يتجاوز متطلبات التخويل الحالية" in doc("docs/architecture/security-audit/cache-security.md"),  # ISA-010
        "AC-12 معمارية أمن الشبكة مراجعة": "تجنب الوصول العام المباشر لقاعدة البيانات" in doc("docs/architecture/security-audit/network-security-architecture.md"),  # ISA-011
        "AC-13 متطلبات إدارة الأسرار موصفة": "لا حل منتخب" in doc("docs/architecture/security-audit/secret-management-specification.md"),  # ISA-012
        "AC-14 متطلبات التشفير موثقة": "مفوَّضة-ولكن-مخترقة" in doc("docs/architecture/security-audit/encryption-architecture.md"),  # ISA-013
        "AC-15 أمن النسخ والاستعادة مراجع": "فصل صلاحيات النسخ عن صلاحيات التشغيل" in doc("docs/architecture/security-audit/backup-security-specification.md"),  # ISA-014
        "AC-16 متطلبات التهيئة الآمنة معرفة": "SECURE_SSL_REDIRECT" in doc("docs/architecture/security-audit/configuration-hardening-baseline.md"),  # ISA-015
        "AC-17 أمن الاعتماديات وسلسلة التوريد معالج": "SBOM" in doc("docs/architecture/security-audit/supply-chain-security-specification.md"),  # ISA-016
        "AC-18 متطلبات السجلات والمراقبة موثقة": "مقاومة عبث" in doc("docs/architecture/security-audit/logging-monitoring-security.md"),  # ISA-017
        "AC-19 متطلبات إدارة الثغرات معرفة": "مالكاً مخولاً ومبرراً وتاريخ مراجعة" in doc("docs/architecture/security-audit/vulnerability-management-policy.md"),  # ISA-018
        "AC-20 استراتيجية الاختبار الأمني موثقة": "لا اختبار اختراق مصرح به بهذا المستند التخطيطي" in doc("docs/architecture/security-audit/security-testing-strategy.md"),  # ISA-019
        "AC-21 محاذاة الأطر مقيَّمة": "لا دليل على اعتماد أو امتثال" in doc("docs/architecture/security-audit/framework-alignment-assessment.md"),  # ISA-020
        "AC-22 متطلبات سيادة البيانات معالجة": "إقامة البيانات" in doc("docs/architecture/security-audit/data-protection-sovereignty-assessment.md"),  # ISA-021
        "AC-23 متطلبات الاستجابة للحوادث موثقة": "POST-INCIDENT REVIEW" in doc("docs/architecture/security-audit/incident-response-specification.md"),  # ISA-022
        "AC-24 المخاطر الأمنية مسجلة": "SEC-012" in doc("docs/architecture/security-audit/security-risk-register.md"),  # ISA-023
        "AC-25 ADRs مراجعة وحالاتها مسجلة": len([p for p in ADR_FILES if (ROOT / p).exists()]) == 22,  # 22/22
        "AC-26 لا اختبار أمني أو تعديل بنية غير مصرح": section_green,  # §30 مثبت
        "AC-27 الإكمال مراجع وموافَق عليه رسمياً": "PENDING APPROVAL" in completion and "NOT AUTHORIZED" in completion,  # بوابة §31 بالتقرير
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
    print("✅ خرجات المرحلة 10.7.14 مكتملة ومتسقة — الحالة: SPECIFICATION PENDING APPROVAL (بانتظار اعتماد تدقيق أمن البنية التحتية)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
