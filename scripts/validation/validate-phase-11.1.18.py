#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Phase 11.1.18 validator — Security Testing, Threat Modeling, Vulnerability Assessment & Security Validation Engineering (133 checks)."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ST = ROOT / "docs/security-testing"
DEC = ROOT / "docs/decisions"
SEC = ROOT / "docs/security"
ok = 0
fails = []


def check(name, cond):
    global ok
    if cond:
        ok += 1
    else:
        fails.append(name)


DOCS = [
    "security-testing-strategy.md", "system-threat-model.md", "stride-analysis.md",
    "attack-surface-inventory.md", "data-flow-diagrams.md", "attack-tree-models.md",
    "threat-risk-register.md", "sast-specification.md", "dast-specification.md",
    "sca-specification.md", "api-security-test-specification.md", "iam-security-test-specification.md",
    "database-security-test-specification.md", "file-security-test-specification.md",
    "infrastructure-security-test-specification.md", "container-security-test-specification.md",
    "iac-security-test-specification.md", "secrets-cryptographic-test-specification.md",
    "penetration-testing-governance.md", "fuzz-testing-specification.md",
    "ai-security-test-specification.md", "security-regression-test-strategy.md",
    "vulnerability-findings-register.md", "security-validation-metrics.md",
    "security-validation-report-template.md", "security-adr-register.md",
]
SECTIONS = ["## الغرض", "## النطاق", "## التفاصيل التقنية", "## الاعتماديات", "## معايير القبول", "## المراجع"]

# --- DOC ×26 ---
for i, name in enumerate(DOCS):
    p = ST / name
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    check(f"DOC-{i+1}:{name}", p.exists()
          and f"MVB-PH11.1.18-D-{111801+i}" in t
          and "Proposed — Pending Approval" in t
          and all(s in t for s in SECTIONS))

# --- LIT ×33 ---
LIT = [
    ("security-testing-strategy.md", "لا يكفي وجود ضابط أمني في الوثائق؛ يجب تحديد طريقة اختبار فعاليته"),
    ("security-testing-strategy.md", "يجب أن تكون الاختبارات محكومة بالنطاق والتصريح، خصوصاً عند التعامل مع أنظمة حكومية أو خارجية"),
    ("system-threat-model.md", "هذه مستويات مقترحة تحتاج إلى مواءمة مع سياسة تصنيف البيانات الحكومية المعتمدة لكل بيئة"),
    ("threat-risk-register.md", "هذه مصفوفة تخطيطية أولية، ويجب اعتماد تعريفات الاحتمالية والتأثير وحدود التصعيد رسمياً"),
    ("threat-risk-register.md", "لا يجوز قبول مخاطر Critical دون موافقة الجهة المخولة وتوثيق المبررات والضوابط التعويضية"),
    ("dast-specification.md", "يجب تشغيل الاختبارات على بيئة مخصصة ومصرح بها، وليس على أنظمة إنتاج حكومية أو خارجية دون موافقة مكتوبة"),
    ("container-security-test-specification.md", "لا يتم اعتماد أي أداة أو تشغيلها على بيئة فعلية قبل تحديد النطاق"),
    ("secrets-cryptographic-test-specification.md", "أي Secret يتم اكتشافه يجب التعامل معه كاحتمال تعرض حقيقي"),
    ("penetration-testing-governance.md", "لا تشمل هذه المرحلة تنفيذ Penetration Testing فعلياً"),
    ("ai-security-test-specification.md", "يجب الاستفادة من OWASP Top 10 for LLM Applications وMITRE ATLAS عند بناء هذه القدرات"),
    ("security-testing-strategy.md", "هذا الهيكل مقترح للتوثيق والتنظيم، ولا يعني إنشاء الملفات أو تشغيل الأدوات"),
    ("security-testing-strategy.md", "هذه سيناريوهات اختبار مقترحة، وليست نتائج اختبار فعلية"),
    ("database-security-test-specification.md", "يجب عدم استخدام بيانات حكومية حقيقية أو بيانات شخصية فعلية في الاختبارات دون تصريح وضوابط مناسبة"),
    ("security-testing-strategy.md", "لا تعتبر المرحلة مكتملة بمجرد إعداد المستندات"),
    ("data-flow-diagrams.md", "يجب تحديد البيانات الحساسة التي تعبر كل حد ثقة"),
    ("attack-tree-models.md", "يجب أن يربط كل مسار تهديداً بضابط أمني واختبار يثبت فعاليته"),
    ("file-security-test-specification.md", "يجب تحديد سياسة منفصلة للملفات المرفوعة"),
    ("sast-specification.md", "الأداة لا تضمن اكتشاف جميع الثغرات"),
    ("security-regression-test-strategy.md", "الاختبار الأمني ليس حدثاً لمرة واحدة"),
    ("vulnerability-findings-register.md", "يجب أن يكون لكل Finding حالة واضحة"),
    ("vulnerability-findings-register.md", "أي قبول للمخاطر يحتاج إلى جهة مخولة ومبررات موثقة"),
    ("security-validation-metrics.md", "لا توضع أهداف رقمية نهائية قبل وجود Baseline وقياس فعلي"),
    ("security-validation-report-template.md", "يجب أن يذكر كل تقرير بوضوح ما تم اختباره وما لم يتم اختباره"),
    ("security-testing-strategy.md", "يجب تحديد قواعد الاستثناءات وصلاحية قبول المخاطر بصورة رسمية"),
    ("security-testing-strategy.md", "A security control is not proven secure merely because it exists in an architecture document"),
    ("security-testing-strategy.md", "Design the defense. Model the threats. Test the controls. Verify the evidence. Manage the residual risk"),
    ("security-validation-report-template.md", "Final Status: PROPOSED — PENDING APPROVAL"),
    ("security-validation-report-template.md", "Threat Modeling: NOT PERFORMED"),
    ("security-validation-report-template.md", "Security Testing: NOT PERFORMED"),
    ("security-validation-report-template.md", "Vulnerability Assessment: NOT PERFORMED"),
    ("security-validation-report-template.md", "Penetration Testing: NOT AUTHORIZED"),
    ("security-validation-report-template.md", "Security Audit: NOT PERFORMED"),
    ("security-validation-report-template.md", "Completion: NOT APPROVED"),
]
for i, (f, s) in enumerate(LIT):
    t = (ST / f).read_text(encoding="utf-8")
    check(f"LIT-{i+1}", s in t)

