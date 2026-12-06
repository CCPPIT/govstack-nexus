#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
============================================================================
فاحص المرحلة 11.1.12 — Automated Testing Environment & Test Infrastructure
GOVSTACK NEXUS · MVB-PH11.1.12 · 2026-12-04
يتحقق: وثائق testing ×17 · سلسلة ADR-111201..111216 ×16 · سلامة السلاسل
السلفية · قيود §27 المجمدة · الجسد الحي (pytest/vitest/testing.py/ci.yml) ·
السجل المركزي C-43/D-56 · AC ×22 · VR/CR · README/CHANGELOG · فاحص 11.1.11
============================================================================
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # جذر المستودع
TESTING = ROOT / "docs/engineering/development-environment/testing"  # مجلد الوثائق
DEC = ROOT / "docs/decisions"  # مجلد القرارات
RESULTS = []  # نتائج الفحوص

def check(name, cond, detail=""):  # تسجيل فحص واحد
    RESULTS.append((bool(cond), name, str(detail)))  # إضافة للنتائج

def rd(p):  # قراءة ملف نصي
    return Path(p).read_text(encoding="utf-8")  # المحتوى

# أ) وثائق testing ×17 — الوجود والمعرف والحالة والأقسام الست
DOCS = [  # خريطة الوثائق إلى معرفاتها
    ("testing-architecture.md", "D-111201"),
    ("testing-strategy.md", "D-111202"),
    ("frontend-testing-specification.md", "D-111203"),
    ("backend-testing-specification.md", "D-111204"),
    ("database-testing-specification.md", "D-111205"),
    ("api-contract-testing-specification.md", "D-111206"),
    ("test-data-management-policy.md", "D-111207"),
    ("test-isolation-policy.md", "D-111208"),
    ("security-testing-strategy.md", "D-111209"),
    ("e2e-testing-specification.md", "D-111210"),
    ("performance-testing-strategy.md", "D-111211"),
    ("ci-testing-pipeline-specification.md", "D-111212"),
    ("test-reporting-specification.md", "D-111213"),
    ("flaky-test-governance.md", "D-111214"),
    ("tool-evaluation-report.md", "D-111215"),
    ("adr-register.md", "D-111216"),
    ("phase-readiness-report.md", "D-111217"),
]
SECTIONS = ["## الغرض", "## النطاق", "## التفاصيل التقنية", "## الاعتماديات", "## معايير القبول", "## المراجع"]  # الأقسام الست
for fname, did in DOCS:  # فحص كل وثيقة
    p = TESTING / fname  # المسار
    if not p.exists():  # الوجود أولاً
        check(f"DOC {did}", False, "missing")
        continue  # التالي
    t = rd(p)  # المحتوى
    ok = (did in t) and ("Proposed — Pending Approval (بوابة §29)" in t) and all(s in t for s in SECTIONS)  # الشروط
    check(f"DOC {did} ({fname})", ok, f"sections={[s for s in SECTIONS if s not in t]}" if not ok else "ok")

# ب) الحرفيات المقصودة (13)
lit = [  # (اسم الفحص، الملف، النص الحرفي)
    ("LIT §3.1 layers-not-all", "testing-architecture.md", "لا يلزم تنفيذ كل مستوى في كل تغيير"),
    ("LIT §3.2 pyramid-fast-majority", "testing-architecture.md", "عدد الاختبارات السريعة والمعزولة أكبر عادةً"),
    ("LIT §4.3 target-not-built", "testing-architecture.md", "بنية مستهدفة، وليست دليلاً على إنشاء أي بيئة"),
    ("LIT §4.2 citizen-data-ban", "test-isolation-policy.md", "بيانات المواطنين الحقيقية"),
    ("LIT §10.3 no-huge-fixtures", "test-data-management-policy.md", "Fixtures ضخمة"),
    ("LIT §5.1 candidates-eval", "frontend-testing-specification.md", "مرشحة للتقييم"),
    ("LIT §6.1+§9.3 backend-candidates+integration", "backend-testing-specification.md", "لا يلزم اعتمادها جميعاً"),
    ("LIT §9.3 keep-real-integration", "backend-testing-specification.md", "اختبارات تكامل محدودة"),
    ("LIT §8.2 openapi-vs-consumer", "api-contract-testing-specification.md", "متى يكون اختبار OpenAPI كافياً"),
    ("LIT §11.3 authz-backend-reject", "security-testing-strategy.md", "لا يكفي اختبار أن المستخدم يرى الواجهة المناسبة"),
    ("LIT §14.2 no-arbitrary-sleeps", "e2e-testing-specification.md", "Arbitrary Sleeps"),
    ("LIT §16.3 no-invented-numbers", "performance-testing-strategy.md", "اختراع أرقام أداء"),
    ("LIT §19 retry-not-fix", "flaky-test-governance.md", "إعادة المحاولة ليست بديلاً"),
]
for name, fname, needle in lit:  # فحص كل حرفية
    p = TESTING / fname  # المسار
    check(name, p.exists() and needle in rd(p), fname)

