#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
============================================================================
فاحص المرحلة 11.1.13 — Test Data, Mock Services & Local Integration
GOVSTACK NEXUS · MVB-PH11.1.13 · 2026-12-04
يتحقق: وثائق integration ×20 · سلسلة ADR-111301..111317 ×17 (بلا إزاحة) ·
سلامة السلاسل السلفية · قيود §27 المجمدة (صفر بيانات/محاكاة/compose) ·
الجسد الحي · السجل المركزي C-44/D-57 · AC ×22 (incl AC-21 لا تعارض مع
11.1.12) · VR/CR · README/CHANGELOG · فاحص 11.1.12
============================================================================
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # جذر المستودع
INTG = ROOT / "docs/engineering/development-environment/testing/integration"  # وثائق المرحلة
DEC = ROOT / "docs/decisions"  # القرارات
RESULTS = []  # النتائج

def check(name, cond, detail=""):  # تسجيل فحص
    RESULTS.append((bool(cond), name, str(detail)))  # إضافة

def rd(p):  # قراءة ملف
    return Path(p).read_text(encoding="utf-8")  # المحتوى

# أ) وثائق integration ×20 (20)
DOCS = [  # الخريطة
    ("test-data-architecture.md", "D-111301"),
    ("synthetic-data-specification.md", "D-111302"),
    ("factory-fixture-architecture.md", "D-111303"),
    ("database-seeding-policy.md", "D-111304"),
    ("scenario-data-catalog.md", "D-111305"),
    ("mock-services-architecture.md", "D-111306"),
    ("mock-api-specification.md", "D-111307"),
    ("govstack-simulator-specification.md", "D-111308"),
    ("identity-simulation-specification.md", "D-111309"),
    ("payment-simulation-specification.md", "D-111310"),
    ("messaging-simulation-specification.md", "D-111311"),
    ("webhook-simulation-specification.md", "D-111312"),
    ("object-storage-simulation-specification.md", "D-111313"),
    ("local-integration-environment.md", "D-111314"),
    ("environment-configuration-policy.md", "D-111315"),
    ("test-data-lifecycle-policy.md", "D-111316"),
    ("integration-diagnostics-specification.md", "D-111317"),
    ("tool-evaluation-report.md", "D-111318"),
    ("adr-register.md", "D-111319"),
    ("phase-readiness-report.md", "D-111320"),
]
SECTIONS = ["## الغرض", "## النطاق", "## التفاصيل التقنية", "## الاعتماديات", "## معايير القبول", "## المراجع"]  # الأقسام الست
for fname, did in DOCS:  # فحص كل وثيقة
    p = INTG / fname  # المسار
    if not p.exists():  # الوجود
        check(f"DOC {did}", False, "missing")  # ناقص
        continue  # التالي
    t = rd(p)  # المحتوى
    ok = (did in t) and ("Proposed — Pending Approval (بوابة §29)" in t) and all(s in t for s in SECTIONS)  # الشروط
    check(f"DOC {did} ({fname})", ok, f"missing={[s for s in SECTIONS if s not in t]}" if not ok else "ok")  # التسجيل

