#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
============================================================================
فاحص المرحلة 11.1.14 — Test Automation, CI Quality Integration & Pipeline
GOVSTACK NEXUS · MVB-PH11.1.14 · 2026-12-04
يتحقق: وثائق automation ×17 · سلسلة ADR-111401..111418 ×18 (بلا إزاحة) ·
سلامة السلاسل السلفية الخمس + الأربعية القديمة · قيود §26 المجمدة · الجسد
الحي (ci.yml/package.json/pyproject/tests placeholders) · السجل C-45/D-58 ·
AC ×22 + TA ×12 · VR/CR · README/CHANGELOG · فاحص 11.1.13
============================================================================
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # جذر المستودع
AUTO = ROOT / "docs/engineering/development-environment/testing/automation"  # وثائق المرحلة
DEC = ROOT / "docs/decisions"  # القرارات
RESULTS = []  # النتائج

def check(name, cond, detail=""):  # تسجيل فحص
    RESULTS.append((bool(cond), name, str(detail)))  # إضافة

def rd(p):  # قراءة ملف
    return Path(p).read_text(encoding="utf-8")  # المحتوى

# أ) وثائق automation ×17 (17)
DOCS = [  # الخريطة
    ("test-automation-architecture.md", "D-111401"),
    ("unified-test-execution.md", "D-111402"),
    ("frontend-test-automation.md", "D-111403"),
    ("backend-test-automation.md", "D-111404"),
    ("api-contract-testing.md", "D-111405"),
    ("integration-orchestration.md", "D-111406"),
    ("e2e-testing-strategy.md", "D-111407"),
    ("ci-pipeline-architecture.md", "D-111408"),
    ("quality-gates-policy.md", "D-111409"),
    ("test-reporting-standard.md", "D-111410"),
    ("failure-diagnostics.md", "D-111411"),
    ("flaky-governance.md", "D-111412"),
    ("parallelization-strategy.md", "D-111413"),
    ("ci-security.md", "D-111414"),
    ("pipeline-performance.md", "D-111415"),
    ("adr-register.md", "D-111416"),
    ("acceptance-report.md", "D-111417"),
]
SECTIONS = ["## الغرض", "## النطاق", "## التفاصيل التقنية", "## الاعتماديات", "## معايير القبول", "## المراجع"]  # الأقسام الست
for fname, did in DOCS:  # فحص كل وثيقة
    p = AUTO / fname  # المسار
    if not p.exists():  # الوجود
        check(f"DOC {did}", False, "missing")  # ناقص
        continue  # التالي
    t = rd(p)  # المحتوى
    ok = (did in t) and ("Proposed — Pending Approval (بوابة §27)" in t) and all(s in t for s in SECTIONS)  # الشروط
    check(f"DOC {did} ({fname})", ok, f"missing={[s for s in SECTIONS if s not in t]}" if not ok else "ok")  # التسجيل

