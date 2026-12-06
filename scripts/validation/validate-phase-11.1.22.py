#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Phase 11.1.22 validator — Infrastructure Governance, Policy as Code, Compliance Automation & Configuration Drift Management (160 checks)."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GOV = ROOT / "docs/governance"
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
    "infrastructure-governance-architecture.md", "governance-principles-standards.md",
    "policy-as-code-architecture.md", "policy-classification-catalog.md", "policy-enforcement-matrix.md",
    "policy-engine-evaluation.md", "iac-governance-specification.md", "infrastructure-compliance-framework.md",
    "infrastructure-control-catalog.md", "configuration-governance-specification.md",
    "configuration-source-of-truth-matrix.md", "configuration-drift-management-plan.md",
    "drift-remediation-procedures.md", "change-management-policy.md", "exception-management-policy.md",
    "policy-testing-strategy.md", "compliance-evidence-specification.md", "governance-reporting-specification.md",
    "governance-kpi-catalog.md", "multi-tenant-governance-specification.md", "policy-versioning-standard.md",
    "automated-enforcement-boundaries.md", "governance-adr-register.md", "governance-risk-register.md",
    "governance-validation-report.md",
]
SECTIONS = ["## الغرض", "## النطاق", "## التفاصيل التقنية", "## الاعتماديات", "## معايير القبول", "## المراجع"]

# --- DOC ×25 ---
for i, name in enumerate(DOCS):
    p = GOV / name
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    check(f"DOC-{i+1}:{name}", p.exists()
          and f"MVB-PH11.1.22-D-{112201+i}" in t
          and "Proposed — Pending Approval" in t
          and all(s in t for s in SECTIONS))