# --- ST-001..015 ×1 + Gates §37 ×1 ---
strategy = (ST / "security-testing-strategy.md").read_text(encoding="utf-8")
check("ST-1:001..015", all(f"ST-{n:03d}" in strategy for n in range(1, 16)))
check("GATES-1:§37×8", all(g in strategy for g in [
    "Gate 1 Scope Approval", "Gate 2 Threat Modeling Review", "Gate 3 Test Strategy Approval",
    "Gate 4 Test Environment Readiness", "Gate 5 Security Testing Execution", "Gate 6 Findings Review",
    "Gate 7 Remediation and Retesting", "Gate 8 Final Security Validation"]))

# --- Chain ×4 ---
def adr_nums(pattern):
    out = []
    for p in sorted(DEC.glob("ADR-*.md")):
        m = re.match(pattern, p.stem)
        if m:
            out.append(int(m.group(1)))
    return out

chain = adr_nums(r"^ADR-(\d{6})-")
chain1118 = [n for n in chain if 111801 <= n <= 111824]
check("CHAIN-1:count24", len(chain1118) == 24)
check("CHAIN-2:no-shift", chain1118 == list(range(111801, 111825)))
proposed_all = all("PROPOSED" in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for n in chain1118) if chain1118 else False
check("CHAIN-3:PROPOSED", proposed_all)
tmpl_keys = ["السياق (Context)", "بيان المشكلة (Problem Statement)", "محددات القرار (Decision Drivers)",
             "البدائل (Options Considered)", "القرار (Decision) والمسوغة (Rationale)",
             "العواقب الأمنية (Security Consequences)", "العواقب التشغيلية (Operational Consequences)",
             "الحالة (Status) ومالك الاعتماد (Approval Owner)"]
tmpl_all = all(all(k in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for k in tmpl_keys) for n in chain1118) if chain1118 else False
links_all = all("](../security-testing/" in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for n in chain1118) if chain1118 else False
check("CHAIN-4:template-§32+link", tmpl_all and links_all)

# --- Separation ×4 (النقطة الفارقة الثامنة) ---
new1118 = [p.stem for p in DEC.glob("ADR-*.md") if re.match(r"^ADR-1118\d{2}-", p.stem)]
old_pentad = [p.stem for p in DEC.glob("ADR-*.md") if re.match(r"^ADR-1118\d-", p.stem)]
old_quad = [p.stem for p in DEC.glob("ADR-*.md") if re.match(r"^ADR-1118-", p.stem)]
check("SEP-1:new1118xx==24", len(new1118) == 24)
check("SEP-2:old-pentad1118x==10", len(old_pentad) == 10)
check("SEP-3:old-quad1118==1", len(old_quad) == 1 and "build-artifact" in old_quad[0])
chain1117 = [n for n in chain if 111701 <= n <= 111722]
check("SEP-4:chain1117-intact22", chain1117 == list(range(111701, 111723)))