# ب) الحرفيات المقصودة (22)
lit = [  # (الاسم، الملف، النص الحرفي)
    ("LIT §3.1 proposed-not-existing", "test-automation-architecture.md", "هذا مخطط معماري مقترح، وليس وصفاً لمسار CI موجود حالياً"),
    ("LIT §3.1 fe-be-independence", "test-automation-architecture.md", "استقلالية أدوات الاختبار الخاصة بالـ Frontend والـ Backend"),
    ("LIT §4.1 no-folder-dependence", "unified-test-execution.md", "يجب ألا تعتمد أتمتة الاختبارات على وجود المطور داخل مجلد محدد"),
    ("LIT §4.3 design-examples-only", "unified-test-execution.md", "أمثلة تصميمية، وليست أوامر موجودة"),
    ("LIT §4.3 no-assumed-runnable", "unified-test-execution.md", "لا يجوز افتراض أن جميع هذه الأوامر قابلة للتنفيذ حالياً"),
    ("LIT §5.1 candidates-not-installed", "frontend-test-automation.md", "ليست أدوات مثبتة أو معتمدة"),
    ("LIT §5.2E rtl-completeness", "frontend-test-automation.md", "لا يُعتبر اختبار الواجهة مكتملاً إذا تجاهل تجربة اللغة العربية واتجاه RTL"),
    ("LIT §7.5 impact-analysis-required", "api-contract-testing.md", "لا يُسمح باعتبار تغيير العقد آمناً دون تحليل أثره"),
    ("LIT §8.3 minimal-services", "integration-orchestration.md", "أقل عدد ممكن من الخدمات المطلوبة"),
    ("LIT §9.2 match-scope-first", "e2e-testing-strategy.md", "يجب مطابقتها مع النطاق الوظيفي المعتمد قبل التنفيذ"),
    ("LIT §9.3 no-heavy-e2e-always", "e2e-testing-strategy.md", "لا يلزم تشغيل جميع اختبارات E2E الثقيلة"),
    ("LIT §11.1 gha-not-approved-yet", "ci-pipeline-architecture.md", "لا يُعتبر GitHub Actions معتمداً حتى مراجعة منصة الاستضافة الفعلية وقرار المشروع"),
    ("LIT §11.4 documented-exception-only", "ci-pipeline-architecture.md", "باستثناء استثناء رسمي موثق ومصرح به"),
    ("LIT §12.3 coverage-not-correctness", "quality-gates-policy.md", "Code Coverage لا تثبت صحة النظام"),
    ("LIT §13.4 skip-not-success", "test-reporting-standard.md", "QUARANTINED نجاحاً تلقائياً"),
    ("LIT §14.3 classify-before-retry", "failure-diagnostics.md", "قبل اتخاذ قرار بإعادة تشغيل الاختبار"),
    ("LIT §15.3 retry-not-hiding", "flaky-governance.md", "لا يجوز استخدام Retry Mechanism لإخفاء"),
    ("LIT §16.3 no-security-skip", "parallelization-strategy.md", "إسقاط اختبارات الأمان أو الاختبارات الحرجة"),
    ("LIT §17.1 ci-sensitive", "ci-security.md", "اعتبار CI بيئة تنفيذ حساسة"),
    ("LIT §18.2 not-local-only", "pipeline-performance.md", "لا تعتمد على نجاح الاختبارات محلياً فقط"),
    ("LIT §19.2 measure-first", "pipeline-performance.md", "يجب قياس الأداء أولاً، ثم إجراء التحسينات بناءً على البيانات الفعلية"),
    ("LIT §20.2 owner-approval", "acceptance-report.md", "اعتمادها من مسؤول المشروع قبل تطبيقها"),
]
for name, fname, needle in lit:  # فحص كل حرفية
    p = AUTO / fname  # المسار
    check(name, p.exists() and needle in rd(p), fname)  # التسجيل

# ب2) حرفيات الفحص النهائي (4)
check("LIT §21 folders-when-needed", "عند الحاجة الفعلية فقط" in rd(AUTO / "acceptance-report.md"), "acceptance-report.md")  # الحرفية
check("LIT §24 docs-not-execution", "استيفاء معايير توثيق التصميم لا يثبت" in rd(AUTO / "acceptance-report.md"), "acceptance-report.md")  # الحرفية
check("LIT §27 final-gate", "اعتماداً على هذا المستند وحده" in rd(AUTO / "acceptance-report.md"), "acceptance-report.md")  # الحرفية
check("LIT §27 final-status", "FINAL STATUS" in rd(AUTO / "acceptance-report.md") or "Approval | PENDING" in rd(AUTO / "acceptance-report.md"), "acceptance-report.md")  # الحالة

# ج) سلسلة ADR ×18 (4)
adr_files = sorted(f for f in DEC.iterdir() if re.match(r"^ADR-1114\d{2}-.*\.md$", f.name))  # السلسلة الجديدة
check("ADR chain count == 18", len(adr_files) == 18, len(adr_files))  # العدد
adr_ids = {re.match(r"^(ADR-\d+)", f.stem).group(1) for f in adr_files}  # المعرفات
expected18 = {f"ADR-1114{i:02d}" for i in range(1, 19)}  # المتوقعة
check("ADR 111401..111418 exact set (no drift)", adr_ids == expected18, sorted(adr_ids ^ expected18))  # بلا إزاحة
adr_bodies = [rd(f) for f in adr_files]  # المحتويات
check("ADR all PROPOSED (§22 literal)", all("حالة §22 الحرفية: PROPOSED" in b for b in adr_bodies) if adr_bodies else False, len(adr_bodies))  # الحالة
reg = rd(AUTO / "adr-register.md")  # السجل
missing_ids = [a for a in sorted(expected18) if a not in reg]  # الناقص
check("ADR register lists ×18", not missing_ids, f"missing={missing_ids}")  # التسجيل

# د) سلامة السلاسل السلفية (6)
def chain_count(pattern):  # عدّ سلسلة بنمط دقيق
    return len([f for f in DEC.iterdir() if re.match(pattern, f.name)])  # العدد