# --- LIT ×44 ---
LIT = [
    ("infrastructure-governance-architecture.md", "يجب ألا تكون البنية التحتية مجموعة من الموارد والإعدادات التي يمكن لأي شخص تعديلها دون ضوابط"),
    ("infrastructure-governance-architecture.md", "Infrastructure Must Be Governed by Explicit, Versioned, Testable and Auditable Policies."),
    ("policy-as-code-architecture.md", "يجب تشفير قواعد بيانات الإنتاج."),
    ("policy-enforcement-matrix.md", "يجب اعتماد مستوى الإنفاذ بناءً على تحليل المخاطر، لا تطبيق المنع الشامل دون دراسة"),
    ("policy-engine-evaluation.md", "لا يعني إدراج هذه الأدوات اعتماد أي منها."),
    ("policy-engine-evaluation.md", "الاختيار النهائي يحتاج إلى تقييم توافق الأدوات وتكلفتها وصيانتها"),
    ("iac-governance-specification.md", "يجب الفصل بين مراجعة التغيير واعتماد تنفيذه عندما تتطلب حساسية البيئة ذلك"),
    ("infrastructure-compliance-framework.md", "لا يجوز تصنيف عنصر على أنه COMPLIANT دون وجود نتيجة تحقق وأدلة كافية"),
    ("infrastructure-control-catalog.md", "هذه ضوابط مقترحة تحتاج إلى مواءمتها مع المتطلبات الفعلية ونطاق التطبيق"),
    ("configuration-source-of-truth-matrix.md", "الأسرار لا تُخزن في Git حتى لو كان المستودع خاصاً"),
    ("drift-remediation-procedures.md", "لا ينبغي إصلاح كل Drift تلقائياً"),
    ("drift-remediation-procedures.md", "اختلاف يمس الهوية أو التشفير أو التعرض للشبكة أو سلامة البيانات"),
    ("drift-remediation-procedures.md", "يجب أن تخضع التغييرات الحرجة لإجراء احتواء ومراجعة واعتماد مناسب"),
    ("exception-management-policy.md", "يجب أن يكون الاستثناء منظماً، لا تجاوزاً غير موثق"),
    ("exception-management-policy.md", "لا يسمح بالاستثناءات غير محددة المدة أو الاستثناءات التي تلغي ضوابط قانونية أو حكومية إلزامية"),
    ("policy-testing-strategy.md", "يجب اختبار السياسات نفسها قبل استخدامها في بيئات حساسة"),
    ("compliance-evidence-specification.md", "يجب أن تكون نتائج التحقق قابلة للتدقيق"),
    ("compliance-evidence-specification.md", "يجب حماية الأدلة من التعديل غير المصرح به، مع تطبيق ضوابط الوصول والاحتفاظ المناسبة"),
    ("governance-kpi-catalog.md", "يجب تحديد تعريفات القياس ومصادر البيانات قبل اعتماد الأهداف الرقمية"),
    ("multi-tenant-governance-specification.md", "هذه طبقات تصميمية مقترحة."),
    ("multi-tenant-governance-specification.md", "يجب تحديد أولوية السياسات عند التعارض، مع عدم السماح لسياسة أقل مستوى بتجاوز المتطلبات القانونية أو الأمنية الأعلى"),
    ("policy-engine-evaluation.md", "الاختيار النهائي يعتمد على مزود البنية التحتية والأدوات المعتمدة في المراحل السابقة"),
    ("governance-validation-report.md", "هذا هيكل مستهدف تنظيمي فقط."),
    ("governance-validation-report.md", "لا تنشئ جميع المجلدات دون حاجة معمارية معتمدة"),
    ("governance-validation-report.md", "كل إجراء تنفيذي يحتاج إلى موافقة منفصلة"),
    ("governance-validation-report.md", "Every Infrastructure Resource Must Be Governed."),
    ("governance-validation-report.md", "Every Policy Must Have an Owner."),
    ("governance-validation-report.md", "Every Policy Must Be Versioned."),
    ("governance-validation-report.md", "Every Critical Policy Must Be Tested."),
    ("governance-validation-report.md", "Every Infrastructure Change Must Be Traceable."),
    ("governance-validation-report.md", "Every Exception Must Be Approved and Time-Bound."),
    ("governance-validation-report.md", "Every Compliance Claim Must Have Evidence."),
    ("governance-validation-report.md", "Configuration Drift Must Be Detectable."),
    ("governance-validation-report.md", "Automated Remediation Must Have Explicit Boundaries."),
    ("governance-validation-report.md", "Government-Specific Policies Must Respect Higher-Level Legal and Security Requirements."),
    ("governance-validation-report.md", "Infrastructure Governance: PROPOSED"),
    ("governance-validation-report.md", "Policy as Code: PROPOSED"),
    ("governance-validation-report.md", "Policy Engine: NOT SELECTED"),
    ("governance-validation-report.md", "IaC Governance: NOT IMPLEMENTED"),
    ("governance-validation-report.md", "Configuration Governance: PROPOSED"),
    ("governance-validation-report.md", "Drift Detection: NOT CONFIGURED"),
    ("governance-validation-report.md", "Compliance Automation: NOT IMPLEMENTED"),
    ("governance-validation-report.md", "Final Approval: PENDING"),
    ("governance-validation-report.md", "Completion Status: NOT APPROVED"),
]
for i, (f, s) in enumerate(LIT):
    t = (GOV / f).read_text(encoding="utf-8")
    check(f"LIT-{i+1}", s in t)

