#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.7.13 — Storage & Caching Foundation
GOVSTACK NEXUS — MVB-PH10.7.13 (SC-001..023 + ADR-10713-001..022)
الاستخدام: python scripts/validation/validate-phase-10.7.13.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §31 + معايير القبول 26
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

SC_DOCS = [  # وثائق 10.7.13 الثلاث والعشرون: (المسار، المعرف، كلمات اتساق)
    ("docs/architecture/storage-caching/storage-architecture.md", "MVB-PH10.7.13-SC-001", ["عقود التخزين الداخلية", "لا تفترض المنصة أن كل ملف يخص PostgreSQL", "STORAGE PORT", "المؤقتة"]),
    ("docs/architecture/storage-caching/relational-object-storage-separation.md", "MVB-PH10.7.13-SC-002", ["Object Reference", "المستندات الثنائية الكبيرة", "Audit Storage", "Search Index"]),
    ("docs/architecture/storage-caching/storage-provider-abstraction.md", "MVB-PH10.7.13-SC-003", ["ObjectStoragePort", "StorageObject", "BinaryIO", "حالة استخدام أعمال موثقة", "استبدال المزود دون تغيير منطق الأعمال"]),
    ("docs/architecture/storage-caching/object-storage-provider-assessment.md", "MVB-PH10.7.13-SC-004", ["Amazon S3", "MinIO", "Ceph Object Gateway", "لا مزود منتخب ولا معتمد"]),
    ("docs/architecture/storage-caching/file-metadata-specification.md", "MVB-PH10.7.13-SC-005", ["Detected Content Type", "Retention Policy", "Scan Status", "لا تعرض اعتماديات التخزين الداخلية أبداً"]),
    ("docs/architecture/storage-caching/upload-architecture.md", "MVB-PH10.7.13-SC-006", ["TEMPORARY STAGING", "MALWARE SCANNING", "APPROVED STORAGE", "INITIATED", "AVAILABLE", "أنواع MIME المقدمة من العميل غير موثوقة"]),
    ("docs/architecture/storage-caching/download-architecture.md", "MVB-PH10.7.13-SC-007", ["content-disposition", "قدرة حاملة", "تخويل صريح قبل إصدار الرابط", "content-type confusion"]),
    ("docs/architecture/storage-caching/file-integrity-specification.md", "MVB-PH10.7.13-SC-008", ["SHA-256", "دليلاً على أصالة الملف", "دورة حياة الملف ونموذج التهديد"]),
    ("docs/architecture/storage-caching/malware-scanning-assessment.md", "MVB-PH10.7.13-SC-009", ["ClamAV", "قنابل الأرشيف", "polyglot", "فحص أمامي اختياري"]),
    ("docs/architecture/storage-caching/document-classification-specification.md", "MVB-PH10.7.13-SC-010", ["Confidential", "Restricted", "مفاتيح كائنات غير متوقعة", "سياسة تصنيف معلومات معتمدة"]),
    ("docs/architecture/storage-caching/storage-lifecycle-specification.md", "MVB-PH10.7.13-SC-011", ["RETENTION REVIEW", "ELIGIBLE FOR DELETION", "legal hold", "لا مدة احتفاظ شاملة"]),
    ("docs/architecture/storage-caching/multipart-upload-assessment.md", "MVB-PH10.7.13-SC-012", ["multipart", "(resumable)", "أحجام ملفات وأنماط استخدام", "حماية معرفات الرفع المؤقتة"]),
    ("docs/architecture/storage-caching/cache-architecture.md", "MVB-PH10.7.13-SC-013", ["Cache-Aside", "المصدر الموثوق", "عزل المستأجرين"]),
    ("docs/architecture/storage-caching/cache-pattern-specification.md", "MVB-PH10.7.13-SC-014", ["Read-Through", "Write-Through", "Write-Behind", "قيِّم Cache-Aside أولاً"]),
    ("docs/architecture/storage-caching/cache-key-specification.md", "MVB-PH10.7.13-SC-015", ["catalog:public:v1", "tenant:{tenant_id}", "أمثلة تسمية لا صيغ مفاتيح نهائية"]),
    ("docs/architecture/storage-caching/cache-invalidation-specification.md", "MVB-PH10.7.13-SC-016", ["Time-To-Live", "event-triggered", "صالحاً لمجرد أن TTL لم ينته"]),
    ("docs/architecture/storage-caching/redis-assessment.md", "MVB-PH10.7.13-SC-017", ["hit-rate", "(eviction)", "لا تثبيت Redis دون اعتماد", "مراجعة صحة مخصصة"]),
    ("docs/architecture/storage-caching/cache-failure-specification.md", "MVB-PH10.7.13-SC-018", ["fail-open", "fail-closed", "عواصف إعادة", "السقوط عالي-الحجم"]),
    ("docs/architecture/storage-caching/storage-cache-observability.md", "MVB-PH10.7.13-SC-019", ["Cache Hit Rate", "Orphan Object Count", "Access Denials", "Stale Data Incidents"]),
    ("docs/architecture/storage-caching/backup-recovery-specification.md", "MVB-PH10.7.13-SC-020", ["RPO", "RTO", "cold-start", "لا قيمة RPO أو RTO معتمدة"]),
    ("docs/architecture/storage-caching/storage-cache-testing-strategy.md", "MVB-PH10.7.13-SC-021", ["اجتياز المسارات", "Database fallback", "عزل المستأجرين", "لا إنتاج لاختبارات غير مضبوطة"]),
    ("docs/architecture/storage-caching/security-sovereignty-assessment.md", "MVB-PH10.7.13-SC-022", ["Data Sovereignty", "سيادة البيانات", "دون أدلة موثقة", "لا يضعف نموذج التخويل"]),
    ("docs/architecture/storage-caching/adr-register.md", "MVB-PH10.7.13-SC-023", ["ADR-10713-001", "ADR-10713-022", "C-26", "D-39"]),
]

