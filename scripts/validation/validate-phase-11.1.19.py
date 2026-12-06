#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Phase 11.1.19 validator — Security Operations, Monitoring, Incident Detection & Response Engineering (135 checks)."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OPS = ROOT / "docs/security-operations"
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
    "security-operations-architecture.md", "security-monitoring-specification.md", "logging-architecture.md",
    "security-event-taxonomy.md", "event-normalization-specification.md", "siem-evaluation.md",
    "detection-engineering-specification.md", "detection-rules-catalog.md", "threat-intelligence-integration.md",
    "security-alert-management.md", "incident-management-specification.md", "incident-response-plan.md",
    "incident-classification-matrix.md", "incident-response-team-raci.md", "security-runbook-catalog.md",
    "forensic-readiness-specification.md", "evidence-management-policy.md", "security-dashboard-specification.md",
    "security-operations-kpi-catalog.md", "security-governance-policies.md", "multi-tenant-monitoring-specification.md",
    "ai-security-monitoring-specification.md", "security-operations-adr-register.md", "security-operations-risk-register.md",
    "security-operations-validation-report-template.md",
]
SECTIONS = ["## الغرض", "## النطاق", "## التفاصيل التقنية", "## الاعتماديات", "## معايير القبول", "## المراجع"]

# --- DOC ×25 ---
for i, name in enumerate(DOCS):
    p = OPS / name
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    check(f"DOC-{i+1}:{name}", p.exists()
          and f"MVB-PH11.1.19-D-{111901+i}" in t
          and "Proposed — Pending Approval" in t
          and all(s in t for s in SECTIONS))

# --- LIT ×33 ---
LIT = [
    ("security-operations-architecture.md", "هذا نموذج معماري مقترح، وليس وصفاً لبنية تشغيلية موجودة"),
    ("security-operations-architecture.md", "لا يعني اعتماد هذه المرحلة إنشاء مركز SOC فعلي؛ بل تصميم المتطلبات اللازمة له"),
    ("logging-architecture.md", "هذا نموذج بيانات توضيحي فقط، وليس سجلاً حقيقياً"),
    ("logging-architecture.md", "منع تسجيل Passwords"),
    ("security-event-taxonomy.md", "ليس كل حدث أمني حادثاً مؤكداً؛ قد يكون الحدث طبيعياً أو إنذاراً كاذباً"),
    ("event-normalization-specification.md", "هذا سيناريو افتراضي لتوضيح تحليل الأحداث، وليس ادعاء بوجود حادث"),
    ("siem-evaluation.md", "اختيار المنصة يعتمد على التكلفة، وحجم الأحداث، ومكان استضافة البيانات، والقدرات التشغيلية، ومتطلبات سيادة البيانات الحكومية"),
    ("siem-evaluation.md", "SIEM Selection Status: PENDING APPROVAL"),
    ("detection-rules-catalog.md", "هذه قواعد مقترحة تحتاج إلى ضبطها واختبارها على بيانات واقعية مناسبة"),
    ("threat-intelligence-integration.md", "عدم حظر موارد تلقائياً دون سياسة معتمدة"),
    ("security-alert-management.md", "الهدف هو تقليل الضوضاء وتحسين جودة التنبيهات، وليس زيادة عددها"),
    ("incident-response-plan.md", "كل إجراء يجب أن يكون مصرحاً به، وأن يراعي أثره على الخدمات الحكومية"),
    ("incident-response-team-raci.md", "قد يجمع فريق صغير أكثر من دور، لكن يجب عدم إلغاء فصل المسؤوليات في القرارات الحساسة"),
    ("forensic-readiness-specification.md", "يجب عدم تعديل الدليل الأصلي أثناء التحليل متى كان ذلك ممكناً"),
    ("security-monitoring-specification.md", "لا ينبغي اعتماد جميع هذه الأدوات دفعة واحدة؛ يجب اختيار الحد الأدنى الذي يحقق متطلبات المراقبة المعتمدة"),
    ("security-monitoring-specification.md", "يمكن مشاركة بعض مصادر البيانات والأدوات، لكن الأهداف والسياسات والصلاحيات تختلف"),
    ("security-dashboard-specification.md", "بحيث لا تستطيع جهة الاطلاع على بيانات أو حوادث جهة أخرى"),
    ("security-operations-kpi-catalog.md", "يجب تحديد Baseline قبل وضع أهداف رقمية نهائية"),
    ("security-governance-policies.md", "يجب تحديد متطلبات الإبلاغ القانوني حسب الدولة والجهة المعنية، وعدم افتراض مدة قانونية واحدة لجميع الأسواق"),
    ("multi-tenant-monitoring-specification.md", "يجب الموازنة بين المراقبة المركزية وعزل بيانات كل حكومة"),
    ("ai-security-monitoring-specification.md", "يجب تسجيل العمليات المؤثرة للوكيل مع الحفاظ على سرية البيانات وعدم تسجيل الأسرار أو المعلومات الحساسة بلا ضرورة"),
    ("security-operations-adr-register.md", "الهيكل التالي مقترح للتنظيم، ولا يعني إنشاء أي ملفات أو مجلدات حالياً"),
    ("security-operations-adr-register.md", "كل قرار يجب أن يحتوي على Context وOptions وDecision وRationale وConsequences وApproval Status"),
    ("security-operations-validation-report-template.md", "كل إجراء تشغيلي يحتاج إلى نطاق واضح وموافقة مستقلة"),
    ("security-operations-validation-report-template.md", "Security Operations is not simply collecting logs or installing a SIEM platform"),
    ("security-operations-validation-report-template.md", "Collect the signals. Detect the threats. Investigate the incidents. Contain the impact. Recover safely. Learn continuously"),
    ("security-operations-validation-report-template.md", "Phase 11.1.19: PROPOSED — PENDING APPROVAL"),
    ("security-operations-validation-report-template.md", "Security Monitoring: NOT DEPLOYED"),
    ("security-operations-validation-report-template.md", "SIEM: NOT SELECTED"),
    ("security-operations-validation-report-template.md", "Detection Rules: NOT IMPLEMENTED"),
    ("security-operations-validation-report-template.md", "Incident Response: NOT OPERATIONAL"),
    ("security-operations-validation-report-template.md", "Security Audit: NOT PERFORMED"),
    ("security-operations-validation-report-template.md", "Completion: NOT APPROVED"),
]
for i, (f, s) in enumerate(LIT):
    t = (OPS / f).read_text(encoding="utf-8")
    check(f"LIT-{i+1}", s in t)