# --- ID sets ×16 + Gates ×1 ---
check("IDS-1:GOV-001..015", all(f"GOV-{n:03d}" in (GOV / "infrastructure-governance-architecture.md").read_text(encoding="utf-8") for n in range(1, 16)))
check("IDS-2:IC-001..020", all(f"IC-{n:03d}" in (GOV / "infrastructure-control-catalog.md").read_text(encoding="utf-8") for n in range(1, 21)))
check("IDS-3:compliance-statuses×6", all(k in (GOV / "infrastructure-compliance-framework.md").read_text(encoding="utf-8") for k in ["COMPLIANT", "NON_COMPLIANT", "PARTIALLY_COMPLIANT", "NOT_ASSESSED", "NOT_APPLICABLE", "EXCEPTION_APPROVED"]))
check("IDS-4:drift-types×8", all(k in (GOV / "configuration-drift-management-plan.md").read_text(encoding="utf-8") for k in ["Infrastructure Drift", "Security Drift", "Network Drift", "IAM Drift", "Database Drift", "Storage Drift", "Configuration Drift", "Policy Drift"]))
check("IDS-5:layers×8", all(k in (GOV / "infrastructure-governance-architecture.md").read_text(encoding="utf-8") for k in ["Strategic Governance", "Architecture Governance", "Infrastructure Governance", "Security Governance", "Operational Governance", "Financial Governance", "Compliance Governance", "Change Governance"]))
check("IDS-6:principles×12", all(k in (GOV / "governance-principles-standards.md").read_text(encoding="utf-8") for k in ["Policy First", "Security by Default", "Least Privilege", "Explicit Ownership", "Immutable Audit Evidence", "Versioned Infrastructure", "Approved Changes Only", "Automated Validation", "Controlled Exceptions", "Continuous Compliance", "Separation of Duties", "Reproducible Infrastructure"]))
check("IDS-7:policy-categories×12", all(k in (GOV / "policy-classification-catalog.md").read_text(encoding="utf-8") for k in ["Security Policies", "Infrastructure Policies", "Network Policies", "Database Policies", "Storage Policies", "Backup Policies", "Cost Policies", "Deployment Policies", "Identity Policies", "Logging Policies", "Compliance Policies", "Environment Policies"]))
check("IDS-8:testing-levels×8", all(k in (GOV / "policy-testing-strategy.md").read_text(encoding="utf-8") for k in ["Syntax Validation", "Unit Testing", "Positive Testing", "Negative Testing", "Regression Testing", "Integration Testing", "Performance Testing", "Security Testing"]))
check("IDS-9:KPIs×10", all(k in (GOV / "governance-kpi-catalog.md").read_text(encoding="utf-8") for k in ["Policy Compliance Rate", "Critical Violation Count", "Drift Detection Coverage", "Mean Time to Detect Drift", "Mean Time to Remediate", "Unapproved Change Rate", "Exception Expiration Rate", "Evidence Coverage", "Policy Test Coverage", "IaC Validation Success Rate"]))
check("IDS-10:evidence-types×9", all(k in (GOV / "compliance-evidence-specification.md").read_text(encoding="utf-8") for k in ["Policy Evaluation Results", "IaC Scan Reports", "Configuration Snapshots", "Change Approvals", "Drift Reports", "Security Scan Results", "Backup Compliance Reports", "Access Reviews", "Exception Approvals"]))
check("IDS-11:SoT×8", all(k in (GOV / "configuration-source-of-truth-matrix.md").read_text(encoding="utf-8") for k in ["Git Repository", "Approved IaC Repository", "Lockfiles", "Versioned API Contracts", "Configuration Documentation", "Approved Secrets Manager", "Version-Controlled Policy Repository", "Approved Artifact Registry"]))
check("IDS-12:hierarchy×6", all(k in (GOV / "multi-tenant-governance-specification.md").read_text(encoding="utf-8") for k in ["Global Platform Governance", "Country Governance Profile", "Government Tenant Policies", "Environment Policies", "Service-Level Policies", "Infrastructure Controls"]))
check("IDS-13:enforcement-models×4+matrix", all(k in (GOV / "policy-enforcement-matrix.md").read_text(encoding="utf-8") for k in ["Advisory", "Warning", "Mandatory", "Exception-Based", "Critical Security", "Identity and Access", "Cost Tagging", "Resource Naming", "Backup Configuration", "Deployment Standards", "Documentation"]))
check("IDS-14:cr-fields×14", all(k in (GOV / "change-management-policy.md").read_text(encoding="utf-8") for k in ["Change ID", "Requester", "Change Owner", "Business Justification", "Technical Description", "Affected Resources", "Risk Assessment", "Security Impact", "Cost Impact", "Data Impact", "Rollback Plan", "Test Plan", "Approval", "Execution Evidence"]))
check("IDS-15:exception-fields×13", all(k in (GOV / "exception-management-policy.md").read_text(encoding="utf-8") for k in ["Exception ID", "Related Policy", "Requester", "Business Justification", "Technical Reason", "Risk Assessment", "Compensating Controls", "Scope", "Start Date", "Expiration Date", "Approver", "Review Date", "Closure Status"]))
check("IDS-16:integration×4+states", all(k in (GOV / "infrastructure-governance-architecture.md").read_text(encoding="utf-8") for k in ["11.1.17", "11.1.19", "11.1.20", "11.1.21"]) and all(k in (GOV / "infrastructure-governance-architecture.md").read_text(encoding="utf-8") for k in ["**Governed**", "**Controlled**", "**Auditable**", "**Consistent**", "**Secure**", "**Compliant**", "**Traceable**", "**Automated**"]))
check("GATES-1:§30×9", all(g in (GOV / "governance-validation-report.md").read_text(encoding="utf-8") for g in [
    "Gate 1 — Governance Architecture Approval", "Gate 2 — Policy Catalog Approval", "Gate 3 — Policy Engine Approval",
    "Gate 4 — IaC Governance Approval", "Gate 5 — Configuration Governance Approval", "Gate 6 — Drift Management Approval",
    "Gate 7 — Compliance Evidence Approval", "Gate 8 — Automated Enforcement Approval", "Gate 9 — Final Governance Approval"]))