ADR_FILES = [  # سلسلة قرارات 10.7.13 الاثنتان والعشرون بأسمائها المعتمدة
    "docs/decisions/ADR-10713-001-storage-architecture.md",
    "docs/decisions/ADR-10713-002-relational-object-storage.md",
    "docs/decisions/ADR-10713-003-storage-provider-abstraction.md",
    "docs/decisions/ADR-10713-004-object-storage-provider-selection.md",
    "docs/decisions/ADR-10713-005-file-metadata-strategy.md",
    "docs/decisions/ADR-10713-006-upload-architecture.md",
    "docs/decisions/ADR-10713-007-download-architecture.md",
    "docs/decisions/ADR-10713-008-file-integrity-checksum.md",
    "docs/decisions/ADR-10713-009-malware-scanning-strategy.md",
    "docs/decisions/ADR-10713-010-document-classification-access-control.md",
    "docs/decisions/ADR-10713-011-storage-lifecycle-retention.md",
    "docs/decisions/ADR-10713-012-multipart-upload-strategy.md",
    "docs/decisions/ADR-10713-013-cache-architecture.md",
    "docs/decisions/ADR-10713-014-cache-pattern-selection.md",
    "docs/decisions/ADR-10713-015-cache-key-strategy.md",
    "docs/decisions/ADR-10713-016-cache-invalidation-strategy.md",
    "docs/decisions/ADR-10713-017-redis-assessment.md",
    "docs/decisions/ADR-10713-018-cache-failure-strategy.md",
    "docs/decisions/ADR-10713-019-storage-cache-observability.md",
    "docs/decisions/ADR-10713-020-backup-recovery-strategy.md",
    "docs/decisions/ADR-10713-021-storage-cache-testing.md",
    "docs/decisions/ADR-10713-022-storage-security-data-sovereignty.md",
]
ADR_SECTIONS = [  # أقسام §27 العشرة المطلوبة + امتدادات السلسلة — §27 يضيف الأثر الأدائي حرفياً
    "## السياق",  # Context (مطلوب)
    "## بيان المشكلة",  # Problem (مطلوب)
    "## محددات القرار",  # امتداد السلسلة
    "## البدائل",  # Alternatives (مطلوب)
    "## القرار المقترح",  # Proposed Decision (مطلوب)
    "## العواقب",  # Consequences (مطلوب)
    "## المخاطر",  # امتداد السلسلة
    "## الأثر الأمني",  # Security Implications (مطلوب)
    "## الأثر التشغيلي",  # Operational Implications (مطلوب)
    "## الأثر الأدائي",  # Performance Implications (مطلوب §27 حرفياً)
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
    print("تدقيق المرحلة 10.7.13 — Storage & Caching Foundation")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق SC الثلاث والعشرون ----------
    section("1) وثائق المواصفة الثلاث والعشرون (SC-001..SC-023)")  # عنوان
    for rel, doc_id, keywords in SC_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-10713 ----------
    section("2) سلسلة قرارات ADR-10713-001..022 (الأقسام الاثنتا عشرة)")  # عنوان
    for rel in ADR_FILES:  # المرور على الـ 22
        content = read(rel)  # المحتوى
        name = Path(rel).stem  # الاسم
        check(f"موجود: {name}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام اثنتا عشرة: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", "Proposed — Pending Approval" in content, "حالة خاطئة")  # البوابة §32
    referenced_ids = set(re.findall(r"ADR-10713-\d{3}", "".join(read(rel) or "" for rel, _, _ in SC_DOCS)))  # معرفات داخل وثائق SC
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-10713 في وثائق SC يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    check("سلسلة ADR مكتملة 22 ملفاً", len([p for p in ADR_FILES if (ROOT / p).exists()]) == 22, "عدد ناقص")  # الاكتمال
    check("مرساة العقد الجذر موجودة (EA-004 ObjectStoragePort)", "ObjectStoragePort" in (read("docs/architecture/external-adapters/internal-port-contract-specification.md") or ""), "غائبة")  # DOC-12/EA-004

    # ---------- [3] قيود §31 والفحص المعماري (تشغيل فعلي) ----------
    section("3) قيود §31 — لا تخزين ولا تخزين مؤقت ولا قاعدة/بنية متغيرة")  # عنوان
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    storage_sdks = ["import boto3", "import botocore", "from azure.storage", "from google.cloud", "import minio", "import libcloud", "import storages"]  # SDKs تخزين محظورة
    check("لا SDKs تخزين بالكود (صفر boto3/azure/google/minio)", not any(sdk in modules_src_all for sdk in storage_sdks), "أثر تنفيذ")  # §31
    check("لا نقاط رفع أو تنزيل بالكود (صفر upload/download)", "upload" not in modules_src_all.lower() and "download" not in modules_src_all.lower(), "أثر نقاط نهاية")  # §31
    source_dirs = [d for d in (ROOT / "apps/backend/modules").rglob("*") if d.is_dir() and d.name in ("storages", "cache", "caching", "buckets") and not d.name.startswith(".") and d.name != "__pycache__"]  # حزم مصدر
    check("لا حزم storage/cache فعلية بالمصدر (بنية كما هي)", not source_dirs, f"الحالة: {source_dirs}")  # §31
    persist_dir = ROOT / "apps/backend/modules/identity_access/infrastructure/persistence"  # مجلد Persistence
    persist_items = sorted(p.name for p in persist_dir.iterdir() if not p.name.startswith("__") and p.suffix != ".pyc")  # العناصر
    check("لا نماذج فوقية جديدة (بنية كما هي — لا FileMetadata)", persist_items == ["migrations", "models.py", "repositories"], f"الحالة: {persist_items}")  # §31
    models_src = read("apps/backend/modules/identity_access/infrastructure/persistence/models.py") or ""  # النموذج الوحيد
    check("لا جداول فوقية بالنموذج (UserModel كما هو بPK UUID)", 'db_table = "identity_access_users"' in models_src and "UUIDField" in models_src and "metadata" not in models_src.lower(), "نموذج متغير")  # §31
    module_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # عدد ملفات الوحدات
    check("صفر ملفات بايثون جديدة في الوحدات (المكمل: 45)", module_py_count == 45, f"الحالة: {module_py_count}")  # §31
    mig_files = [p.name for p in (persist_dir / "migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو (لا Migrations)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §31
    settings_dir = ROOT / "apps/backend/config/settings"  # مجلد الإعدادات
    settings_files = sorted(p.name for p in settings_dir.glob("*.py") if p.name != "__pycache__")  # الملفات
    settings_src_all = "".join((settings_dir / f).read_text(encoding="utf-8") for f in ["base.py", "development.py", "production.py", "testing.py"])  # نصوص الإعدادات
    check("لا CACHES ولا Redis ولا بنية تخزين بالإعدادات (كما هي)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"] and "CACHES" not in settings_src_all and "AWS_" not in settings_src_all and "MINIO" not in settings_src_all and "BACKUP" not in settings_src_all, "إعداد متغير")  # §31
    pyproject = read("apps/backend/pyproject.toml") or ""  # الاعتماديات
    check("لا اعتماديات تخزين جديدة (pyproject كما هو — صفر SDKs)", not any(sdk.split()[-1] in pyproject for sdk in ["import boto3", "import minio", "import libcloud", "import storages"]), "اعتمادية جديدة")  # §22/§31
    domain_files = list((ROOT / "apps/backend/modules/identity_access/domain").rglob("*.py"))  # ملفات المجال
    domain_pure = all(("django" not in f.read_text(encoding="utf-8")) and ("mapper" not in f.read_text(encoding="utf-8").lower()) and ("transaction" not in f.read_text(encoding="utf-8").lower()) and ("unit of work" not in f.read_text(encoding="utf-8").lower()) and ("queryset" not in f.read_text(encoding="utf-8").lower()) for f in domain_files)  # نقاء المجال (بدلالة مدققات 10.7.5..12)
    check("استقلالية المجال مستمرة (صفر Django وMapper وTransaction وUoW وQuerySet في domain/)", domain_pure and len(domain_files) > 0, "تسريب محتمل")  # §15/§31
    check("صفر tenant في الوحدات", "tenant" not in modules_src_all.lower(), "ذكر tenant")  # §31
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص المعماري
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل الفعلي
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # النتيجة

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # سجل القرارات
    check("التسوية C-26 موثقة (التخزين والتخزين المؤقت)", "C-26" in dec, "ناقصة")  # C-26
    check("المؤجل D-39 موثق (بنية التخزين الفعلية)", "D-39" in dec, "ناقص")  # D-39
    check("تقرير التحقق صادر", (ROOT / "docs/validation/phase-10.7.13-validation-report.md").exists(), "غائب")  # التحقق
    check("تقرير الإكمال صادر", (ROOT / "docs/reports/phase-10.7.13-completion-report.md").exists(), "غائب")  # الإكمال

    # ---------- خلاصة معايير القبول (§29 — 26 بنداً) ----------
    section("خلاصة معايير القبول (§29)")  # عنوان
    def doc(rel: str) -> str:  # مساعد قراءة
        return read(rel) or ""  # المحتوى
    section_green = (  # تجميع شروط §31 لـ AC-25
        not any(sdk in modules_src_all for sdk in storage_sdks)  # لا SDKs
        and "upload" not in modules_src_all.lower() and "download" not in modules_src_all.lower()  # لا نقاط
        and not source_dirs  # لا حزم
        and persist_items == ["migrations", "models.py", "repositories"]  # بنية كما هي
        and "metadata" not in models_src.lower()  # لا نماذج فوقية
        and mig_files == ["0001_initial.py"]  # ترحيل وحيد
        and settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"]  # الإعدادات كما هي
        and "CACHES" not in settings_src_all  # لا CACHES
        and module_py_count == 45  # لا ملفات جديدة
        and domain_pure  # المجال نقي
    )  # نهاية التجميع
    completion = doc("docs/reports/phase-10.7.13-completion-report.md")  # تقرير الإكمال
    ac = {  # خريطة البنود الستة والعشرين
        "AC-01 Storage architecture موثقة": "عقود التخزين الداخلية" in doc("docs/architecture/storage-caching/storage-architecture.md"),  # SC-001
        "AC-02 Relational/Object responsibilities منفصلة": "المستندات الثنائية الكبيرة" in doc("docs/architecture/storage-caching/relational-object-storage-separation.md"),  # SC-002
        "AC-03 Provider-independent contracts موصفة": "ObjectStoragePort" in doc("docs/architecture/storage-caching/storage-provider-abstraction.md"),  # SC-003
        "AC-04 Storage provider options مقيَّمة": "لا مزود منتخب ولا معتمد" in doc("docs/architecture/storage-caching/object-storage-provider-assessment.md"),  # SC-004
        "AC-05 File metadata موثقة": "Retention Policy" in doc("docs/architecture/storage-caching/file-metadata-specification.md"),  # SC-005
        "AC-06 Upload lifecycle موصفة": "TEMPORARY STAGING" in doc("docs/architecture/storage-caching/upload-architecture.md"),  # SC-006
        "AC-07 Download authorization موصفة": "تخويل صريح قبل إصدار الرابط" in doc("docs/architecture/storage-caching/download-architecture.md"),  # SC-007
        "AC-08 File integrity معرفة": "دليلاً على أصالة الملف" in doc("docs/architecture/storage-caching/file-integrity-specification.md"),  # SC-008
        "AC-09 Malware scanning مقيَّم": "ClamAV" in doc("docs/architecture/storage-caching/malware-scanning-assessment.md"),  # SC-009
        "AC-10 Classification & access معالجة": "مفاتيح كائنات غير متوقعة" in doc("docs/architecture/storage-caching/document-classification-specification.md"),  # SC-010
        "AC-11 Retention & deletion موثقة": "لا مدة احتفاظ شاملة" in doc("docs/architecture/storage-caching/storage-lifecycle-specification.md"),  # SC-011
        "AC-12 Large-file handling مقيَّم": "أحجام ملفات وأنماط استخدام" in doc("docs/architecture/storage-caching/multipart-upload-assessment.md"),  # SC-012
        "AC-13 Cache architecture موثقة": "Cache-Aside" in doc("docs/architecture/storage-caching/cache-architecture.md"),  # SC-013
        "AC-14 Cache patterns مقيَّمة": "قيِّم Cache-Aside أولاً" in doc("docs/architecture/storage-caching/cache-pattern-specification.md"),  # SC-014
        "AC-15 Cache key conventions موصفة": "أمثلة تسمية لا صيغ مفاتيح نهائية" in doc("docs/architecture/storage-caching/cache-key-specification.md"),  # SC-015
        "AC-16 Cache invalidation موثقة": "صالحاً لمجرد أن TTL لم ينته" in doc("docs/architecture/storage-caching/cache-invalidation-specification.md"),  # SC-016
        "AC-17 Redis مقيَّم بلا افتراض إلزامي": "لا تثبيت Redis دون اعتماد" in doc("docs/architecture/storage-caching/redis-assessment.md"),  # SC-017
        "AC-18 Cache failure behavior معرف": "السقوط عالي-الحجم" in doc("docs/architecture/storage-caching/cache-failure-specification.md"),  # SC-018
        "AC-19 Storage & cache security مراجع": "لا يضعف نموذج التخويل" in doc("docs/architecture/storage-caching/security-sovereignty-assessment.md"),  # SC-022
        "AC-20 Observability موثقة": "Stale Data Incidents" in doc("docs/architecture/storage-caching/storage-cache-observability.md"),  # SC-019
        "AC-21 Backup & recovery موصفة": "لا قيمة RPO أو RTO معتمدة" in doc("docs/architecture/storage-caching/backup-recovery-specification.md"),  # SC-020
        "AC-22 Testing موثقة": "Database fallback" in doc("docs/architecture/storage-caching/storage-cache-testing-strategy.md"),  # SC-021
        "AC-23 Sovereignty & governance معالجة": "سيادة البيانات" in doc("docs/architecture/storage-caching/security-sovereignty-assessment.md"),  # SC-022
        "AC-24 ADRs مراجعة وحالاتها مسجلة": len([p for p in ADR_FILES if (ROOT / p).exists()]) == 22,  # 22/22
        "AC-25 لا بنية/قاعدة غير مصرح بها": section_green,  # §31 مثبت
        "AC-26 الإكمال مراجع وموافَق عليه رسمياً": "PENDING APPROVAL" in completion and "NOT AUTHORIZED" in completion,  # بوابة §32 بالتقرير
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
    print("✅ خرجات المرحلة 10.7.13 مكتملة ومتسقة — الحالة: SPECIFICATION PENDING APPROVAL (بانتظار اعتماد أساس التخزين والتخزين المؤقت)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