# ب2) حرفيات الفحص النهائي (3)
check("LIT §22.1 not-for-fame", "مشهورة" in rd(TESTING / "tool-evaluation-report.md"), "tool-evaluation-report.md")  # حرفية الأدوات
check("LIT §28 evidence-required", "Evidence" in rd(TESTING / "phase-readiness-report.md"), "phase-readiness-report.md")  # حرفية الأدلة
check("LIT §29 final-status-literal", "PROPOSED — PENDING APPROVAL" in rd(TESTING / "phase-readiness-report.md"), "phase-readiness-report.md")  # حالة البوابة

# ج) سلسلة ADR ×16 — الوجود والحالة والتسجيل (4)
ADR_IDS = [f"ADR-1112{i:02d}" for i in range(1, 17)]  # 111201..111216
adr_files = sorted(DEC.glob("ADR-1112[0-1][0-9]-*.md"))  # ملفات السلسلة
check("ADR chain count == 16", len(adr_files) == 16, len(adr_files))  # العدد
adr_bodies = {f.name: rd(f) for f in adr_files}  # المحتويات
check("ADR all PROPOSED (§23 literal)", all("حالة §23 الحرفية: PROPOSED" in b for b in adr_bodies.values()) if adr_bodies else False, len(adr_bodies))  # الحالة
check("ADR all Pending Approval", all("Proposed — Pending Approval (بوابة §29)" in b for b in adr_bodies.values()) if adr_bodies else False, "بوابة §29")  # البوابة
reg = rd(TESTING / "adr-register.md")  # سجل القرارات
missing_ids = [a for a in ADR_IDS if a not in reg]  # المعرفات الناقصة
check("ADR register lists ×16", not missing_ids, f"missing={missing_ids}")  # التسجيل

# د) سلامة السلاسل السلفية (3)
old9 = sorted(DEC.glob("ADR-1112[1-9]-*.md"))  # سلسلة 11.1.1 القديمة
check("Old chain ADR-11121..11129 preserved (9)", len(old9) == 9, len(old9))  # السلامة
chain11 = sorted(DEC.glob("ADR-1111[0-9][0-9]-*.md"))  # سلسلة 11.1.11
check("Prior chain ADR-111101..111114 preserved (14)", len(chain11) == 14, len(chain11))  # السلامة
expected16 = {f"ADR-1112{i:02d}" for i in range(1, 17)}  # المجموعة المتوقعة
import re  # التعابير النمطية
actual16 = {re.match(r"^(ADR-\d+)", f.stem).group(1) for f in adr_files if re.match(r"^(ADR-\d+)", f.stem)}  # المجموعة الفعلية (بادئة المعرف)
check("ADR 111201..111216 exact set (no drift)", actual16 == expected16, sorted(actual16 ^ expected16))  # بلا إزاحة