# --- Chain ×4 ---
def adr_nums(pattern):
    out = []
    for p in sorted(DEC.glob("ADR-*.md")):
        m = re.match(pattern, p.stem)
        if m:
            out.append(int(m.group(1)))
    return out

chain = adr_nums(r"^ADR-(\d{6})-")
chain1122 = [n for n in chain if 112201 <= n <= 112224]
check("CHAIN-1:count24", len(chain1122) == 24)
check("CHAIN-2:no-shift", chain1122 == list(range(112201, 112225)))
proposed_all = all("PROPOSED" in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for n in chain1122) if chain1122 else False
check("CHAIN-3:PROPOSED", proposed_all)
tmpl_keys = ["السياق (Context)", "بيان المشكلة (Problem Statement)", "محددات القرار (Decision Drivers)",
             "البدائل (Options Considered)", "القرار (Decision) والمسوغة (Rationale)",
             "العواقب الأمنية (Security Consequences)", "العواقب التشغيلية (Operational Consequences)",
             "الحالة (Status) ومالك الاعتماد (Approval Owner)"]
tmpl_all = all(all(k in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for k in tmpl_keys) for n in chain1122) if chain1122 else False
links_all = all("](../governance/" in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for n in chain1122) if chain1122 else False
check("CHAIN-4:template-§25+link", tmpl_all and links_all)

# --- Separation ×4 (النقطة الفارقة الثانية عشرة) ---
new1122 = [p.stem for p in DEC.glob("ADR-*.md") if re.match(r"^ADR-1122\d{2}-", p.stem)]
old_pentad1122 = [p.stem for p in DEC.glob("ADR-*.md") if re.match(r"^ADR-1122\d-", p.stem)]
old_quad1122 = [p.stem for p in DEC.glob("ADR-*.md") if re.match(r"^ADR-1122-", p.stem)]
check("SEP-1:new1122xx==24", len(new1122) == 24)
check("SEP-2:old-pentad1122x==6", len(old_pentad1122) == 6)
check("SEP-3:old-quad1122==0", len(old_quad1122) == 0)
chain1121 = [n for n in chain if 112101 <= n <= 112124]
check("SEP-4:chain1121-intact24", chain1121 == list(range(112101, 112125)))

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

# --- FROZEN ×15 (§29) ---
check("FROZEN-1:workflows==ci.yml", [p.name for p in (ROOT / ".github/workflows").glob("*")] == ["ci.yml"])
check("FROZEN-2:no-gov-infrastructure", not (ROOT / "governance/infrastructure").exists())
check("FROZEN-3:no-gov-policy-as-code", not (ROOT / "governance/policy-as-code").exists())
check("FROZEN-4:no-gov-configuration", not (ROOT / "governance/configuration").exists())
check("FROZEN-5:no-gov-drift-management", not (ROOT / "governance/drift-management").exists())
check("FROZEN-6:no-gov-evidence", not (ROOT / "governance/evidence").exists())
check("FROZEN-7:docs-governance-flat", not any(p.is_dir() for p in GOV.iterdir()))
check("FROZEN-8:no-tests-governance", not (ROOT / "tests/governance").exists())
check("FROZEN-9:governance-root-4", sorted(p.name for p in (ROOT / "governance").iterdir() if p.is_dir()) == ["compliance", "open-source", "policies", "security"])
check("FROZEN-10:infra-7-no-policy-dirs", sorted(p.name for p in (ROOT / "infrastructure").iterdir() if p.is_dir()) == ["cache", "database", "docker", "environments", "monitoring", "security", "storage"] and not (ROOT / "infrastructure/policies").exists() and not (ROOT / "infrastructure/validation").exists() and not (ROOT / "infrastructure/compliance").exists())
check("FROZEN-11:no-tf", not list(ROOT.glob("**/*.tf")) and not list(ROOT.glob("**/*.tfstate")))
check("FROZEN-12:no-keys-certs", not list(ROOT.glob("**/*.pem")) and not list(ROOT.glob("**/*.key")) and not list(ROOT.glob("**/*.p12")))
VENV_PIP = "/tmp/nexus-venv/bin/pip"
installed = ""
try:
    installed = subprocess.run([VENV_PIP, "list"], capture_output=True, text=True, timeout=120).stdout.lower()