# ب) الحرفيات المقصودة (16)
lit = [  # (الاسم، الملف، النص الحرفي)
    ("LIT §3.1 designed-not-random", "test-data-architecture.md", "عشوائية بالكامل أو غير منظمة"),
    ("LIT §2 no-real-services", "test-data-architecture.md", "لا ينبغي أن تتطلب عملية تطوير كل ميزة الاتصال بالخدمات الحقيقية"),
    ("LIT §4.1 no-real-leak", "synthetic-data-specification.md", "دون أن تكشف بيانات حقيقية أو تعتمد على معلومات حساسة"),
    ("LIT §4.4 example-only", "synthetic-data-specification.md", "هذا المثال تعليمي، ولا يمثل مولداً تم إنشاؤه أو اعتماده للمشروع"),
    ("LIT §5.2 structure-not-files", "factory-fixture-architecture.md", "هذا هيكل مقترح، ولا يعني إنشاء هذه الملفات"),
    ("LIT §6.1 no-single-seed", "database-seeding-policy.md", "لا يجوز استخدام ملف Seed واحد لكل البيئات دون تحديد سياسة واضحة"),
    ("LIT §6.4 test-db-only", "database-seeding-policy.md", "لا يتم تنفيذ أي Seed قبل التأكد من أن قاعدة البيانات مخصصة للاختبار"),
    ("LIT §7.2 business-requirements", "scenario-data-catalog.md", "يجب ربط هذه السيناريوهات بمتطلبات الأعمال المعتمدة عند توفرها"),
    ("LIT §8.2 interfaces-not-mock", "mock-services-architecture.md", "وليس مع تفاصيل Mock Server مباشرة"),
    ("LIT §8.2 config-controlled", "mock-services-architecture.md", "وليس مبنياً على تغييرات يدوية داخل Business Logic"),
    ("LIT §9.2 no-server-per-service", "mock-api-specification.md", "عدم استخدام Mock Server منفصل لكل خدمة دون مبرر"),
    ("LIT §10.1 no-official-claim", "govstack-simulator-specification.md", "دون الادعاء بأنها تطبيقات رسمية أو متوافقة مع GovStack"),
    ("LIT §12.2 payment-incapable", "payment-simulation-specification.md", "غير قادرة على تنفيذ معاملات مالية حقيقية"),
    ("LIT §13.2 no-real-emails", "messaging-simulation-specification.md", "يجب ألا ترسل الاختبارات رسائل حقيقية إلى مستلمين خارجيين"),
    ("LIT §14.3 secret-not-enough", "webhook-simulation-specification.md", "لا يجوز اعتبار عنوان Webhook السري وحده آلية مصادقة كافية"),
    ("LIT §16.2 not-all-services", "local-integration-environment.md", "يجب ألا يتم تشغيل جميع الخدمات في كل مرة"),
]
for name, fname, needle in lit:  # فحص كل حرفية
    p = INTG / fname  # المسار
    check(name, p.exists() and needle in rd(p), fname)  # التسجيل

# ب2) حرفيات الفحص النهائي (4)
check("LIT §17.2 no-compose-now", "لا يتم إنشاء Docker Compose Files في هذه المرحلة" in rd(INTG / "local-integration-environment.md"), "local-integration-environment.md")  # الحرفية
check("LIT §18.1 names-not-config", "هذه أسماء توضيحية مقترحة، وليست إعدادات موجودة" in rd(INTG / "environment-configuration-policy.md"), "environment-configuration-policy.md")  # الحرفية
check("LIT §22 folders-when-needed", "لا ينبغي إنشاء كل هذه المجلدات مسبقاً" in rd(INTG / "phase-readiness-report.md"), "phase-readiness-report.md")  # الحرفية
check("LIT §29 final-status", "FINAL STATUS: PROPOSED — PENDING APPROVAL" in rd(INTG / "phase-readiness-report.md"), "phase-readiness-report.md")  # الحالة

# ج) سلسلة ADR ×17 (4)
adr_files = sorted(f for f in DEC.iterdir() if re.match(r"^ADR-1113\d{2}-.*\.md$", f.name))  # السلسلة الستّية الجديدة
check("ADR chain count == 17", len(adr_files) == 17, len(adr_files))  # العدد
adr_ids = {re.match(r"^(ADR-\d+)", f.stem).group(1) for f in adr_files}  # المعرفات
expected17 = {f"ADR-1113{i:02d}" for i in range(1, 18)}  # المتوقعة
check("ADR 111301..111317 exact set (no drift)", adr_ids == expected17, sorted(adr_ids ^ expected17))  # بلا إزاحة
adr_bodies = [rd(f) for f in adr_files]  # المحتويات
check("ADR all PROPOSED (§23 literal)", all("حالة §23 الحرفية: PROPOSED" in b for b in adr_bodies) if adr_bodies else False, len(adr_bodies))  # الحالة
reg = rd(INTG / "adr-register.md")  # السجل
missing_ids = [a for a in sorted(expected17) if a not in reg]  # الناقص
check("ADR register lists ×17", not missing_ids, f"missing={missing_ids}")  # التسجيل

# د) سلامة السلاسل السلفية (4)
def chain_count(pattern):  # عدّ سلسلة بنمط دقيق
    return len([f for f in DEC.iterdir() if re.match(pattern, f.name)])  # العدد