check("Old chain ADR-11121..11129 preserved (9)", chain_count(r"^ADR-1112\d-.*\.md$") == 9, chain_count(r"^ADR-1112\d-.*\.md$"))  # السلامة
check("Old chain ADR-11130..11136 preserved (7)", chain_count(r"^ADR-1113\d-.*\.md$") == 7, chain_count(r"^ADR-1113\d-.*\.md$"))  # السلامة
check("Old 4-digit ADR-1114-ci-pipeline preserved (1)", (DEC / "ADR-1114-ci-pipeline-architecture.md").exists(), "ADR-1114 ≠ ADR-111401")  # التمايز الرقمي
check("Prior chain 111101..111114 preserved (14)", chain_count(r"^ADR-1111\d{2}-.*\.md$") == 14, chain_count(r"^ADR-1111\d{2}-.*\.md$"))  # السلامة
check("Prior chain 111201..111216 preserved (16)", chain_count(r"^ADR-1112\d{2}-.*\.md$") == 16, chain_count(r"^ADR-1112\d{2}-.*\.md$"))  # السلامة
check("Prior chain 111301..111317 preserved (17)", chain_count(r"^ADR-1113\d{2}-.*\.md$") == 17, chain_count(r"^ADR-1113\d{2}-.*\.md$"))  # السلامة

# هـ) قيود §26 المجمدة (14)
check("FROZEN workflows == 1 (ci.yml only)", [p.name for p in (ROOT / ".github/workflows").glob("*.yml")] == ["ci.yml"], ".github/workflows")  # القيد
ci_lines = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8").splitlines()  # سطور CI
check("CI line47 pytest tests/unit", "python -m pytest tests/unit -q" in ci_lines[46], ci_lines[46].strip())  # الحرفية
check("CI line61 pnpm test", "pnpm test" in ci_lines[60], ci_lines[60].strip())  # الحرفية
check("CI cache pnpm live", "cache: pnpm" in "\n".join(ci_lines), "ci.yml")  # الجسد
rootpkg = rd(ROOT / "package.json")  # الجذر
webpkg = rd(ROOT / "apps/web/package.json")  # تطبيق الويب
check("FROZEN root scripts test=turbo+backend:test", ('"test": "turbo run test"' in rootpkg) and ('"backend:test"' in rootpkg), "package.json")  # القيد
check("FROZEN web has no test/test:e2e script", ('"test"' not in webpkg) and ("test:e2e" not in webpkg), "apps/web/package.json")  # القيد
pyproj = rd(ROOT / "apps/backend/pyproject.toml")  # الخلفية
check("FROZEN dev trio intact", all(s in pyproj for s in ['"pytest>=8.3,<9"', '"pytest-django>=4.9,<5"', '"ruff>=0.8,<1"']), "trio")  # القيد
banned = ["coverage", "hypothesis", "factory_boy", "faker", "pytest-mock", "testcontainers", "playwright", "gitleaks", "semgrep", "bandit", "codeql", "trivy", "schemathesis", "pact", "respx", "responses"]  # المحظورات
leaked = [b for b in banned if b in pyproj.lower()]  # التسرب
check("FROZEN no new deps in pyproject", not leaked, leaked)  # القيد
be_py = len(list(ROOT.glob("apps/backend/**/*.py")))  # الخلفية
check("FROZEN backend == 84 py files", be_py == 84, be_py)  # العدد
tests_dir = ROOT / "apps/backend/tests"  # شجرة الاختبارات
t_py = len(list(tests_dir.glob("**/*.py")))  # الملفات
t_files = len(list(tests_dir.glob("**/test_*.py")))  # الاختبارات
placeholders = {d: len(list((tests_dir / d).glob("*"))) for d in ("contract", "integration", "functional")}  # الـplaceholders
check("FROZEN tests tree 11py/5tests + 3 placeholders", t_py == 11 and t_files == 5 and all(v == 1 for v in placeholders.values()), f"{t_py}/{t_files}/{placeholders}")  # القيد
fe_tests = len([p for p in ROOT.glob("packages/**/*.test.ts") if "node_modules" not in p.parts])  # الواجهة
check("FROZEN vitest test files == 3", fe_tests == 3, fe_tests)  # العدد
migs = [p.name for p in ROOT.glob("apps/backend/**/migrations/*.py") if p.name != "__init__.py"]  # الترحيلات
check("FROZEN migrations == 0001 only", migs == ["0001_initial.py"], migs)  # القيد
cov = [p.name for p in ROOT.glob(".coverage*")] + [p.name for p in ROOT.glob("coverage.xml")] + list(ROOT.glob("htmlcov"))  # التقارير
check("FROZEN no coverage artifacts", len(cov) == 0, cov)  # القيد
check("FROZEN no CODEOWNERS", not (ROOT / ".github/CODEOWNERS").exists(), "CODEOWNERS")  # القيد
check("FROZEN no scripts/testing dir", not (ROOT / "scripts/testing").exists(), "scripts/testing")  # القيد
root_tests = len([f for f in (ROOT / "tests").glob("**/*") if f.is_file()])  # جذر tests
check("FROZEN root tests/ == 5 READMEs", root_tests == 5, root_tests)  # القيد