except Exception:
    pass
check("FROZEN-13:no-governance-tools", not any(x in installed for x in ["opa", "conftest", "checkov", "sentinel", "cloudsploit", "prowler"]))
check("FROZEN-14:ci-yml-no-policy-tools", not re.search(r"opa\b|conftest|checkov|sentinel", (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8"), re.I))
compose = (ROOT / "infrastructure/docker/docker-compose.yml").read_text(encoding="utf-8")
check("FROZEN-15:legacy-preserved-and-compose", all((ROOT / f).exists() for f in ["docs/resilience", "docs/finops", "docs/security-operations", "docs/security-testing"]) and "governance" not in compose.lower() and len((ROOT / "pnpm-lock.yaml").read_text(encoding="utf-8").splitlines()) == 2946)

# --- LIVE ×3 ---
ruff_run = subprocess.run(["/tmp/nexus-venv/bin/ruff", "check", "apps"], cwd=ROOT, capture_output=True, text=True, timeout=120)
check("LIVE-1:ruff-apps-clean", ruff_run.returncode == 0 and "All checks passed!" in ruff_run.stdout)
pytest_run = subprocess.run(["/tmp/nexus-venv/bin/python", "-m", "pytest", "-q", "--tb=no"], cwd=ROOT / "apps/backend", capture_output=True, text=True, timeout=300)
check("LIVE-2:pytest-22-passed", "22 passed" in pytest_run.stdout and "failed" not in pytest_run.stdout)
check("LIVE-3:compose-5-services", all(f"nexus-{n}" in compose for n in ["postgres", "redis", "backend", "celery", "web"]))

# --- AC ×28 (27 primary + complete) ---
AC = [
    ("infrastructure-governance-architecture.md", "AC-01"),
    ("governance-principles-standards.md", "AC-02"),
    ("infrastructure-governance-architecture.md", "AC-03"),
    ("policy-as-code-architecture.md", "AC-04"),
    ("policy-classification-catalog.md", "AC-05"),
    ("policy-enforcement-matrix.md", "AC-06"),
    ("policy-engine-evaluation.md", "AC-07"),
    ("iac-governance-specification.md", "AC-08"),
    ("infrastructure-control-catalog.md", "AC-09"),
    ("infrastructure-compliance-framework.md", "AC-10"),
    ("configuration-governance-specification.md", "AC-11"),
    ("configuration-source-of-truth-matrix.md", "AC-12"),
    ("configuration-drift-management-plan.md", "AC-13"),
    ("configuration-drift-management-plan.md", "AC-14"),
    ("drift-remediation-procedures.md", "AC-15"),
    ("change-management-policy.md", "AC-16"),
    ("exception-management-policy.md", "AC-17"),
    ("policy-testing-strategy.md", "AC-18"),
    ("compliance-evidence-specification.md", "AC-19"),
    ("governance-reporting-specification.md", "AC-20"),
    ("governance-kpi-catalog.md", "AC-21"),
    ("multi-tenant-governance-specification.md", "AC-22"),
    ("policy-versioning-standard.md", "AC-23"),
    ("automated-enforcement-boundaries.md", "AC-24"),
    ("governance-adr-register.md", "AC-25"),
    ("governance-risk-register.md", "AC-26"),
    ("governance-validation-report.md", "AC-27"),
]
for i, (f, ac) in enumerate(AC):
    check(f"AC-{i+1}:{ac}", ac in (GOV / f).read_text(encoding="utf-8"))
all_gov = "\n".join(p.read_text(encoding="utf-8") for p in GOV.glob("*.md"))
check("AC-28:AC-01..27-complete", all(f"AC-{n:02d}" in all_gov for n in range(1, 28)))

# --- Registry ×3 ---
reg = (ROOT / "docs/architecture/repository/repository-decisions.md").read_text(encoding="utf-8")
check("REG-1:C-53", reg.count("C-53") == 1)
check("REG-2:D-67", reg.count("D-67") == 1)
check("REG-3:phase-11.1.22", "11.1.22 حوكمة البنية التحتية" in reg)

# --- Prior strategy links ×1 ---
check("LEGVAL-1:links-prior-D-111618+111609", "../engineering/infrastructure/infrastructure-change-policy.md" in (GOV / "infrastructure-governance-architecture.md").read_text(encoding="utf-8") and "../engineering/infrastructure/iac-architecture.md" in (GOV / "iac-governance-specification.md").read_text(encoding="utf-8"))

# --- VR/CR ×2 ---
vr = ROOT / "docs/validation/phase-11.1.22-validation-report.md"
cr = ROOT / "docs/reports/phase-11.1.22-completion-report.md"
vrt = vr.read_text(encoding="utf-8") if vr.exists() else ""
crt = cr.read_text(encoding="utf-8") if cr.exists() else ""
check("VR-1", vr.exists() and "160" in vrt and "EXIT 0" in vrt)
check("CR-1", cr.exists() and "PHASE 11.1.22 — DOCUMENTATION COMPLETE" in crt and "Policy Engine: NOT SELECTED" in crt and "Drift Detection: NOT CONFIGURED" in crt)

# --- README/CHANGELOG ×2 ---
readme = (ROOT / "README.md").read_text(encoding="utf-8")
check("README-1", "PHASE 11.1.21 — Infrastructure Cost Engineering, FinOps, Cloud Economics & Resource Optimization" in readme and "11.1.22" in readme and "11.1.23" in readme)
chlog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
i22 = chlog.find("المرحلة الفرعية 11.1.22")
i21 = chlog.find("المرحلة الفرعية 11.1.21")
i20 = chlog.find("المرحلة الفرعية 11.1.20")
i19 = chlog.find("المرحلة الفرعية 11.1.19")
i18 = chlog.find("المرحلة الفرعية 11.1.18")
i17 = chlog.find("المرحلة الفرعية 11.1.17")
i16 = chlog.find("المرحلة الفرعية 11.1.16")
check("CHANGELOG-1", 0 < i16 and (i17 != -1 and i17 < i16) and (i18 != -1 and i18 < i17) and (i19 != -1 and i19 < i18) and (i20 != -1 and i20 < i19) and (i21 != -1 and i21 < i20) and (i22 != -1 and i22 < i21))

# --- الحالة الختامية ×2 ---
tmpl = (GOV / "governance-validation-report.md").read_text(encoding="utf-8")
check("GATE-1:statuses", all(s in tmpl for s in ["Infrastructure Governance: PROPOSED", "Policy as Code: PROPOSED", "Policy Engine: NOT SELECTED", "IaC Governance: NOT IMPLEMENTED", "Configuration Governance: PROPOSED", "Drift Detection: NOT CONFIGURED", "Compliance Automation: NOT IMPLEMENTED", "Final Approval: PENDING", "Completion Status: NOT APPROVED"]))
check("GATE-2:final-principles", "Every Infrastructure Resource Must Be Governed." in tmpl and "Every Exception Must Be Approved and Time-Bound." in tmpl and "Automated Remediation Must Have Explicit Boundaries." in tmpl and "Government-Specific Policies Must Respect Higher-Level Legal and Security Requirements." in tmpl)

total = 160
print(f"phase-11.1.22: {ok}/{total} checks passed")
if fails:
    for f in fails:
        print(f"  FAIL: {f}")
    sys.exit(1)
sys.exit(0)