check("Old chain ADR-11121..11129 preserved (9)", chain_count(r"^ADR-1112\d-.*\.md$") == 9, chain_count(r"^ADR-1112\d-.*\.md$"))  # السلامة
check("Old chain ADR-11130..11136 preserved (7)", chain_count(r"^ADR-1113\d-.*\.md$") == 7, chain_count(r"^ADR-1113\d-.*\.md$"))  # السلامة
check("Prior chain 111101..111114 preserved (14)", chain_count(r"^ADR-1111\d{2}-.*\.md$") == 14, chain_count(r"^ADR-1111\d{2}-.*\.md$"))  # السلامة
check("Prior chain 111201..111216 preserved (16)", chain_count(r"^ADR-1112\d{2}-.*\.md$") == 16, chain_count(r"^ADR-1112\d{2}-.*\.md$"))  # السلامة

# هـ) قيود §27 المجمدة (13)
factfix = [p for p in ROOT.glob("apps/backend/**/*factory*")] + [p for p in ROOT.glob("apps/backend/**/*fixture*")] + list(ROOT.glob("apps/backend/**/conftest.py"))  # المصانع
check("FROZEN no factories/fixtures/conftest", len(factfix) == 0, factfix)  # القيد
check("FROZEN no simulators dir", not (ROOT / "integrations/govstack/simulators").exists(), "integrations/govstack/simulators")  # القيد
check("FROZEN no local-integration infra dir", not (ROOT / "infrastructure/local-integration").exists(), "infrastructure/local-integration")  # القيد
check("FROZEN compose files == 1 (frozen)", len(list(ROOT.glob("infrastructure/docker/docker-compose*.yml"))) == 1, "docker-compose.yml ×1")  # القيد
compose = rd(ROOT / "infrastructure/docker/docker-compose.yml").lower()  # الملف الحي
check("FROZEN compose has no mock/mailpit/minio services", ("mock" not in compose) and ("mailpit" not in compose) and ("minio" not in compose), "frozen compose")  # القيد
settings_txt = "\n".join(rd(p) for p in (ROOT / "apps/backend/config/settings").glob("*.py"))  # الإعدادات
check("FROZEN no TEST_*/MOCK_* in settings", ("TEST_DATABASE_URL" not in settings_txt) and ("MOCK_IDENTITY_URL" not in settings_txt) and ("TEST_MODE" not in settings_txt), "settings ×5")  # القيد
envfiles = list((ROOT / "infrastructure/environments").rglob(".env.example"))  # قوالب البيئة
env_txt = "\n".join(rd(p) for p in envfiles) if envfiles else ""  # المحتوى
check("FROZEN no TEST_*/MOCK_* in env examples", ("TEST_DATABASE_URL" not in env_txt) and ("MOCK_PAYMENT_URL" not in env_txt), f"{len(envfiles)} env examples")  # القيد
ci = rd(ROOT / ".github/workflows/ci.yml")  # CI
check("FROZEN ci.yml no mock/testdata steps", ("MOCK_" not in ci) and ("TEST_MODE" not in ci) and ("wiremock" not in ci.lower()), "ci.yml")  # القيد
pyproj = rd(ROOT / "apps/backend/pyproject.toml")  # مشروع الخلفية
banned = ["factory_boy", "faker", "coverage", "hypothesis", "mutmut", "playwright", "schemathesis", "testcontainers", "respx", "pytest-mock", "responses", "msw"]  # المحظورات
leaked = [b for b in banned if b in pyproj.lower()]  # التسرب
check("FROZEN no testdata/mock deps in pyproject", not leaked, leaked)  # القيد
check("FROZEN dev trio intact", all(s in pyproj for s in ['"pytest>=8.3,<9"', '"pytest-django>=4.9,<5"', '"ruff>=0.8,<1"']), "trio")  # القيد
rootpkg = rd(ROOT / "package.json").lower()  # الجذر
check("FROZEN root package.json no msw/wiremock", ("msw" not in rootpkg) and ("wiremock" not in rootpkg) and ("mockserver" not in rootpkg), "root package.json")  # القيد
be_py = len(list(ROOT.glob("apps/backend/**/*.py")))  # الخلفية
check("FROZEN backend == 84 py files", be_py == 84, be_py)  # العدد
migs = [p.name for p in ROOT.glob("apps/backend/**/migrations/*.py") if p.name != "__init__.py"]  # الترحيلات
check("FROZEN migrations == 0001 only", migs == ["0001_initial.py"], migs)  # القيد