# هـ) قيود §27 المجمدة (10)
conftest = list(ROOT.glob("apps/backend/**/conftest.py"))  # ملفات conftest
check("FROZEN no conftest.py", len(conftest) == 0, conftest)  # القيد
factfix = [p for p in ROOT.glob("apps/backend/**/*factory*")] + [p for p in ROOT.glob("apps/backend/**/*fixture*")] + [p for p in ROOT.glob("apps/backend/**/factories/**")]  # ملفات المصانع
check("FROZEN no factories/fixtures files", len(factfix) == 0, factfix)  # القيد
vitconf = [p for p in ROOT.glob("**/vitest.config.*") if "node_modules" not in p.parts]  # إعدادات vitest
check("FROZEN no vitest.config.*", len(vitconf) == 0, vitconf)  # القيد
pyproj = rd(ROOT / "apps/backend/pyproject.toml")  # مشروع الخلفية
trio_ok = all(s in pyproj for s in ['"pytest>=8.3,<9"', '"pytest-django>=4.9,<5"', '"ruff>=0.8,<1"'])  # الثلاثي
check("FROZEN dev trio intact", trio_ok, "pyproject dev-group")  # القيد
banned = ["factory_boy", "Faker", "coverage", "hypothesis", "mutmut", "playwright", "schemathesis", "testcontainers"]  # المحظورات
leaked = [b for b in banned if b.lower() in pyproj.lower()]  # التسربات
check("FROZEN no new test deps in pyproject", not leaked, leaked)  # القيد
be_py = len(list(ROOT.glob("apps/backend/**/*.py")))  # ملفات الخلفية
check("FROZEN backend == 84 py files", be_py == 84, be_py)  # العدد
t_py = len(list(ROOT.glob("apps/backend/tests/**/*.py")))  # ملفات الاختبار الشاملة
t_files = len(list(ROOT.glob("apps/backend/tests/**/test_*.py")))  # ملفات الاختبار الفعلية
check("FROZEN tests tree == 11 py / 5 test files", t_py == 11 and t_files == 5, f"{t_py}/{t_files}")  # العدد
fe_tests = sorted(p for p in ROOT.glob("packages/**/*.test.ts") if "node_modules" not in p.parts)  # اختبارات الواجهة
check("FROZEN vitest test files == 3", len(fe_tests) == 3, [p.name for p in fe_tests])  # العدد
migs = [p.name for p in ROOT.glob("apps/backend/**/migrations/*.py") if p.name != "__init__.py"]  # الترحيلات
check("FROZEN migrations == 0001 only", migs == ["0001_initial.py"], migs)  # القيد
ci = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8").splitlines()  # سطور CI
check("CI line47 pytest tests/unit", "python -m pytest tests/unit -q" in ci[46], ci[46].strip())  # السطر 47
check("CI line61 pnpm test", "pnpm test" in ci[60], ci[60].strip())  # السطر 61

# و) سكربتات الاختبار المجمدة (2)
root_pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))  # الجذر
pk_ok = root_pkg.get("scripts", {}).get("test") == "turbo run test"  # السكربت الحي
for pk in ("design-system", "i18n", "utilities"):  # الحزم الثلاث
    sp = json.loads((ROOT / f"packages/{pk}/package.json").read_text(encoding="utf-8")).get("scripts", {}).get("test")  # سكربت الحزمة
    pk_ok = pk_ok and sp == "vitest run"  # التحقق
check("FROZEN test scripts root+3pkgs", pk_ok, "turbo run test + vitest run ×3")  # القيد

# ز) الجسد الحي (7)
tp = rd(ROOT / "apps/backend/config/settings/testing.py")  # إعدادات الاختبار
check("LIVE testing.py :memory:", '":memory:"' in tp, "testing.py")  # القاعدة
check("LIVE testing.py EAGER", "CELERY_TASK_ALWAYS_EAGER = True" in tp, "testing.py")  # المهام
check("LIVE testing.py MD5 hasher", "MD5PasswordHasher" in tp, "testing.py")  # التشفير
ut = rd(ROOT / "packages/utilities/tests/utilities.test.ts")  # اختبار utilities
check("LIVE utilities WS-009 public-api", ("WS-009" in ut) and ("cn, isRtlLocale, slugify" in ut) and ("الـ Public API الرسمي للحزمة حصراً" in ut), "utilities.test.ts")  # الحي
i18n_live = (ROOT / "packages/i18n/src/config/locales.ts").exists() and (ROOT / "packages/i18n/src/messages/dictionaries.ts").exists() and (ROOT / "packages/i18n/src/utilities/direction.ts").exists()  # RTL الحي
check("LIVE i18n RTL trio (locales+dictionaries+direction)", i18n_live, "packages/i18n/src")  # الحي
venv = Path("/tmp/nexus-venv/bin/python")  # بيئة الفحص
py = str(venv) if venv.exists() else sys.executable  # المفسر
r = subprocess.run([py, "-m", "pytest", "-q"], cwd=ROOT / "apps/backend", capture_output=True, text=True, timeout=600)  # التشغيل الكامل (testpaths=tests)
check("LIVE pytest 22 passed", "22 passed" in (r.stdout + r.stderr), r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr.strip()[:120])  # النتيجة

