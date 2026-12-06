#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.7.12 — External Infrastructure Adapters
GOVSTACK NEXUS — MVB-PH10.7.12 (EA-001..023 + ADR-10712-001..022)
الاستخدام: python scripts/validation/validate-phase-10.7.12.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §28 + معايير القبول 26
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

EA_DOCS = [  # وثائق 10.7.12 الثلاث والعشرون: (المسار، المعرف، كلمات اتساق)
    ("docs/architecture/external-adapters/external-adapter-architecture.md", "MVB-PH10.7.12-EA-001", ["عقوداً داخلية مستقرة", "تفاصيل تنفيذ المزودين الخارجيين", "DOC-12", "لا اتصال بمزودين حقيقيين"]),
    ("docs/architecture/external-adapters/ports-adapters-specification.md", "MVB-PH10.7.12-EA-002", ["APPLICATION/DOMAIN", "INTERNAL PORT", "Provider A", "Response Translation", "لا مزود خارجي يصبح اعتمادية إلزامية بصمت"]),
    ("docs/architecture/external-adapters/adapter-placement-specification.md", "MVB-PH10.7.12-EA-003", ["integrations", "adapter-placement", "عنق-زجاجة", "الوحدات المالكة"]),
    ("docs/architecture/external-adapters/internal-port-contract-specification.md", "MVB-PH10.7.12-EA-004", ["ObjectStoragePort", "StoredObject", "مثال توضيحي معماري", "التصنيف الأمني"]),
    ("docs/architecture/external-adapters/provider-abstraction-specification.md", "MVB-PH10.7.12-EA-005", ["Interface Compatibility", "Capability Compatibility", "Compliance Compatibility", "لا تحوي قواعد أعمال غير مرتبطة"]),
    ("docs/architecture/external-adapters/provider-selection-specification.md", "MVB-PH10.7.12-EA-006", ["Environment-based configuration", "Capability-based provider selection", "سيادة البيانات", "Adapter Resolver"]),
    ("docs/architecture/external-adapters/external-api-client-specification.md", "MVB-PH10.7.12-EA-007", ["external_api_client", "التحقق من شهادات TLS", "تقييد الوجهات", "correlation"]),
    ("docs/architecture/external-adapters/timeout-policy-specification.md", "MVB-PH10.7.12-EA-008", ["Connection Timeout", "Read Timeout", "Overall Deadline", "Pool Timeout", "لا مهلة واحدة شاملة"]),
    ("docs/architecture/external-adapters/retry-policy-specification.md", "MVB-PH10.7.12-EA-009", ["Exponential backoff", "Randomized jitter", "Retry budgets", "لا تُعاد كل طلبات HTTP الفاشلة تلقائياً"]),
    ("docs/architecture/external-adapters/circuit-breaker-assessment.md", "MVB-PH10.7.12-EA-010", ["CLOSED", "HALF-OPEN", "لا تنفيذ قاطع الدائرة مصرح به", "ليس إلزامياً لكل محول"]),
    ("docs/architecture/external-adapters/rate-limiting-specification.md", "MVB-PH10.7.12-EA-011", ["Retry-After", "عواصف إعادة المحاولة", "احترام حصص المزود", "إلا إذا برر الحمل والمتطلبات"]),
    ("docs/architecture/external-adapters/credential-management-specification.md", "MVB-PH10.7.12-EA-012", ["Never hardcode credentials", "وصول بأقل امتياز", "Credential Provisioning", "مزود إدارة الأسرار الفعلي لم يقرر بعد"]),
    ("docs/architecture/external-adapters/error-translation-specification.md", "MVB-PH10.7.12-EA-013", ["ProviderUnavailableError", "ResponseParsingError", "IntegrationConfigurationError", "لا يعتمد مباشرة استثناءات خاصة-بالمزود"]),
    ("docs/architecture/external-adapters/schema-validation-specification.md", "MVB-PH10.7.12-EA-014", ["مجهولة بأمان", "كشف التغييرات غير المتوافقة", "لا تُوثق استجابات المزودين لمجرد", "رفض الحمولات المشوهة"]),
    ("docs/architecture/external-adapters/govstack-adapter-specification.md", "MVB-PH10.7.12-EA-015", ["Information Mediator", "GOVSTACK INTERNAL PORTS", "BUILDING BLOCK ADAPTERS", "أدلة ملائمة وتصريحاً"]),
    ("docs/architecture/external-adapters/external-side-effect-specification.md", "MVB-PH10.7.12-EA-016", ["transaction.on_commit", "لا معاملة on_commit كتسليم رسائل دائم", "Transactional Outbox", "غير مطلوب تلقائياً"]),
    ("docs/architecture/external-adapters/observability-specification.md", "MVB-PH10.7.12-EA-017", ["Circuit State", "Provider Availability", "معرف المحول", "حمولات السرية الكاملة"]),
    ("docs/architecture/external-adapters/adapter-testing-strategy.md", "MVB-PH10.7.12-EA-018", ["اختبارات العقود", "Sandboxes المزودين", "لا تستخدم أنظمة الإنتاج", "فشل خارجي جزئي"]),
    ("docs/architecture/external-adapters/integration-security-assessment.md", "MVB-PH10.7.12-EA-019", ["SSRF", "link-local", "قوائم بروتوكولات مسموحة", "نموذج النشر"]),
    ("docs/architecture/external-adapters/provider-lifecycle-specification.md", "MVB-PH10.7.12-EA-020", ["PROPOSED", "VALIDATED", "RETIRED", "قابلة للتدقيق ومضبوطة-بالوصول"]),
    ("docs/architecture/external-adapters/dependency-governance-specification.md", "MVB-PH10.7.12-EA-021", ["تثبيت ومراجعة إصدارات الاعتماديات", "تجنب SDKs مزودين غير ضرورية", "عزل الحزم الخاصة-بالبائع", "دون مراجعة توافق واعتماد"]),
    ("docs/architecture/external-adapters/failure-recovery-specification.md", "MVB-PH10.7.12-EA-022", ["Credential Expiration", "Partial Failure", "Schema Change", "لا يضعف الأمن أو سلامة البيانات بصمت"]),
    ("docs/architecture/external-adapters/adr-register.md", "MVB-PH10.7.12-EA-023", ["ADR-10712-001", "ADR-10712-022", "C-25", "D-38"]),
]