# و) الجسد الحي (3)
tp = rd(ROOT / "apps/backend/config/settings/testing.py")  # الإعدادات
check("LIVE testing.py :memory:+EAGER", ('":memory:"' in tp) and ("CELERY_TASK_ALWAYS_EAGER = True" in tp), "testing.py")  # الحي
bb = len([d for d in (ROOT / "integrations/govstack/building-blocks").iterdir() if d.is_dir()])  # الكتل
check("LIVE building-blocks == 7 dirs", bb == 7, bb)  # الجرد
check("LIVE adapters == 4 dirs", len([d for d in (ROOT / "integrations/govstack/adapters").iterdir() if d.is_dir()]) == 4, "identity/registry/payments/messaging")  # الجرد

# ز) AC ×22 موزعة (1)
all_docs = "\n".join(rd(INTG / f) for f, _ in DOCS)  # النصوص
acs = [f"AC-{i:02d}" for i in range(1, 23)]  # المعرفات
missing_ac = [a for a in acs if a not in all_docs]  # الناقص
check("AC coverage AC-01..AC-22 across docs", not missing_ac, f"missing={missing_ac}")  # التغطية

# ح) AC-21 لا تعارض مع 11.1.12 — التقاطعات الموثقة (1)
prior_ids = ["D-111206", "D-111207", "D-111208", "D-111209", "D-111213", "D-111215"]  # التقاطعات
missing_prior = [a for a in prior_ids if a not in all_docs]  # الناقص
check("AC-21 cross-references to 11.1.12 docs", not missing_prior, f"missing={missing_prior}")  # الاتساق

# ط) السجل المركزي (3)
rep = rd(ROOT / "docs/architecture/repository/repository-decisions.md")  # السجل
check("REG C-44 registered", "C-44" in rep and "11.1.13" in rep, "repository-decisions.md")  # التسجيل
check("REG D-57 registered", "D-57" in rep and "Mock Services Setup: NOT AUTHORIZED" in rep, "repository-decisions.md")  # التسجيل
check("REG C-44 mentions ADR-111301..111317 chain", "ADR-111301..111317" in rep, "chain literal")  # السلسلة

# ي) السلسلة السلفية من الفاحصين (1)
check("PRIOR validator 11.1.12 present", (ROOT / "scripts/validation/validate-phase-11.1.12.py").exists(), "chain")  # السلسلة

# ك) VR/CR (2)
VR = ROOT / "docs/validation/phase-11.1.13-validation-report.md"  # التحقق
CR = ROOT / "docs/reports/phase-11.1.13-completion-report.md"  # الإكمال
VR_LITS = ["PROPOSED — PENDING APPROVAL", "Data Generation: NOT AUTHORIZED", "Mock Services Setup: NOT AUTHORIZED", "External Connections: NOT AUTHORIZED", "No test data, mock service, simulator, or local integration infrastructure has been created or executed."]  # الحرفيات
def rpt_ok(p):  # فحص تقرير
    if not p.exists():  # الوجود
        return False, "missing"  # ناقص
    t = rd(p)  # المحتوى
    miss = [l for l in VR_LITS if l not in t]  # الناقص
    return (not miss), f"missing={miss}"  # النتيجة
v_ok, v_d = rpt_ok(VR)  # التحقق
check("VR validation report + literals", v_ok, v_d)  # التسجيل
c_ok, c_d = rpt_ok(CR)  # التحقق
check("CR completion report + literals", c_ok, c_d)  # التسجيل

# ل) README/CHANGELOG (2)
readme = rd(ROOT / "README.md")  # القراءة
chlog = rd(ROOT / "CHANGELOG.md")  # القراءة
check("README 11.1.13 current + NEXT 11.1.14", ("11.1.13" in readme) and ("11.1.14" in readme) and ("Test Automation" in readme), "README.md")  # التحديث
check("CHANGELOG section 11.1.13 + 11.1.12 approved", ("11.1.13" in chlog) and ("11.1.12" in chlog), "CHANGELOG.md")  # التحديث

# النتيجة
ok = sum(1 for a, _, _ in RESULTS if a)  # الناجح
bad = len(RESULTS) - ok  # الفاشل
for a, n, d in RESULTS:  # الطباعة
    print(("✓" if a else "✗") + f" {n}" + (f" — {d}" if (not a and d) else ""))  # السطر
print(f"\n{ok}✓/{bad}✗ من {len(RESULTS)} فحصاً — validate-phase-11.1.13")  # الخلاصة
sys.exit(0 if bad == 0 else 1)  # الشفرة