# ح) السجل المركزي C-43/D-56 (3)
rep = rd(ROOT / "docs/architecture/repository/repository-decisions.md")  # السجل
check("REG C-43 registered", "C-43" in rep and "11.1.12" in rep, "repository-decisions.md")  # القرار
check("REG D-56 registered", "D-56" in rep and "Tool Installation: NOT AUTHORIZED" in rep, "repository-decisions.md")  # القرار
check("REG C-43 mentions ADR-111201..111216 chain", "ADR-111201..111216" in rep, "chain literal")  # السلسلة

# ط) AC ×22 موزعة على الوثائق (1)
all_docs = "\n".join(rd(TESTING / f) for f, _ in DOCS)  # نصوص الوثائق
acs = [f"AC-{i:02d}" for i in range(1, 23)]  # المعرفات
missing_ac = [a for a in acs if a not in all_docs]  # الناقص
check("AC coverage AC-01..AC-22 across docs", not missing_ac, f"missing={missing_ac}")  # التغطية

# ي) السلسلة السلفية من الفاحصين (1)
check("PRIOR validator 11.1.11 present", (ROOT / "scripts/validation/validate-phase-11.1.11.py").exists(), "chain")  # السلسلة

# ك) VR/CR (2)
VR = ROOT / "docs/validation/phase-11.1.12-validation-report.md"  # تقرير التحقق
CR = ROOT / "docs/reports/phase-11.1.12-completion-report.md"  # تقرير الإغلاق
VR_LITS = ["PROPOSED — PENDING APPROVAL", "Tool Installation: NOT AUTHORIZED", "Infrastructure Changes: NOT AUTHORIZED", "Tool Selection: PENDING EVALUATION", "No testing infrastructure has been created, installed, executed, or authorized."]  # الحرفيات
def vr_ok(p):  # فحص تقرير
    if not p.exists():  # الوجود
        return False, "missing"  # ناقص
    t = rd(p)  # المحتوى
    miss = [l for l in VR_LITS if l not in t]  # الناقص
    return (not miss), f"missing={miss}"  # النتيجة
v_ok, v_d = vr_ok(VR)  # التحقق
check("VR validation report + literals", v_ok, v_d)  # التسجيل
c_ok, c_d = vr_ok(CR)  # التحقق
check("CR completion report + literals", c_ok, c_d)  # التسجيل

# ل) README/CHANGELOG (2)
readme = rd(ROOT / "README.md")  # القراءة
chlog = rd(ROOT / "CHANGELOG.md")  # القراءة
check("README 11.1.12 current + NEXT 11.1.13", ("11.1.12" in readme) and ("11.1.13" in readme) and ("Test Data, Mock Services" in readme), "README.md")  # التحديث
check("CHANGELOG section 11.1.12 + 11.1.11 approved-by-paste", ("11.1.12" in chlog) and ("11.1.11" in chlog), "CHANGELOG.md")  # التحديث

# النتيجة النهائية
ok = sum(1 for a, _, _ in RESULTS if a)  # الناجح
bad = len(RESULTS) - ok  # الفاشل
for a, n, d in RESULTS:  # الطباعة
    print(("✓" if a else "✗") + f" {n}" + (f" — {d}" if (not a and d) else ""))  # السطر
print(f"\n{ok}✓/{bad}✗ من {len(RESULTS)} فحصاً — validate-phase-11.1.12")  # الخلاصة
sys.exit(0 if bad == 0 else 1)  # الشفرة