# --- ID sets ×5 + Gates §31 ×1 ---
strategy = (OPS / "security-operations-architecture.md").read_text(encoding="utf-8")
check("IDS-1:SOC-001..014", all(f"SOC-{n:03d}" in strategy for n in range(1, 15)))
check("IDS-2:EVT-001..010", all(f"EVT-{n:03d}" in (OPS / "security-event-taxonomy.md").read_text(encoding="utf-8") for n in range(1, 11)))
check("IDS-3:DET-001..012", all(f"DET-{n:03d}" in (OPS / "detection-rules-catalog.md").read_text(encoding="utf-8") for n in range(1, 13)))
check("IDS-4:INC-001..012", all(f"INC-{n:03d}" in (OPS / "incident-management-specification.md").read_text(encoding="utf-8") for n in range(1, 13)))
check("IDS-5:RB-001..012", all(f"RB-{n:03d}" in (OPS / "security-runbook-catalog.md").read_text(encoding="utf-8") for n in range(1, 13)))
check("GATES-1:§31×8", all(g in (OPS / "security-operations-validation-report-template.md").read_text(encoding="utf-8") for g in [
    "Gate 1 Monitoring Scope Approval", "Gate 2 Logging Architecture Review", "Gate 3 SIEM and Tooling Decision",
    "Gate 4 Detection Engineering Review", "Gate 5 Incident Response Approval", "Gate 6 Forensic Readiness Review",
    "Gate 7 Operational Readiness", "Gate 8 Final Governance Approval"]))

# --- Chain ×4 ---
def adr_nums(pattern):
    out = []
    for p in sorted(DEC.glob("ADR-*.md")):
        m = re.match(pattern, p.stem)
        if m:
            out.append(int(m.group(1)))
    return out

chain = adr_nums(r"^ADR-(\d{6})-")
chain1119 = [n for n in chain if 111901 <= n <= 111922]
check("CHAIN-1:count22", len(chain1119) == 22)
check("CHAIN-2:no-shift", chain1119 == list(range(111901, 111923)))
proposed_all = all("PROPOSED" in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for n in chain1119) if chain1119 else False
check("CHAIN-3:PROPOSED", proposed_all)
tmpl_keys = ["السياق (Context)", "بيان المشكلة (Problem Statement)", "محددات القرار (Decision Drivers)",
             "البدائل (Options Considered)", "القرار (Decision) والمسوغة (Rationale)",
             "العواقب الأمنية (Security Consequences)", "العواقب التشغيلية (Operational Consequences)",
             "الحالة (Status) ومالك الاعتماد (Approval Owner)"]
tmpl_all = all(all(k in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for k in tmpl_keys) for n in chain1119) if chain1119 else False
links_all = all("](../security-operations/" in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for n in chain1119) if chain1119 else False
check("CHAIN-4:template-§26+link", tmpl_all and links_all)