# --- Legacy chains ×10 ---
check("LEG-1:11110..11115", len([n for n in adr_nums(r"^ADR-(\d{5})-") if 11110 <= n <= 11115]) == 6)
check("LEG-2:11121..11129", len([n for n in adr_nums(r"^ADR-(\d{5})-") if 11121 <= n <= 11129]) == 9)
check("LEG-3:11130..11136", len([n for n in adr_nums(r"^ADR-(\d{5})-") if 11130 <= n <= 11136]) == 7)
check("LEG-4:111101..111114", len([n for n in chain if 111101 <= n <= 111114]) == 14)
check("LEG-5:111201..111216", len([n for n in chain if 111201 <= n <= 111216]) == 16)
check("LEG-6:111301..111317", len([n for n in chain if 111301 <= n <= 111317]) == 17)
check("LEG-7:111401..111418", len([n for n in chain if 111401 <= n <= 111418]) == 18)
check("LEG-8:111501..111519", len([n for n in chain if 111501 <= n <= 111519]) == 19)
check("LEG-9:111601..111620", len([n for n in chain if 111601 <= n <= 111620]) == 20)
leg1117x = sorted(int(m.group(1)) for p in DEC.glob("ADR-1117?-*.md") if (m := re.match(r"^ADR-(\d{5})-", p.stem)))
check("LEG-10:ADR-11171..11179+obs", leg1117x == list(range(11171, 11180)))

# --- FROZEN ×15 (§36) ---
check("FROZEN-1:workflows==ci.yml", [p.name for p in (ROOT / ".github/workflows").glob("*")] == ["ci.yml"])
check("FROZEN-2:no-root-security", not (ROOT / "security").exists())
check("FROZEN-3:tests-security-legacy-unchanged", sorted(p.name for p in (ROOT / "tests/security").glob("*")) == ["README.md"])
check("FROZEN-4:no-security-validation-workflow", not (ROOT / ".github/workflows/security-validation").exists())
check("FROZEN-5:docs-security-flat", not any(p.is_dir() for p in SEC.iterdir()))
check("FROZEN-6:docs-security-testing-flat", not any(p.is_dir() for p in ST.iterdir()))
check("FROZEN-7:no-tf", not list(ROOT.glob("**/*.tf")) and not list(ROOT.glob("**/*.tfstate")))
check("FROZEN-8:no-keys-certs", not list(ROOT.glob("**/*.pem")) and not list(ROOT.glob("**/*.key")) and not list(ROOT.glob("**/*.p12")))
VENV_PIP = "/tmp/nexus-venv/bin/pip"
installed = ""
try:
    installed = subprocess.run([VENV_PIP, "list"], capture_output=True, text=True, timeout=120).stdout.lower()
except Exception:
    pass