# و) الجسد الحي (2)
tp = rd(ROOT / "apps/backend/config/settings/testing.py")  # الإعدادات
check("LIVE testing.py :memory:+EAGER", ('":memory:"' in tp) and ("CELERY_TASK_ALWAYS_EAGER = True" in tp), "testing.py")  # الحي
venv = Path("/tmp/nexus-venv/bin/python")  # بيئة الفحص
py = str(venv) if venv.exists() else sys.executable  # المفسر
r = subprocess.run([py, "-m", "pytest", "-q"], cwd=ROOT / "apps/backend", capture_output=True, text=True, timeout=600)  # التشغيل
check("LIVE pytest 22 passed", "22 passed" in (r.stdout + r.stderr), r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr.strip()[:120])  # النتيجة

# ز) AC ×22 + TA ×12 موزعة (2)
all_docs = "\n".join(rd(AUTO / f) for f, _ in DOCS)  # النصوص
missing_ac = [a for a in [f"AC-{i:02d}" for i in range(1, 23)] if a not in all_docs]  # الناقص
check("AC coverage AC-01..AC-22 across docs", not missing_ac, f"missing={missing_ac}")  # التغطية
missing_ta = [a for a in [f"TA-{i:03d}" for i in range(1, 13)] if a not in all_docs]  # الناقص
check("TA coverage TA-001..TA-012 across docs", not missing_ta, f"missing={missing_ta}")  # التغطية

# ح) السجل المركزي (3)
rep = rd(ROOT / "docs/architecture/repository/repository-decisions.md")  # السجل
check("REG C-45 registered", "C-45" in rep and "11.1.14" in rep, "repository-decisions.md")  # التسجيل
check("REG D-58 registered", "D-58" in rep and "CI Execution: NOT PERFORMED" in rep, "repository-decisions.md")  # التسجيل
check("REG C-45 mentions ADR-111401..111418 chain", "ADR-111401..111418" in rep, "chain literal")  # السلسلة

# ط) السلسلة السلفية من الفاحصين (1)
check("PRIOR validator 11.1.13 present", (ROOT / "scripts/validation/validate-phase-11.1.13.py").exists(), "chain")  # السلسلة

# ك) VR/CR (2)
VR = ROOT / "docs/validation/phase-11.1.14-validation-report.md"  # التحقق
CR = ROOT / "docs/reports/phase-11.1.14-completion-report.md"  # الإكمال
VR_LITS = ["PROPOSED — PENDING APPROVAL", "Tool Installation: NOT AUTHORIZED", "Configuration Changes: NOT AUTHORIZED", "CI Execution: NOT PERFORMED", "لا يتم الانتقال إلى التنفيذ اعتماداً على هذا المستند وحده."]  # الحرفيات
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
check("README 11.1.14 current + NEXT 11.1.15", ("11.1.14" in readme) and ("11.1.15" in readme), "README.md")  # التحديث
check("CHANGELOG section 11.1.14 + 11.1.13 approved", ("11.1.14" in chlog) and ("11.1.13" in chlog), "CHANGELOG.md")  # التحديث

# النتيجة
ok = sum(1 for a, _, _ in RESULTS if a)  # الناجح
bad = len(RESULTS) - ok  # الفاشل
for a, n, d in RESULTS:  # الطباعة
    print(("✓" if a else "✗") + f" {n}" + (f" — {d}" if (not a and d) else ""))  # السطر
print(f"\n{ok}✓/{bad}✗ من {len(RESULTS)} فحصاً — validate-phase-11.1.14")  # الخلاصة
sys.exit(0 if bad == 0 else 1)  # الشفرة