# --- Separation ×4 (النقطة الفارقة التاسعة) ---
new1119 = [p.stem for p in DEC.glob("ADR-*.md") if re.match(r"^ADR-1119\d{2}-", p.stem)]
old_pentad = [p.stem for p in DEC.glob("ADR-*.md") if re.match(r"^ADR-1119\d-", p.stem)]
old_quad = [p.stem for p in DEC.glob("ADR-*.md") if re.match(r"^ADR-1119-", p.stem)]
check("SEP-1:new1119xx==22", len(new1119) == 22)
check("SEP-2:old-pentad1119x==10", len(old_pentad) == 10)
check("SEP-3:old-quad1119==1", len(old_quad) == 1 and "infrastructure-as-code" in old_quad[0])
chain1118 = [n for n in chain if 111801 <= n <= 111824]
check("SEP-4:chain1118-intact24", chain1118 == list(range(111801, 111825)))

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

# --- FROZEN ×15 (§30) ---
check("FROZEN-1:workflows==ci.yml", [p.name for p in (ROOT / ".github/workflows").glob("*")] == ["ci.yml"])
check("FROZEN-2:no-root-security", not (ROOT / "security").exists())
check("FROZEN-3:tests-security-legacy-unchanged", sorted(p.name for p in (ROOT / "tests/security").glob("*")) == ["README.md"])
check("FROZEN-4:no-security-operations-workflow", not (ROOT / ".github/workflows/security-operations").exists())
check("FROZEN-5:docs-security-flat", not any(p.is_dir() for p in SEC.iterdir()))
check("FROZEN-6:docs-security-operations-flat", not any(p.is_dir() for p in OPS.iterdir()))
check("FROZEN-7:governance-legacy-unchanged", sorted(p.name for p in (ROOT / "governance").iterdir() if p.is_dir()) == ["compliance", "open-source", "policies", "security"])
check("FROZEN-8:no-tf", not list(ROOT.glob("**/*.tf")) and not list(ROOT.glob("**/*.tfstate")))
check("FROZEN-9:no-keys-certs", not list(ROOT.glob("**/*.pem")) and not list(ROOT.glob("**/*.key")) and not list(ROOT.glob("**/*.p12")))
VENV_PIP = "/tmp/nexus-venv/bin/pip"
installed = ""
try:
    installed = subprocess.run([VENV_PIP, "list"], capture_output=True, text=True, timeout=120).stdout.lower()
except Exception:
    pass