check("FROZEN-9:no-semgrep", "semgrep" not in installed)
check("FROZEN-10:no-bandit", "bandit" not in installed)
check("FROZEN-11:no-safety", "safety" not in installed)
check("FROZEN-12:no-zap", "zap" not in installed and "owasp" not in installed)
check("FROZEN-13:ruff-live-installed", "ruff" in installed)
check("FROZEN-14:ci-yml-no-security-tools", not re.search(r"semgrep|bandit|sast|dast|trivy|snyk|sonarqube|zap", (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8"), re.I))
check("FROZEN-15:legacy-strategy-preserved", (ROOT / "docs/engineering/development-environment/testing/security-testing-strategy.md").exists())

# --- LIVE ×3 ---
ruff_run = subprocess.run(["/tmp/nexus-venv/bin/ruff", "check", "apps"], cwd=ROOT, capture_output=True, text=True, timeout=120)
check("LIVE-1:ruff-apps-clean", ruff_run.returncode == 0 and "All checks passed!" in ruff_run.stdout)
pytest_run = subprocess.run(["/tmp/nexus-venv/bin/python", "-m", "pytest", "-q", "--tb=no"], cwd=ROOT / "apps/backend", capture_output=True, text=True, timeout=300)
check("LIVE-2:pytest-22-passed", "22 passed" in pytest_run.stdout and "failed" not in pytest_run.stdout)
compose = (ROOT / "infrastructure/docker/docker-compose.yml").read_text(encoding="utf-8")
check("LIVE-3:compose-5-services", all(f"nexus-{n}" in compose for n in ["postgres", "redis", "backend", "celery", "web"]))

# --- AC ×26 ---
AC = [
    ("security-testing-strategy.md", "AC-01"),
    ("system-threat-model.md", "AC-02"),
    ("attack-surface-inventory.md", "AC-03"),
    ("system-threat-model.md", "AC-04"),
    ("stride-analysis.md", "AC-05"),
    ("data-flow-diagrams.md", "AC-06"),
    ("attack-tree-models.md", "AC-07"),
    ("threat-risk-register.md", "AC-08"),
    ("sast-specification.md", "AC-09"),
    ("dast-specification.md", "AC-10"),
    ("sca-specification.md", "AC-11"),
    ("api-security-test-specification.md", "AC-12"),
    ("iam-security-test-specification.md", "AC-13"),
    ("database-security-test-specification.md", "AC-14"),
    ("file-security-test-specification.md", "AC-15"),
    ("infrastructure-security-test-specification.md", "AC-16"),
    ("secrets-cryptographic-test-specification.md", "AC-18"),
    ("penetration-testing-governance.md", "AC-19"),
    ("fuzz-testing-specification.md", "AC-20"),
    ("ai-security-test-specification.md", "AC-21"),
    ("security-regression-test-strategy.md", "AC-22"),
    ("vulnerability-findings-register.md", "AC-23"),
    ("security-validation-metrics.md", "AC-24"),
    ("security-adr-register.md", "AC-25"),
    ("security-validation-report-template.md", "AC-26"),
]
for i, (f, ac) in enumerate(AC):
    check(f"AC-{i+1}:{ac}", ac in (ST / f).read_text(encoding="utf-8"))
check("AC-26b:AC-17-container+iac", "AC-17" in (ST / "container-security-test-specification.md").read_text(encoding="utf-8") and "AC-17" in (ST / "iac-security-test-specification.md").read_text(encoding="utf-8"))

# --- Registry ×3 ---
reg = (ROOT / "docs/architecture/repository/repository-decisions.md").read_text(encoding="utf-8")
check("REG-1:C-49", reg.count("C-49") == 1)
check("REG-2:D-63", reg.count("D-63") == 1)
check("REG-3:phase-11.1.18", "11.1.18 اختبار الأمن ونمذجة التهديدات" in reg)

# --- Legacy strategy link ×1 ---
check("LEGVAL-1:strategy-links-legacy-D-111209", "../engineering/development-environment/testing/security-testing-strategy.md" in (ST / "security-testing-strategy.md").read_text(encoding="utf-8"))

# --- VR/CR ×2 ---
vr = ROOT / "docs/validation/phase-11.1.18-validation-report.md"
cr = ROOT / "docs/reports/phase-11.1.18-completion-report.md"
vrt = vr.read_text(encoding="utf-8") if vr.exists() else ""
crt = cr.read_text(encoding="utf-8") if cr.exists() else ""
check("VR-1", vr.exists() and "133" in vrt and "EXIT 0" in vrt)
check("CR-1", cr.exists() and "PHASE 11.1.18 — DOCUMENTATION COMPLETE" in crt and "Penetration Testing: NOT AUTHORIZED" in crt)

# --- README/CHANGELOG ×2 ---
readme = (ROOT / "README.md").read_text(encoding="utf-8")
check("README-1", "PHASE 11.1.17 — Infrastructure Security, IAM, Secrets Management & Zero Trust Engineering" in readme and "11.1.18" in readme and "11.1.19" in readme)
chlog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
i17 = chlog.find("المرحلة الفرعية 11.1.17")
i16 = chlog.find("المرحلة الفرعية 11.1.16")
i18 = chlog.find("المرحلة الفرعية 11.1.18")
check("CHANGELOG-1", 0 < i16 and (i17 != -1 and i17 < i16) and (i18 != -1 and i18 < i17))

# --- الحالة الختامية ×2 ---
check("GATE-1:report-statuses", all(s in (ST / "security-validation-report-template.md").read_text(encoding="utf-8") for s in ["Final Status: PROPOSED — PENDING APPROVAL", "Threat Modeling: NOT PERFORMED", "Security Testing: NOT PERFORMED", "Vulnerability Assessment: NOT PERFORMED", "Penetration Testing: NOT AUTHORIZED", "Security Audit: NOT PERFORMED", "Completion: NOT APPROVED"]))
check("GATE-2:final-rule", "A security control is not proven secure merely because it exists in an architecture document" in strategy and "Design the defense. Model the threats. Test the controls. Verify the evidence. Manage the residual risk" in strategy and "لا تعتبر المرحلة مكتملة بمجرد إعداد المستندات" in strategy)

total = 133
print(f"phase-11.1.18: {ok}/{total} checks passed")
if fails:
    for f in fails:
        print(f"  FAIL: {f}")
    sys.exit(1)
sys.exit(0)