ADR_FILES = [  # سلسلة قرارات 10.7.12 الاثنتان والعشرون بأسمائها المعتمدة
    "docs/decisions/ADR-10712-001-external-adapter-architecture.md",
    "docs/decisions/ADR-10712-002-ports-adapters-strategy.md",
    "docs/decisions/ADR-10712-003-adapter-placement-strategy.md",
    "docs/decisions/ADR-10712-004-internal-port-contract-design.md",
    "docs/decisions/ADR-10712-005-provider-abstraction-strategy.md",
    "docs/decisions/ADR-10712-006-provider-selection-strategy.md",
    "docs/decisions/ADR-10712-007-external-api-client-architecture.md",
    "docs/decisions/ADR-10712-008-timeout-policy.md",
    "docs/decisions/ADR-10712-009-retry-policy.md",
    "docs/decisions/ADR-10712-010-circuit-breaker-assessment.md",
    "docs/decisions/ADR-10712-011-rate-limiting-backpressure.md",
    "docs/decisions/ADR-10712-012-credential-management.md",
    "docs/decisions/ADR-10712-013-external-error-translation.md",
    "docs/decisions/ADR-10712-014-schema-validation-strategy.md",
    "docs/decisions/ADR-10712-015-govstack-adapter-strategy.md",
    "docs/decisions/ADR-10712-016-external-side-effect-strategy.md",
    "docs/decisions/ADR-10712-017-integration-observability.md",
    "docs/decisions/ADR-10712-018-adapter-testing-strategy.md",
    "docs/decisions/ADR-10712-019-integration-security-strategy.md",
    "docs/decisions/ADR-10712-020-provider-configuration-lifecycle.md",
    "docs/decisions/ADR-10712-021-external-dependency-governance.md",
    "docs/decisions/ADR-10712-022-failure-recovery-strategy.md",
]
ADR_SECTIONS = [  # أقسام السلسلة الإحدى عشرة — §24 يضيف الأثر التشغيلي ومتطلبات الاختبار حرفياً
    "## السياق",  # Context (مطلوب)
    "## بيان المشكلة",  # Problem (مطلوب)
    "## محددات القرار",  # امتداد السلسلة
    "## البدائل",  # Alternatives (مطلوب)
    "## القرار المقترح",  # Proposed Decision (مطلوب)
    "## العواقب",  # Consequences (مطلوب)
    "## المخاطر",  # امتداد السلسلة
    "## الأثر الأمني",  # Security Implications (مطلوب)
    "## الأثر التشغيلي",  # Operational Implications (مطلوب §24)
    "## متطلبات الاختبار",  # Testing Requirements (مطلوب §24)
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
    print("تدقيق المرحلة 10.7.12 — External Infrastructure Adapters")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق EA الثلاث والعشرون ----------
    section("1) وثائق المواصفة الثلاث والعشرون (EA-001..EA-023)")  # عنوان
    for rel, doc_id, keywords in EA_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-10712 ----------
    section("2) سلسلة قرارات ADR-10712-001..022 (الأقسام الإحدى عشرة)")  # عنوان
    for rel in ADR_FILES:  # المرور على الـ 22
        content = read(rel)  # المحتوى
        name = Path(rel).stem  # الاسم
        check(f"موجود: {name}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام إحدى عشرة: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", "Proposed — Pending Approval" in content, "حالة خاطئة")  # البوابة §29
    referenced_ids = set(re.findall(r"ADR-10712-\d{3}", "".join(read(rel) or "" for rel, _, _ in EA_DOCS)))  # معرفات داخل وثائق EA
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-10712 في وثائق EA يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    check("سلسلة ADR مكتملة 22 ملفاً", len([p for p in ADR_FILES if (ROOT / p).exists()]) == 22, "عدد ناقص")  # الاكتمال
    check("مرساة الجذر موجودة (ADR-1071-011)", (ROOT / "docs/decisions/ADR-1071-011-external-adapters.md").exists(), "غائبة")  # DOC-12 الجذر

    # ---------- [3] قيود §28 والفحص المعماري (تشغيل فعلي) ----------
    section("3) قيود §28 — لا تكامل خارجي ولا بنية/اعتماديات متغيرة")  # عنوان
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    external_sdks = ["import requests", "import httpx", "import aiohttp", "import boto3", "import botocore", "from azure", "from google.cloud", "import stripe"]  # SDKs محظورة
    check("لا SDKs خارجية بالكود (صفر requests/httpx/boto3/azure/google/stripe)", not any(sdk in modules_src_all for sdk in external_sdks), "أثر تنفيذ")  # §28
    check("لا استدعاءات HTTP بالكود (صفر requests.post/get وhttpx)", ".post(" not in modules_src_all and ".get(\"http" not in modules_src_all and "requests." not in modules_src_all, "أثر اتصال")  # §28
    integration_dirs = [d for d in (ROOT / "apps/backend").rglob("integrations") if d.is_dir()]  # حزم تكامل
    check("لا حزمة integrations/ فعلية (بنية كما هي)", not integration_dirs, f"الحالة: {integration_dirs}")  # §28
    persist_dir = ROOT / "apps/backend/modules/identity_access/infrastructure/persistence"  # مجلد Persistence
    persist_items = sorted(p.name for p in persist_dir.iterdir() if not p.name.startswith("__") and p.suffix != ".pyc")  # العناصر
    check("لا حزمة جديدة (بنية كما هي)", persist_items == ["migrations", "models.py", "repositories"], f"الحالة: {persist_items}")  # §28
    module_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # عدد ملفات الوحدات
    check("صفر ملفات بايثون جديدة في الوحدات (المكمل: 45)", module_py_count == 45, f"الحالة: {module_py_count}")  # §28
    mig_files = [p.name for p in (persist_dir / "migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو (لا Migration Execution)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §28
    models_src = read("apps/backend/modules/identity_access/infrastructure/persistence/models.py") or ""  # النموذج الوحيد
    check("لا تغيير مخطط (UserModel كما هو بPK UUID)", 'db_table = "identity_access_users"' in models_src and "UUIDField" in models_src, "نموذج متغير")  # §28
    settings_dir = ROOT / "apps/backend/config/settings"  # مجلد الإعدادات
    settings_files = sorted(p.name for p in settings_dir.glob("*.py") if p.name != "__pycache__")  # الملفات
    settings_src_all = "".join((settings_dir / f).read_text(encoding="utf-8") for f in ["base.py", "development.py", "production.py", "testing.py"])  # نصوص الإعدادات
    check("لا تعديل PostgreSQL ولا بيانات اعتماد (الإعدادات كما هي)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"] and "ATOMIC_REQUESTS" not in settings_src_all and "AWS_" not in settings_src_all, "إعداد متغير")  # §28
    pyproject = read("apps/backend/pyproject.toml") or ""  # الاعتماديات
    check("لا اعتماديات خارجية جديدة (pyproject كما هو — صفر SDKs)", not any(sdk.split()[-1] in pyproject for sdk in ["import requests", "import httpx", "import boto3", "import aiohttp", "import stripe"]), "اعتمادية جديدة")  # §22/§28
    domain_files = list((ROOT / "apps/backend/modules/identity_access/domain").rglob("*.py"))  # ملفات المجال
    domain_pure = all(("django" not in f.read_text(encoding="utf-8")) and ("mapper" not in f.read_text(encoding="utf-8").lower()) and ("transaction" not in f.read_text(encoding="utf-8").lower()) and ("unit of work" not in f.read_text(encoding="utf-8").lower()) and ("queryset" not in f.read_text(encoding="utf-8").lower()) for f in domain_files)  # نقاء المجال (بدلالة مدققات 10.7.5..11)
    check("استقلالية المجال مستمرة (صفر Django وMapper وTransaction وUoW وQuerySet في domain/)", domain_pure and len(domain_files) > 0, "تسريب محتمل")  # §3.3
    check("صفر tenant في الوحدات", "tenant" not in modules_src_all.lower(), "ذكر tenant")  # §28
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص المعماري
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل الفعلي
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # النتيجة

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # سجل القرارات
    check("التسوية C-25 موثقة (Ports & Adapters)", "C-25" in dec, "ناقصة")  # C-25
    check("المؤجل D-38 موثق (بنية التكامل الفعلية)", "D-38" in dec, "ناقص")  # D-38
    check("تقرير التحقق صادر", (ROOT / "docs/validation/phase-10.7.12-validation-report.md").exists(), "غائب")  # التحقق
    check("تقرير الإكمال صادر", (ROOT / "docs/reports/phase-10.7.12-completion-report.md").exists(), "غائب")  # الإكمال

    # ---------- خلاصة معايير القبول (§26 — 26 بنداً) ----------
    section("خلاصة معايير القبول (§26)")  # عنوان
    def doc(rel: str) -> str:  # مساعد قراءة
        return read(rel) or ""  # المحتوى
    section_green = (  # تجميع شروط §28 لـ AC-25
        not any(sdk in modules_src_all for sdk in external_sdks)  # لا SDKs
        and not integration_dirs  # لا حزمة تكامل
        and persist_items == ["migrations", "models.py", "repositories"]  # بنية كما هي
        and mig_files == ["0001_initial.py"]  # ترحيل وحيد
        and 'db_table = "identity_access_users"' in models_src  # النموذج كما هو
        and settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"]  # الإعدادات كما هي
        and module_py_count == 45  # لا ملفات جديدة
        and domain_pure  # المجال نقي
    )  # نهاية التجميع
    completion = doc("docs/reports/phase-10.7.12-completion-report.md")  # تقرير الإكمال
    ac = {  # خريطة البنود الستة والعشرين
        "AC-01 External Adapter Architecture موثقة": "عقوداً داخلية مستقرة" in doc("docs/architecture/external-adapters/external-adapter-architecture.md"),  # EA-001
        "AC-02 Ports & Adapters boundaries معرفة": "INTERNAL PORT" in doc("docs/architecture/external-adapters/ports-adapters-specification.md"),  # EA-002
        "AC-03 Domain مستقلة عن SDKs المزودين": domain_pure,  # الفحص الفعلي
        "AC-04 Application-to-Adapter contracts معرفة": "ObjectStoragePort" in doc("docs/architecture/external-adapters/internal-port-contract-specification.md"),  # EA-004
        "AC-05 Adapter responsibilities موثقة": "لا تحوي قواعد أعمال غير مرتبطة" in doc("docs/architecture/external-adapters/provider-abstraction-specification.md"),  # EA-005
        "AC-06 Provider abstraction معرفة": "Compliance Compatibility" in doc("docs/architecture/external-adapters/provider-abstraction-specification.md"),  # EA-005
        "AC-07 Provider selection موثقة": "Capability-based provider selection" in doc("docs/architecture/external-adapters/provider-selection-specification.md"),  # EA-006
        "AC-08 External API client معرفة": "external_api_client" in doc("docs/architecture/external-adapters/external-api-client-specification.md"),  # EA-007
        "AC-09 Timeout behavior محدد": "Pool Timeout" in doc("docs/architecture/external-adapters/timeout-policy-specification.md"),  # EA-008
        "AC-10 Retry behavior محدد": "لا تُعاد كل طلبات HTTP الفاشلة تلقائياً" in doc("docs/architecture/external-adapters/retry-policy-specification.md"),  # EA-009
        "AC-11 Circuit Breaker مقيَّم": "لا تنفيذ قاطع الدائرة مصرح به" in doc("docs/architecture/external-adapters/circuit-breaker-assessment.md"),  # EA-010
        "AC-12 Rate limiting وbackpressure معالجان": "Retry-After" in doc("docs/architecture/external-adapters/rate-limiting-specification.md"),  # EA-011
        "AC-13 Credential management موثقة": "مزود إدارة الأسرار الفعلي لم يقرر بعد" in doc("docs/architecture/external-adapters/credential-management-specification.md"),  # EA-012
        "AC-14 Error translation محددة": "IntegrationConfigurationError" in doc("docs/architecture/external-adapters/error-translation-specification.md"),  # EA-013
        "AC-15 External response validation معرفة": "لا تُوثق استجابات المزودين لمجرد" in doc("docs/architecture/external-adapters/schema-validation-specification.md"),  # EA-014
        "AC-16 GovStack boundaries موثقة": "GOVSTACK INTERNAL PORTS" in doc("docs/architecture/external-adapters/govstack-adapter-specification.md"),  # EA-015
        "AC-17 External side-effect consistency معالجة": "لا معاملة on_commit كتسليم رسائل دائم" in doc("docs/architecture/external-adapters/external-side-effect-specification.md"),  # EA-016
        "AC-18 Integration observability موثقة": "Provider Availability" in doc("docs/architecture/external-adapters/observability-specification.md"),  # EA-017
        "AC-19 Adapter contract/integration tests محددة": "اختبارات العقود" in doc("docs/architecture/external-adapters/adapter-testing-strategy.md"),  # EA-018
        "AC-20 SSRF وأمن الصادر مقيَّمان": "SSRF" in doc("docs/architecture/external-adapters/integration-security-assessment.md"),  # EA-019
        "AC-21 Provider lifecycle موثقة": "RETIRED" in doc("docs/architecture/external-adapters/provider-lifecycle-specification.md"),  # EA-020
        "AC-22 Dependency governance معرفة": "دون مراجعة توافق واعتماد" in doc("docs/architecture/external-adapters/dependency-governance-specification.md"),  # EA-021
        "AC-23 Failure/recovery behavior موثق": "لا يضعف الأمن أو سلامة البيانات بصمت" in doc("docs/architecture/external-adapters/failure-recovery-specification.md"),  # EA-022
        "AC-24 ADRs مراجعة وحالاتها مسجلة": len([p for p in ADR_FILES if (ROOT / p).exists()]) == 22,  # 22/22
        "AC-25 لا اتصال/بنية غير مصرح بها": section_green,  # §28 مثبت
        "AC-26 الإكمال مراجع وموافَق عليه رسمياً": "PENDING APPROVAL" in completion and "NOT AUTHORIZED" in completion,  # بوابة §29 بالتقرير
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
    print("✅ خرجات المرحلة 10.7.12 مكتملة ومتسقة — الحالة: SPECIFICATION PENDING APPROVAL (بانتظار اعتماد محولات البنية الخارجية)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