check("FROZEN-10:no-siem-platforms", not any(x in installed for x in ["wazuh", "splunk", "sentinel", "elasticsearch"]))
check("FROZEN-11:no-monitoring-stack", not any(x in installed for x in ["prometheus", "grafana", "opensearch", "thehive", "misp"]))
check("FROZEN-12:ci-yml-no-monitoring-tools", not re.search(r"wazuh|splunk|sentinel|prometheus|grafana|opensearch|siem|fluent", (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8"), re.I))
check("FROZEN-13:legacy-logging-preserved", (SEC / "security-logging-specification.md").exists() and (SEC / "incident-response-plan.md").exists())
check("FROZEN-14:legacy-strategy-preserved", (ROOT / "docs/engineering/development-environment/testing/security-testing-strategy.md").exists())
infra_dirs = sorted(p.name for p in (ROOT / "infrastructure").iterdir() if p.is_dir())
check("FROZEN-15:infra-7-dirs", infra_dirs == ["cache", "database", "docker", "environments", "monitoring", "security", "storage"])

# --- LIVE ×3 ---
ruff_run = subprocess.run(["/tmp/nexus-venv/bin/ruff", "check", "apps"], cwd=ROOT, capture_output=True, text=True, timeout=120)
check("LIVE-1:ruff-apps-clean", ruff_run.returncode == 0 and "All checks passed!" in ruff_run.stdout)
pytest_run = subprocess.run(["/tmp/nexus-venv/bin/python", "-m", "pytest", "-q", "--tb=no"], cwd=ROOT / "apps/backend", capture_output=True, text=True, timeout=300)
check("LIVE-2:pytest-22-passed", "22 passed" in pytest_run.stdout and "failed" not in pytest_run.stdout)
compose = (ROOT / "infrastructure/docker/docker-compose.yml").read_text(encoding="utf-8")
check("LIVE-3:compose-5-services", all(f"nexus-{n}" in compose for n in ["postgres", "redis", "backend", "celery", "web"]))

# --- AC ×25 ---
AC = [
    ("security-operations-architecture.md", "AC-01"),
    ("security-monitoring-specification.md", "AC-02"),
    ("logging-architecture.md", "AC-03"),
    ("security-event-taxonomy.md", "AC-04"),
    ("logging-architecture.md", "AC-05"),
    ("event-normalization-specification.md", "AC-06"),
    ("siem-evaluation.md", "AC-07"),
    ("detection-engineering-specification.md", "AC-08"),
    ("detection-rules-catalog.md", "AC-09"),
    ("threat-intelligence-integration.md", "AC-10"),
    ("security-alert-management.md", "AC-11"),
    ("incident-management-specification.md", "AC-12"),
    ("incident-classification-matrix.md", "AC-13"),
    ("incident-response-plan.md", "AC-14"),
    ("incident-response-team-raci.md", "AC-15"),
    ("security-runbook-catalog.md", "AC-16"),
    ("forensic-readiness-specification.md", "AC-17"),
    ("evidence-management-policy.md", "AC-18"),
    ("security-dashboard-specification.md", "AC-19"),
    ("security-operations-kpi-catalog.md", "AC-20"),
    ("security-governance-policies.md", "AC-21"),
    ("multi-tenant-monitoring-specification.md", "AC-22"),
    ("ai-security-monitoring-specification.md", "AC-23"),
    ("security-operations-validation-report-template.md", "AC-25"),
]
for i, (f, ac) in enumerate(AC):
    check(f"AC-{i+1}:{ac}", ac in (OPS / f).read_text(encoding="utf-8"))
check("AC-25b:AC-24-register+risk", "AC-24" in (OPS / "security-operations-adr-register.md").read_text(encoding="utf-8") and "AC-24" in (OPS / "security-operations-risk-register.md").read_text(encoding="utf-8"))

# --- Registry ×3 ---
reg = (ROOT / "docs/architecture/repository/repository-decisions.md").read_text(encoding="utf-8")
check("REG-1:C-50", reg.count("C-50") == 1)
check("REG-2:D-64", reg.count("D-64") == 1)
check("REG-3:phase-11.1.19", "11.1.19 عمليات الأمن والمراقبة" in reg)

# --- Prior strategy link ×1 ---
check("LEGVAL-1:links-prior-strategy-D-111801", "../security-testing/security-testing-strategy.md" in (OPS / "security-operations-architecture.md").read_text(encoding="utf-8"))

# --- VR/CR ×2 ---
vr = ROOT / "docs/validation/phase-11.1.19-validation-report.md"
cr = ROOT / "docs/reports/phase-11.1.19-completion-report.md"
vrt = vr.read_text(encoding="utf-8") if vr.exists() else ""
crt = cr.read_text(encoding="utf-8") if cr.exists() else ""
check("VR-1", vr.exists() and "135" in vrt and "EXIT 0" in vrt)
check("CR-1", cr.exists() and "PHASE 11.1.19 — DOCUMENTATION COMPLETE" in crt and "SIEM: NOT SELECTED" in crt)

# --- README/CHANGELOG ×2 ---
readme = (ROOT / "README.md").read_text(encoding="utf-8")
check("README-1", "PHASE 11.1.18 — Security Testing, Threat Modeling, Vulnerability Assessment & Security Validation Engineering" in readme and "11.1.19" in readme and "11.1.20" in readme)
chlog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
i19 = chlog.find("المرحلة الفرعية 11.1.19")
i18 = chlog.find("المرحلة الفرعية 11.1.18")
i17 = chlog.find("المرحلة الفرعية 11.1.17")
i16 = chlog.find("المرحلة الفرعية 11.1.16")
check("CHANGELOG-1", 0 < i16 and (i17 != -1 and i17 < i16) and (i18 != -1 and i18 < i17) and (i19 != -1 and i19 < i18))

# --- الحالة الختامية ×2 ---
tmpl = (OPS / "security-operations-validation-report-template.md").read_text(encoding="utf-8")
check("GATE-1:statuses", all(s in tmpl for s in ["Phase 11.1.19: PROPOSED — PENDING APPROVAL", "Security Monitoring: NOT DEPLOYED", "SIEM: NOT SELECTED", "Detection Rules: NOT IMPLEMENTED", "Incident Response: NOT OPERATIONAL", "Security Audit: NOT PERFORMED", "Completion: NOT APPROVED"]))
check("GATE-2:final-rule", "Security Operations is not simply collecting logs or installing a SIEM platform" in tmpl and "Collect the signals. Detect the threats. Investigate the incidents. Contain the impact. Recover safely. Learn continuously" in tmpl)

total = 135
print(f"phase-11.1.19: {ok}/{total} checks passed")
if fails:
    for f in fails:
        print(f"  FAIL: {f}")
    sys.exit(1)
sys.exit(0)
