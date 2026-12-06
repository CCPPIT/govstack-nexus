#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة الفرعية 11.1.6 — Local Services Architecture
GOVSTACK NEXUS — MVB-PH11.1.6 (LS-001..020 + ADR-1417..1436)
الاستخدام: python scripts/validation/validate-phase-11.1.6.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §24 + معايير القبول 20
============================================================================
"""
import subprocess  # تشغيل فاحص 11.1.5 والطبقات وpytest فعلياً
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
PENDING = "Proposed — Pending Approval (بوابة §25)"  # حالة كل مخرجات المرحلة

LS_DOCS = [  # وثائق 11.1.6 العشرون: (المسار، المعرف، كلمات اتساق)
    ("docs/engineering/development-environment/local-services/local-services-architecture.md", "MVB-PH11.1.6-LS-001", ["لا نضيف أي Local Service إلا إذا كانت هناك حاجة وظيفية أو هندسية واضحة تبرر وجودها", "Modular", "Reproducible", "Developer-Friendly", "Redis Installation: NOT AUTHORIZED", "Repository Inspection: **منجز**"]),
    ("docs/engineering/development-environment/local-services/service-inventory.md", "MVB-PH11.1.6-LS-002", ["**Must**", "**Conditional**", "**Should**", "**Could**", "postgres:16-alpine", "nexus_pgdata", "يجب عدم اعتبار جميع الخدمات مطلوبة في أول إصدار"]),
    ("docs/engineering/development-environment/local-services/redis-architecture.md", "MVB-PH11.1.6-LS-003", ["Distributed Caching", "Celery Broker", "Shared Temporary State", "High-Frequency Cache Operations", "لا يتم إضافة Redis لمجرد أن المنصة تستخدم Django", "CONDITIONAL — PENDING APPROVAL", "قاعدة 1", "قاعدة 0"]),
    ("docs/engineering/development-environment/local-services/worker-architecture.md", "MVB-PH11.1.6-LS-004", ["nexus-celery", "celery -A config worker -l info", "autodiscover", "هذه أمثلة لحالات استخدام محتملة وليست وظائف منفذة", "لا يجوز تنفيذ عملية مالية أو حكومية حساسة بطريقة غير مضمونة التكرار دون تصميم واضح للـ Idempotency والـ Transaction Boundaries", "CONDITIONAL — PENDING APPROVAL"]),
    ("docs/engineering/development-environment/local-services/scheduling-specification.md", "MVB-PH11.1.6-LS-005", ["NOT REQUIRED UNTIL A SCHEDULING USE CASE IS APPROVED", "Celery Beat", "Operating System Scheduler", "Dedicated Scheduler", "Application-Level Scheduling", "سيتم تفعيل الجدولة الفعلية عند إدخال أول مهمة دورية"]),
    ("docs/engineering/development-environment/local-services/email-testing-specification.md", "MVB-PH11.1.6-LS-006", ["SHOULD — PENDING APPROVAL", "Mailpit", "MailHog", "المرشح الأول للتقييم، وليس أداة معتمدة نهائياً", "عدم إرسال رسائل التطوير إلى عناوين حقيقية بالخطأ", "Console Email Backend"]),
    ("docs/engineering/development-environment/local-services/object-storage-specification.md", "MVB-PH11.1.6-LS-007", ["CONDITIONAL — PENDING APPROVAL", "MinIO", "STORAGE_BACKEND=local", "Local Filesystem", "يجب أن يستخدم Backend واجهة Storage مستقلة قدر الإمكان حتى لا يرتبط Domain بمنصة تخزين محددة", "يجب فصل File Metadata عن Binary File Content"]),
    ("docs/engineering/development-environment/local-services/api-mocking-specification.md", "MVB-PH11.1.6-LS-008", ["SHOULD — PENDING APPROVAL", "WireMock", "MockServer", "Prism", "حسب نوع التكامل", "منع اعتبار Mock", "api-v1.yaml"]),
    ("docs/engineering/development-environment/local-services/webhook-testing-specification.md", "MVB-PH11.1.6-LS-009", ["COULD", "Validate Event Authenticity", "Prevent Replay Attacks", "Idempotent", "Payload Schema"]),
    ("docs/engineering/development-environment/local-services/networking-specification.md", "MVB-PH11.1.6-LS-010", ["5432", "6379", "8000", "3000", "لا يتم اعتماد أرقام منافذ أو فتح منافذ خارجية قبل مراجعة البيئة الفعلية", "127.0.0.1", "POSTGRES_HOST=postgres"]),
    ("docs/engineering/development-environment/local-services/lifecycle-specification.md", "MVB-PH11.1.6-LS-011", ["docker compose up -d", "docker compose down", "unless-stopped", "service_healthy", "لا يتم اعتماد Docker Compose كخيار نهائي قبل مراجعة Phase 11.1.7", "nexus_pgdata"]),
    ("docs/engineering/development-environment/local-services/configuration-specification.md", "MVB-PH11.1.6-LS-012", ["REDIS_URL", "CELERY_BROKER_URL", "STORAGE_BACKEND=local", "لا تضع Secrets داخل Git", "9 مجموعات", "STORAGE_S3_BUCKET"]),
    ("docs/engineering/development-environment/local-services/security-specification.md", "MVB-PH11.1.6-LS-013", ["Local-Only Exposure by Default", "يجب عدم اعتبار أن الخدمة آمنة لمجرد أنها تعمل محلياً", "5432:5432", "Credential Protection", "Exposed Local Services", "127.0.0.1"]),
    ("docs/engineering/development-environment/local-services/observability-specification.md", "MVB-PH11.1.6-LS-014", ["pg_isready", "redis ping", "/api/health/", "يمكن تأجيل Prometheus وGrafana إلى مرحلة لاحقة", "Application Logs", "BE-013"]),
    ("docs/engineering/development-environment/local-services/resource-requirements.md", "MVB-PH11.1.6-LS-015", ["CPU", "RAM", "Disk", "Network", "Startup Time", "قابلة للتشغيل على جهاز المطور دون استهلاك موارد غير ضروري"]),
    ("docs/engineering/development-environment/local-services/development-profiles.md", "MVB-PH11.1.6-LS-016", ["Profile A", "B — Standard Development", "C — Extended Development", "التوصية المبدئية هي البدء بتقييم Profile A", "Next.js · Django · PostgreSQL"]),
    ("docs/engineering/development-environment/local-services/testing-specification.md", "MVB-PH11.1.6-LS-017", ["يجب اختبار الخدمات المعتمدة فقط", "Worker Execution", "Service Isolation", "Email Capture", "EAGER", "Mock API Response"]),
    ("docs/engineering/development-environment/local-services/adr-register.md", "MVB-PH11.1.6-LS-018", ["ADR-1417", "ADR-1436", "C-37", "D-50", "Pending ×11 · Conditional ×2 · Proposed ×7", "لا تعتبر ADR معتمدة إلا بعد توثيق القرار ومراجعته والموافقة عليه"]),
    ("docs/engineering/development-environment/local-services/compatibility-review.md", "MVB-PH11.1.6-LS-019", ["Mailpit", "MinIO", "WireMock", "Flower", "Windows Support", "لا تثبيت", "Compatibility"]),
    ("docs/engineering/development-environment/local-services/local-services-readiness-report.md", "MVB-PH11.1.6-LS-020", ["Redis Installation: NOT AUTHORIZED", "Worker Setup: NOT AUTHORIZED", "Email Service Installation: NOT AUTHORIZED", "Object Storage Setup: NOT AUTHORIZED", "Docker Compose Creation: NOT AUTHORIZED", "بوابة §25", "11.1.7 Containerization Architecture Engineering"]),
]

ADR_STATUS = {  # حالة §20 الحرفية لكل قرار (Pending ×11 · Conditional ×2 · Proposed ×7)
    1417: "Proposed", 1418: "Conditional", 1419: "Pending", 1420: "Conditional", 1421: "Pending",
    1422: "Pending", 1423: "Pending", 1424: "Pending", 1425: "Pending", 1426: "Pending",
    1427: "Pending", 1428: "Pending", 1429: "Proposed", 1430: "Proposed", 1431: "Pending",
    1432: "Pending", 1433: "Proposed", 1434: "Proposed", 1435: "Proposed", 1436: "Proposed",
}

ADR_MAPPING = {  # خريطة القرار → الوثيقة التفصيلية (بالأسماء الفعلية — معرف كامل)
    1417: "local-services-architecture.md", 1418: "redis-architecture.md", 1419: "redis-architecture.md", 1420: "worker-architecture.md", 1421: "scheduling-specification.md",
    1422: "email-testing-specification.md", 1423: "object-storage-specification.md", 1424: "api-mocking-specification.md", 1425: "webhook-testing-specification.md", 1426: "networking-specification.md",
    1427: "lifecycle-specification.md", 1428: "lifecycle-specification.md", 1429: "security-specification.md", 1430: "observability-specification.md", 1431: "observability-specification.md",
    1432: "resource-requirements.md", 1433: "configuration-specification.md", 1434: "development-profiles.md", 1435: "testing-specification.md", 1436: "local-services-readiness-report.md",
}

ADR_SECTIONS = [  # أقسام السلسلة الأحد عشر (الثلاثية-الأثرية كما في المراحل الموحدة)
    "## السياق",  # Context
    "## بيان المشكلة",  # Problem
    "## محددات القرار",  # Decision Drivers
    "## البدائل",  # Alternatives
    "## القرار المقترح",  # Proposed Decision
    "## العواقب",  # Consequences
    "## المخاطر",  # Risks
    "## الأثر الأمني",  # Security Impact
    "## الأثر التشغيلي",  # Operational Impact
    "## الأثر على الاختبار",  # Testing Impact
    "## حالة الاعتماد",  # Approval Status
]

TEST_FILES = [  # ملفات الاختبار الخمسة المجمدة
    "apps/backend/tests/architecture/test_layer_boundaries.py",
    "apps/backend/tests/architecture/test_module_graph.py",
    "apps/backend/tests/unit/api/test_observability.py",
    "apps/backend/tests/unit/application/test_register_user.py",
    "apps/backend/tests/unit/domain/test_user_entity.py",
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
    print("تدقيق المرحلة الفرعية 11.1.6 — Local Services Architecture")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق LS العشرون ----------
    section("1) وثائق المواصفة العشرون (LS-001..020)")  # عنوان
    for rel, doc_id, keywords in LS_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"معرف الوثيقة صحيح: {doc_id}", doc_id in content, "معرف غائب")  # المعرف
        check(f"حالة معلقة: {doc_id}", PENDING in content, "حالة خاطئة")  # البوابة §25
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-1417..1436 ----------
    section("2) سلسلة قرارات ADR-1417..1436 (الأقسام الأحد عشر + حالة §20)")  # عنوان
    for num in range(1417, 1437):  # القرارات العشرون
        matches = list((ROOT / "docs/decisions").glob(f"ADR-{num}-*.md"))  # الملف بالرقم
        check(f"موجد: ADR-{num}", len(matches) == 1, f"الحالة: {len(matches)} ملف")  # الوجود الفريد
        if not matches:  # بلا ملف
            continue  # التالي
        content = matches[0].read_text(encoding="utf-8")  # المحتوى
        name = matches[0].stem  # الاسم
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام أحد عشر: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", PENDING in content, "حالة خاطئة")  # البوابة §25
        check(f"حالة §20 الحرفية ({ADR_STATUS[num]}): {name}", f"حالة §20 الحرفية: {ADR_STATUS[num]}" in content, "حالة غائبة")  # حالة §20
        check(f"الوثيقة التفصيلية: {name}", f"engineering/development-environment/local-services/{ADR_MAPPING[num]}" in content, "رابط ناقص")  # الربط بLS
        check(f"الآثار الثلاثة: {name}", "Security Impact" in content and "Operational Impact" in content and "Testing Impact" in content, "أقسام غائبة")  # امتداد السلسلة
    referenced_ids = set(re.findall(r"ADR-(141[789]|142[0-9]|143[0-6])(?!\d)", "".join(read(rel) or "" for rel, _, _ in LS_DOCS)))  # معرفات داخل وثائق LS
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"ADR-{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-1417..1436 في وثائق LS يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    register = read("docs/engineering/development-environment/local-services/adr-register.md") or ""  # سجل القرارات
    check("سجل LS-018 يغطي القرارات العشرين", all(f"ADR-{n}" in register for n in range(1417, 1437)), "سجل ناقص")  # الاكتمال
    status_counts = {s: sum(1 for n in range(1417, 1437) if ADR_STATUS[n] == s) for s in ["Pending", "Conditional", "Proposed"]}  # التوزيع المحسوب
    check("توزيع حالة §20 (Pending ×11 · Conditional ×2 · Proposed ×7)", status_counts == {"Pending": 11, "Conditional": 2, "Proposed": 7} and "Pending ×11 · Conditional ×2 · Proposed ×7" in register, f"الحالة: {status_counts}")  # §20
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # السجل المركزي
    check("التسوية C-37 موثقة (معمارية الخدمات المحلية بجرد فعلي)", "C-37" in dec, "ناقصة")  # C-37
    check("المؤجل D-50 موثق (حدود §24 الثلاثة عشر وNOT AUTHORIZED الخماسي)", "D-50" in dec, "ناقص")  # D-50

    # ---------- [3] قيود §24 — لا تثبيت ولا إنشاء ولا تكوين ----------
    section("3) قيود §24 — تصميم-وثائقي بجرد فعلي (الخماسي NOT AUTHORIZED)")  # عنوان
    compose_src = (ROOT / "infrastructure/docker/docker-compose.yml").read_text(encoding="utf-8")  # القائم
    frozen_compose = ["postgres:16-alpine", "redis:7-alpine", "nexus-postgres", "nexus-redis", "nexus-backend", "nexus-celery", "nexus-web", "nexus_pgdata", "nexus_redisdata", "pg_isready", "redis-cli\", \"ping", "5432:5432", "6379:6379", "8000:8000", "3000:3000", "../database/init:/docker-entrypoint-initdb.d:ro", "migrate --noinput", "service_healthy", "govstack-nexus-dev", "celery -A config worker -l info", "خدمة Redis: التخزين المؤقت + وسيط طوابير Celery", "وسيط Celery عبر خدمة redis", "Redis العام عبر خدمة redis"]  # العناصر المجمدة
    check("compose كما هو (الخدمات الخمس والأحجام والفحوص والقاعدتين)", all(k in compose_src for k in frozen_compose), f"نواقص: {[k for k in frozen_compose if k not in compose_src]}")  # §24
    check("compose بلا Mailpit/MailHog/MinIO/Mock/Flower (فحص آلي = 0)", all(t not in compose_src.lower() for t in ["mailpit", "mailhog", "minio", "wiremock", "mockserver", "prism", "flower", "prometheus", "grafana"]), "خدمة جديدة")  # §24
    check("compose بلا healthchecks جديدة (فحصان فقط: postgres+redis)", compose_src.count("healthcheck:") == 2, f"الحالة: {compose_src.count('healthcheck:')} فحص")  # §24
    check("compose بلا منافذ جديدة (الأربعة القائمة حصراً)", all(p in compose_src for p in ["5432:5432", "6379:6379", "8000:8000", "3000:3000"]) and "8080" not in compose_src and "9090" not in compose_src and "1025" not in compose_src, "منفذ جديد")  # §24
    check("compose بلا تعريفات volumes إضافية", compose_src.count("nexus_pgdata") == 2 and compose_src.count("nexus_redisdata") == 2, "حجم جديد")  # §24 (mount + تعريف لكل حجم)
    settings_all = "".join((ROOT / "apps/backend/config/settings" / f).read_text(encoding="utf-8") for f in ["base.py", "development.py", "testing.py", "production.py"] if (ROOT / "apps/backend/config/settings" / f).exists())  # الإعدادات الأربع
    check("صفر EMAIL_ بالإعدادات (لا خدمة بريد — §24)", "EMAIL_" not in settings_all, "متغير بريد موجود")  # §24
    celery_src = (ROOT / "apps/backend/config/celery.py").read_text(encoding="utf-8")  # الكونفيغ
    check("config/celery.py كما هو (autodiscover — بلا beat_schedule)", "autodiscover_tasks" in celery_src and "beat_schedule" not in celery_src, "كونفيغ متغير")  # §24 (جدولة NOT REQUIRED)
    tasks_src = (ROOT / "apps/backend/apps/workers/tasks/health_tasks.py").read_text(encoding="utf-8") if (ROOT / "apps/backend/apps/workers/tasks/health_tasks.py").exists() else (ROOT / "apps/backend/workers/tasks/health_tasks.py").read_text(encoding="utf-8")  # المهمة الحية
    check("health_tasks.py كما هو (ping مرجعي — shared_task)", "ping" in tasks_src and "shared_task" in tasks_src, "مهمة متغيرة")  # §24 (بلا مهام أعمال جديدة)
    workers_root = next((ROOT / "apps/backend").rglob("workers"), None)  # دليل workers الفعلي
    schedules_readme = (workers_root / "schedules/README.md") if workers_root else None  # README الجدولة
    check("schedules/README.md كما هو (التفعيل عند أول مهمة دورية)", schedules_readme and schedules_readme.exists() and "سيتم تفعيل الجدولة الفعلية عند إدخال أول مهمة دورية" in schedules_readme.read_text(encoding="utf-8"), "README متغير")  # §24
    monitoring_readme = (workers_root / "monitoring/README.md") if workers_root else None  # README الرصد
    check("monitoring/README.md كما هو (Flower/Prometheus بمرحلة متقدمة)", monitoring_readme and monitoring_readme.exists() and "الخطة: دمج Flower أو مقاييس Prometheus في مرحلة البنية التحتية المتقدمة" in monitoring_readme.read_text(encoding="utf-8"), "README متغير")  # §24
    infra_readmes = [f"infrastructure/{d}/README.md" for d in ["cache", "monitoring", "security", "storage"]]  # الأدلة المعلنة
    check("infrastructure/{cache,monitoring,security,storage}/README.md كما هي", all((ROOT / r).exists() for r in infra_readmes), "دليل ناقص")  # §24 (بلا تكوينات جديدة)
    infra_children = sorted(p.name for d in infra_readmes for p in (ROOT / d).parent.iterdir() if p.name != "README.md")  # ما وراء README
    check("الأدلة الأربعة README-only (بلا تكوينات تخزين/رصد/أمن فعلية)", not infra_children, f"الحالة: {infra_children}")  # §24
    backend_py_count = len([p for p in (ROOT / "apps/backend").rglob("*.py") if "__pycache__" not in p.parts])  # الباك إند
    check("جرد الباك إند كما هو (84 ملفاً — لا Workers أو مهام جديدة)", backend_py_count == 84, f"الحالة: {backend_py_count}")  # §24
    modules_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # الوحدات
    check("صفر Models جديدة بالوحدات (45 ملفاً كما هي)", modules_py_count == 45, f"الحالة: {modules_py_count}")  # §24
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    check("صفر استيراد redis داخل modules (العزل البنيوي المستمر)", not any(m in modules_src_all for m in ["import redis", "from redis", "import celery", "from celery"]), "استيراد وسيط")  # §24/§5
    mig_files = [p.name for p in (ROOT / "apps/backend/modules/identity_access/infrastructure/persistence/migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو (لا Migrations جديدة)", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §24
    test_src = (ROOT / "apps/backend/config/settings/testing.py").read_text(encoding="utf-8")  # الاختبار
    check("testing.py كما هو (:memory: + MD5 + EAGER — عزل كامل عن الخدمات)", '\":memory:\"' in test_src and "MD5PasswordHasher" in test_src and "CELERY_TASK_ALWAYS_EAGER = True" in test_src, "إعدادات متغيرة")  # §24
    env_example = (ROOT / ".env.example").read_text(encoding="utf-8")  # القالب
    check(".env.example كما هو (STORAGE_BACKEND=local + S3 فارغة + AI_PROVIDER=none)", "STORAGE_BACKEND=local" in env_example and "STORAGE_S3_ENDPOINT=" in env_example and "STORAGE_S3_BUCKET=" in env_example and "AI_PROVIDER=none" in env_example and "EMAIL_" not in env_example, "قالب متغير")  # §24
    check(".env.example بلا متغيرات SMTP/Mock جديدة", "SMTP" not in env_example and "MOCK" not in env_example and "WEBHOOK" not in env_example, "متغير جديد")  # §24 (لا تكوينات خدمات مستقبلية)
    env_template_count = sum(1 for env in ["development", "staging", "production"] for f in [".env.example", "README.md"] if (ROOT / f"infrastructure/environments/{env}/{f}").exists())  # القوالب
    check("قوالب البيئات الثلاثة كما هي (6 ملفات)", env_template_count == 6, f"الحالة: {env_template_count}")  # §24
    check("لا .env فعلي بالمستودع", not (ROOT / ".env").exists(), "ملف .env موجود")  # §24
    makefile_src = (ROOT / "Makefile").read_text(encoding="utf-8")  # الملف
    check("Makefile كما هو (docker-up/down بcompose — بلا أوامر جديدة)", "docker compose -f infrastructure/docker/docker-compose.yml up -d" in makefile_src and "docker compose -f infrastructure/docker/docker-compose.yml down" in makefile_src, "Makefile متغير")  # §24
    ps1_files = sorted(p.name for p in (ROOT / "scripts/development").glob("*.ps1"))  # السكربتات
    check("سكربتات PowerShell الثلاث كما هي (لا سكربتات دورة حياة جديدة)", ps1_files == ["dev-commands.ps1", "dev-up.ps1", "setup-dev.ps1"], f"الحالة: {ps1_files}")  # §24
    gitignore_src = (ROOT / ".gitignore").read_text(encoding="utf-8")  # التجاهل
    check(".gitignore كما هو (.venv/ و*.sqlite3 و.env)", ".venv/" in gitignore_src and "*.sqlite3" in gitignore_src and ".env" in gitignore_src, "تجاهل متغير")  # §24
    check("لا .vscode/ منشأة", not (ROOT / ".vscode").exists(), "دليل منشأ")  # §24
    pyproject = read("apps/backend/pyproject.toml") or ""  # الاعتماديات
    frozen_deps = ['"Django>=5.1,<5.3"', '"djangorestframework>=3.15,<3.17"', '"celery[redis]>=5.4,<6"', '"redis>=5.0,<7"', '"python-dotenv>=1.0,<2"', '"psycopg[binary]>=3.2,<4"']  # الست
    check("اعتماديات التشغيل الست كما هي (لا خدمات إضافية)", all(d in pyproject for d in frozen_deps), "اعتمادية متغيرة")  # §24
    new_tools = ["mailpit", "minio", "wiremock", "prism", "mockserver", "flower", "prometheus", "grafana", "boto3", "django-storages"]  # أدوات الخدمات الممنوعة
    check("لا أدوات خدمات جديدة بpyproject (لا Mailpit/MinIO/Mock/Monitoring/S3)", not any(t in pyproject for t in new_tools), "أداة مثبتة")  # §24
    dev_block = pyproject.split("dev = [", 1)[1].split("]", 1)[0] if "dev = [" in pyproject else ""  # كتلة dev
    dev_packages = [l for l in dev_block.splitlines() if l.strip().startswith('\"')]  # البنود
    check("أدوات التطوير الثلاث كما هي (dev trio)", all(t in dev_block for t in ["pytest>=8.3,<9", "pytest-django>=4.9,<5", "ruff>=0.8,<1"]) and len(dev_packages) == 3, "اعتمادية جديدة")  # §24
    integrations_count = len([p for p in (ROOT / "integrations").rglob("*") if p.is_file()])  # التكاملات
    check("integrations كما هي (27 ملفاً — بلا Mock Servers فعلية)", integrations_count == 27, f"الحالة: {integrations_count}")  # §24
    package_dirs = sorted(p.name for p in (ROOT / "packages").iterdir() if not p.name.startswith("."))  # الحزم
    check("packages كما هي (تسع حزم)", package_dirs == ["api-client", "api-contracts", "design-system", "eslint-config", "i18n", "shared-types", "typescript-config", "ui", "utilities"], f"الحالة: {package_dirs}")  # §24
    lock = (ROOT / "pnpm-lock.yaml").read_text(encoding="utf-8", errors="ignore")  # القفل
    check("pnpm-lock.yaml كما هو (2946 سطراً)", lock.count("\n") == 2946, f"الحالة: {lock.count(chr(10))} سطر")  # §24
    web_src_files = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/web/src").rglob("*") if p.is_file())  # الواجهة
    check("apps/web/src كما هي (26 ملفاً)", len(web_src_files) == 26, f"الحالة: {len(web_src_files)}")  # §24
    precommit_src = (ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8")  # الخطافات
    check("pre-commit كما هو (v5.0.0/v0.8.4/v3.1.0)", "v5.0.0" in precommit_src and "v0.8.4" in precommit_src and "v3.1.0" in precommit_src, "خطافات متغيرة")  # §24
    ci_src = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")  # الخط القائم
    check("ci.yml كما هو (backend job كما هو)", 'python-version: "3.12"' in ci_src and "pytest tests/unit -q" in ci_src and "validate-backend-layers.py" in ci_src, "خط متغير")  # §24
    sql_files = [p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*.sql") if "node_modules" not in p.parts and "__pycache__" not in p.parts]  # SQL بالمستودع
    check("ملف SQL واحد كما هو (لا تخطيط قاعدة جديد)", sql_files == ["infrastructure/database/init/01-init.sql"], f"الحالة: {sql_files}")  # §24
    dump_files = [p.name for p in ROOT.rglob("*") if p.suffix in {".dump", ".backup", ".sql.gz"} and "node_modules" not in p.parts]  # النسخ
    check("صفر ملفات تخزين/نسخ جديدة (لا Object Storage فعلي)", not dump_files, f"الحالة: {dump_files}")  # §24
    test_files_present = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/backend/tests").rglob("*.py") if p.name != "__init__.py" and "__pycache__" not in p.parts)  # الاختبارات
    check("ملفات الاختبار الخمسة كما هي (لا اختبارات خدمات جديدة)", test_files_present == sorted(TEST_FILES), f"الحالة: {len(test_files_present)} ملف")  # §24 (اختبار المعتمدة فقط)
    test_count = sum((ROOT / rel).read_text(encoding="utf-8").count("def test_") for rel in TEST_FILES if (ROOT / rel).exists())  # الدوال
    check("22 اختباراً كما هي", test_count == 22, f"الحالة: {test_count}")  # §24
    prev = subprocess.run([sys.executable, str(ROOT / "scripts/validation/validate-phase-11.1.5.py")], capture_output=True, text=True, cwd=ROOT)  # سلف المرحلة
    check("فاحص المرحلة السابقة 11.1.5 يمر (سلسلة الاعتماديات)", prev.returncode == 0, prev.stdout[-160:] or prev.stderr[-160:])  # السلسلة
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # الحدود
    pytest_run = subprocess.run([sys.executable, "-m", "pytest", "--tb=short", "-q"], capture_output=True, text=True, cwd=ROOT / "apps/backend")  # الحي
    check("حزمة الاختبار المجمدة تمر حياً (22 passed على :memory: + EAGER)", pytest_run.returncode == 0 and "22 passed" in pytest_run.stdout, pytest_run.stdout[-160:] or pytest_run.stderr[-160:])  # §24

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    vreport = read("docs/validation/phase-11.1.6-validation-report.md")  # التحقق
    creport = read("docs/reports/phase-11.1.6-completion-report.md")  # الإكمال
    check("تقرير التحقق صادر (MVB-PH11.1.6-VR)", vreport is not None, "غائب")  # التحقق
    check("تقرير الإكمال صادر (MVB-PH11.1.6-CR)", creport is not None, "غائب")  # الإكمال
    check("التقارير تحمل حالة البوابة (PENDING APPROVAL + NOT AUTHORIZED الخماسي)", vreport is not None and creport is not None and all(s in vreport for s in ["PENDING APPROVAL", "Redis Installation: NOT AUTHORIZED", "Docker Compose Creation: NOT AUTHORIZED"]) and all(s in creport for s in ["PENDING APPROVAL", "Redis Installation: NOT AUTHORIZED", "Docker Compose Creation: NOT AUTHORIZED"]), "حالة ناقصة")  # §25

    # ---------- خلاصة معايير القبول (§22 — 20 بنداً) ----------
    section("خلاصة معايير القبول (§22)")  # عنوان
    def doc(rel: str) -> str:  # مساعد
        return read(rel) or ""  # المحتوى
    ls = "docs/engineering/development-environment/local-services/"  # الدليل
    ac = {  # خريطة البنود العشرين (§22)
        "AC-01 نطاق الخدمات معرف": "لا نضيف أي Local Service إلا إذا كانت هناك حاجة وظيفية أو هندسية واضحة تبرر وجودها" in doc(ls + "local-services-architecture.md") and "Redis Installation: NOT AUTHORIZED" in doc(ls + "local-services-architecture.md"),  # LS-001
        "AC-02 جرد الخدمات موثق": "**Must**" in doc(ls + "service-inventory.md") and "يجب عدم اعتبار جميع الخدمات مطلوبة في أول إصدار" in doc(ls + "service-inventory.md"),  # LS-002
        "AC-03 حاجة Redis مقيَّمة": "لا يتم إضافة Redis لمجرد أن المنصة تستخدم Django" in doc(ls + "redis-architecture.md") and "CONDITIONAL — PENDING APPROVAL" in doc(ls + "redis-architecture.md"),  # LS-003
        "AC-04 حاجة العامل مقيَّمة": "هذه أمثلة لحالات استخدام محتملة وليست وظائف منفذة" in doc(ls + "worker-architecture.md") and "لا يجوز تنفيذ عملية مالية أو حكومية حساسة بطريقة غير مضمونة التكرار دون تصميم واضح للـ Idempotency والـ Transaction Boundaries" in doc(ls + "worker-architecture.md"),  # LS-004
        "AC-05 استراتيجية الجدولة مقيَّمة": "NOT REQUIRED UNTIL A SCHEDULING USE CASE IS APPROVED" in doc(ls + "scheduling-specification.md") and "Celery Beat" in doc(ls + "scheduling-specification.md"),  # LS-005
        "AC-06 استراتيجية اختبار البريد معرفة": "المرشح الأول للتقييم، وليس أداة معتمدة نهائياً" in doc(ls + "email-testing-specification.md") and "عدم إرسال رسائل التطوير إلى عناوين حقيقية بالخطأ" in doc(ls + "email-testing-specification.md"),  # LS-006
        "AC-07 استراتيجية التخزين مقيَّمة": "يجب أن يستخدم Backend واجهة Storage مستقلة قدر الإمكان حتى لا يرتبط Domain بمنصة تخزين محددة" in doc(ls + "object-storage-specification.md") and "MinIO" in doc(ls + "object-storage-specification.md"),  # LS-007
        "AC-08 استراتيجية المحاكاة معرفة": "حسب نوع التكامل" in doc(ls + "api-mocking-specification.md") and "منع اعتبار Mock" in doc(ls + "api-mocking-specification.md"),  # LS-008
        "AC-09 متطلبات اختبار Webhooks موثقة": "Validate Event Authenticity" in doc(ls + "webhook-testing-specification.md") and "Prevent Replay Attacks" in doc(ls + "webhook-testing-specification.md"),  # LS-009
        "AC-10 استراتيجية الشبكة موثقة": "لا يتم اعتماد أرقام منافذ أو فتح منافذ خارجية قبل مراجعة البيئة الفعلية" in doc(ls + "networking-specification.md") and "5432" in doc(ls + "networking-specification.md"),  # LS-010
        "AC-11 دورة حياة الخدمات معرفة": "service_healthy" in doc(ls + "lifecycle-specification.md") and "لا يتم اعتماد Docker Compose كخيار نهائي قبل مراجعة Phase 11.1.7" in doc(ls + "lifecycle-specification.md"),  # LS-011
        "AC-12 متطلبات التكوين موثقة": "لا تضع Secrets داخل Git" in doc(ls + "configuration-specification.md") and "STORAGE_BACKEND=local" in doc(ls + "configuration-specification.md"),  # LS-012
        "AC-13 متطلبات الأمن معرفة": "يجب عدم اعتبار أن الخدمة آمنة لمجرد أنها تعمل محلياً" in doc(ls + "security-specification.md") and "Exposed Local Services" in doc(ls + "security-specification.md"),  # LS-013
        "AC-14 متطلبات الرصد معرفة": "يمكن تأجيل Prometheus وGrafana إلى مرحلة لاحقة" in doc(ls + "observability-specification.md") and "pg_isready" in doc(ls + "observability-specification.md"),  # LS-014
        "AC-15 متطلبات الموارد مقيَّمة": "قابلة للتشغيل على جهاز المطور دون استهلاك موارد غير ضروري" in doc(ls + "resource-requirements.md") and "Startup Time" in doc(ls + "resource-requirements.md"),  # LS-015
        "AC-16 ملامح التطوير موثقة": "التوصية المبدئية هي البدء بتقييم Profile A" in doc(ls + "development-profiles.md") and "C — Extended Development" in doc(ls + "development-profiles.md"),  # LS-016
        "AC-17 استراتيجية الاختبار معرفة": "يجب اختبار الخدمات المعتمدة فقط" in doc(ls + "testing-specification.md") and "Worker Execution" in doc(ls + "testing-specification.md"),  # LS-017
        "AC-18 القرارات المعمارية مسجلة": "Pending ×11 · Conditional ×2 · Proposed ×7" in doc(ls + "adr-register.md") and "ADR-1436" in doc(ls + "adr-register.md"),  # LS-018
        "AC-19 توافق الأدوات مراجع": "Windows Support" in doc(ls + "compatibility-review.md") and "لا تثبيت" in doc(ls + "compatibility-review.md"),  # LS-019
        "AC-20 المراجعة والاعتماد مسجلان": creport is not None and "PENDING APPROVAL" in creport,  # LS-020+CR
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
    print("✅ خرجات المرحلة الفرعية 11.1.6 مكتملة ومتسقة — الحالة: PROPOSED — PENDING APPROVAL (بوابة §25)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
