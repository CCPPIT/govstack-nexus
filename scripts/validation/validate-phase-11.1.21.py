#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Phase 11.1.21 validator — Infrastructure Cost Engineering, FinOps, Cloud Economics & Resource Optimization (160 checks)."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIN = ROOT / "docs/finops"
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
    "finops-architecture.md", "infrastructure-cost-inventory.md", "cloud-cost-model.md",
    "cost-allocation-specification.md", "resource-tagging-standard.md", "multi-tenant-cost-model.md",
    "compute-cost-optimization-specification.md", "database-cost-optimization-specification.md",
    "storage-cost-optimization-specification.md", "network-cost-optimization-specification.md",
    "observability-cost-specification.md", "ai-cost-governance-specification.md",
    "environment-cost-policy.md", "budget-governance-policy.md", "cost-forecasting-specification.md",
    "cost-anomaly-detection-specification.md", "unit-economics-specification.md",
    "cloud-provider-evaluation-matrix.md", "cloud-portability-cost-assessment.md",
    "cost-optimization-governance.md", "finops-dashboard-specification.md", "finops-kpi-catalog.md",
    "finops-adr-register.md", "finops-risk-register.md", "finops-validation-report.md",
]
SECTIONS = ["## الغرض", "## النطاق", "## التفاصيل التقنية", "## الاعتماديات", "## معايير القبول", "## المراجع"]

# --- DOC ×25 ---
for i, name in enumerate(DOCS):
    p = FIN / name
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    check(f"DOC-{i+1}:{name}", p.exists()
          and f"MVB-PH11.1.21-D-{112101+i}" in t
          and "Proposed — Pending Approval" in t
          and all(s in t for s in SECTIONS))

# --- LIT ×42 ---
LIT = [
    ("finops-architecture.md", "الهدف ليس تقليل التكلفة بأي ثمن، وإنما تحقيق أفضل قيمة تشغيلية مقابل الموارد المستهلكة"),
    ("finops-architecture.md", "OpenCost مفيد لتحليل تكاليف بيئات Kubernetes، ولا يمثل بديلاً شاملاً لكل جوانب FinOps في بيئة لا تستخدم Kubernetes"),
    ("infrastructure-cost-inventory.md", "هذا سجل مبدئي، ويجب تحديثه وفق البنية المعتمدة فعلياً"),
    ("cloud-cost-model.md", "يجب توثيق مصدر كل قيمة مالية ووقت استخراجها وعملتها"),
    ("multi-tenant-cost-model.md", "لا يجوز استخدام التكلفة المالية كمبرر لتجاوز عزل بيانات الحكومات أو صلاحياتها"),
    ("resource-tagging-standard.md", "يجب عدم وضع أسماء أو بيانات شخصية أو حكومية حساسة داخل Tags"),
    ("multi-tenant-cost-model.md", "هذه مؤشرات تحليلية، ويجب تحديد تعريف Active User وService Usage بدقة قبل المقارنة"),
    ("compute-cost-optimization-specification.md", "لا يتم اعتماد Scale-to-Zero للخدمات التي تتطلب توافراً مستمراً أو زمناً منخفضاً للاستجابة دون تحليل أثر ذلك"),
    ("database-cost-optimization-specification.md", "لا ينبغي زيادة حجم قاعدة البيانات تلقائياً لمعالجة مشكلة قد يكون سببها Query غير فعّال أو Index مفقود أو تصميم بيانات غير مناسب"),
    ("database-cost-optimization-specification.md", "يجب قياس السبب أولاً ثم اختيار الحل"),
    ("storage-cost-optimization-specification.md", "يجب ألا يؤدي تقليل مدة الاحتفاظ إلى مخالفة متطلبات الحوكمة أو الاحتفاظ بالأدلة"),
    ("network-cost-optimization-specification.md", "لا يجوز وضع البيانات الحكومية في CDN أو مناطق تخزين خارجية دون مراجعة سيادة البيانات والتصنيف الأمني"),
    ("observability-cost-specification.md", "يجب عدم حذف سجلات التدقيق أو أحداث الأمن الضرورية لمجرد تخفيض التكلفة"),
    ("ai-cost-governance-specification.md", "يجب ألا تؤثر قيود التكلفة على سلامة مخرجات الخدمات الحكومية أو متطلبات الخصوصية"),
    ("environment-cost-policy.md", "لا يجوز إيقاف موارد DR أو النسخ الاحتياطية الضرورية بهدف تخفيض التكلفة دون مراجعة أثر ذلك على RTO/RPO"),
    ("budget-governance-policy.md", "يجب أن تكون التنبيهات منفصلة عن إجراءات إيقاف الخدمات. أي إيقاف تلقائي يحتاج إلى سياسة معتمدة وتحليل أثره على الخدمات الحكومية"),
    ("cost-forecasting-specification.md", "يجب تسجيل الافتراضات ومصدر بياناتها؛ لا يجوز تقديم توقع مالي بوصفه رقماً مضموناً"),
    ("unit-economics-specification.md", "يجب توحيد تعريف المقام والفترة الزمنية حتى تكون المؤشرات قابلة للمقارنة"),
    ("cloud-provider-evaluation-matrix.md", "يجب تحديد الأوزان بعد الاتفاق على الأولويات، ولا ينبغي اختيار المزود بناءً على أقل سعر فقط"),
    ("cloud-portability-cost-assessment.md", "Cloud Agnostic لا يعني أن جميع الخدمات متطابقة بين المزودين أو أن النقل سيكون دون تكلفة"),
    ("finops-kpi-catalog.md", "يجب قياس الوفورات مقابل Baseline موثق، مع منع احتساب خفض التكلفة الذي يضر بمستوى الخدمة على أنه نجاح"),
    ("finops-validation-report.md", "هذا هيكل تنظيمي مستهدف، وليس أمراً بإنشاء جميع المجلدات"),
    ("finops-validation-report.md", "أي إجراء من هذه الإجراءات يحتاج إلى مراجعة وموافقة منفصلة"),
    ("finops-validation-report.md", "Every Resource Must Have an Owner."),
    ("finops-validation-report.md", "Every Cost Must Have an Attribution Strategy."),
    ("finops-validation-report.md", "Cost Optimization Must Be Evidence-Based."),
    ("finops-validation-report.md", "Reliability Must Not Be Sacrificed for Savings."),
    ("finops-validation-report.md", "Security Controls Must Not Be Removed to Reduce Costs."),
    ("finops-validation-report.md", "Government Data Sovereignty Must Be Preserved."),
    ("finops-validation-report.md", "Shared Costs Must Be Allocated Transparently."),
    ("finops-validation-report.md", "AI Usage Must Be Measurable."),
    ("finops-validation-report.md", "Cost Forecasts Must Document Their Assumptions."),
    ("finops-validation-report.md", "FinOps Must Be a Continuous Engineering Practice."),
    ("finops-validation-report.md", "FinOps Architecture: PROPOSED"),
    ("finops-validation-report.md", "Cost Inventory: SPECIFICATION PROPOSED"),
    ("finops-validation-report.md", "Cost Allocation: PENDING APPROVAL"),
    ("finops-validation-report.md", "Cloud Provider: NOT SELECTED"),
    ("finops-validation-report.md", "Budget: NOT APPROVED"),
    ("finops-validation-report.md", "FinOps Tooling: NOT SELECTED"),
    ("finops-validation-report.md", "Cost Optimization: NOT IMPLEMENTED"),
    ("finops-validation-report.md", "Financial Audit: NOT PERFORMED"),
    ("finops-validation-report.md", "Completion Status: NOT APPROVED"),
]
for i, (f, s) in enumerate(LIT):
    t = (FIN / f).read_text(encoding="utf-8")
    check(f"LIT-{i+1}", s in t)

# --- ID sets ×16 + Gates ×1 ---
check("IDS-1:FIN-001..015", all(f"FIN-{n:03d}" in (FIN / "finops-architecture.md").read_text(encoding="utf-8") for n in range(1, 16)))
check("IDS-2:RES-001..012", all(f"RES-{n:03d}" in (FIN / "infrastructure-cost-inventory.md").read_text(encoding="utf-8") for n in range(1, 13)))
check("IDS-3:categories×12", all(k in (FIN / "cloud-cost-model.md").read_text(encoding="utf-8") for k in ["Compute", "Database", "Storage", "Network", "Security", "Observability", "Backup", "AI", "Integration", "Development", "Licensing", "Support"]))
check("IDS-4:dimensions×10", all(k in (FIN / "cost-allocation-specification.md").read_text(encoding="utf-8") for k in ["Project", "Environment", "Service", "Module", "Team", "Cost Center", "Government Tenant", "Region", "Provider", "Resource Type"]))
check("IDS-5:models×5", all(k in (FIN / "cost-allocation-specification.md").read_text(encoding="utf-8") for k in ["Direct Allocation", "Shared Allocation", "Usage-Based Allocation", "Fixed Allocation", "Hybrid Allocation"]))
check("IDS-6:tags×9", all(k in (FIN / "resource-tagging-standard.md").read_text(encoding="utf-8") for k in ["project=govstack-nexus", "environment=development", "service=marketplace", "module=catalog", "owner=platform-team", "cost-center=engineering", "tenant-scope=shared", "managed-by=terraform", "criticality=high"]))
check("IDS-7:compute-strategies×6", all(k in (FIN / "compute-cost-optimization-specification.md").read_text(encoding="utf-8") for k in ["Right-Sizing", "Autoscaling", "Scale-to-Zero", "Workload Scheduling", "Resource Limits", "Instance Optimization"]))
check("IDS-8:db-drivers×8", all(k in (FIN / "database-cost-optimization-specification.md").read_text(encoding="utf-8") for k in ["Compute Capacity", "Database Storage", "IOPS", "Backup Storage", "Replication", "Network Traffic", "Managed Database Fees", "Connection Overhead"]))
check("IDS-9:storage-types×7", all(k in (FIN / "storage-cost-optimization-specification.md").read_text(encoding="utf-8") for k in ["Database Storage", "Object Storage", "Block Storage", "Backup Storage", "Log Storage", "Artifact Storage", "Cache Storage"]))
check("IDS-10:budgets×8", all(k in (FIN / "budget-governance-policy.md").read_text(encoding="utf-8") for k in ["Organization Budget", "Project Budget", "Environment Budget", "Service Budget", "Team Budget", "Tenant Budget", "AI Budget", "Infrastructure Budget"]))
check("IDS-11:CAD-001..010", all(f"CAD-{n:03d}" in (FIN / "cost-anomaly-detection-specification.md").read_text(encoding="utf-8") for n in range(1, 11)))
check("IDS-12:unit×7", all(k in (FIN / "unit-economics-specification.md").read_text(encoding="utf-8") for k in ["Cost per Tenant", "Cost per Active User", "Cost per API Request", "Cost per Workflow", "Cost per AI Task", "Cost per GB Stored", "Cost per Successful Deployment"]))
check("IDS-13:KPIs×11", all(k in (FIN / "finops-kpi-catalog.md").read_text(encoding="utf-8") for k in ["Total Cloud Spend", "Budget Variance", "Forecast Accuracy", "Cost per Tenant", "Cost per Active User", "Idle Resource Rate", "Resource Utilization", "Cost Allocation Coverage", "Anomaly Detection Time", "Optimization Savings", "Unit Cost Trend"]))
check("IDS-14:roles×8", all(k in (FIN / "finops-architecture.md").read_text(encoding="utf-8") for k in ["FinOps Lead", "Platform Architect", "Cloud Engineer", "Finance Officer", "Product Owner", "Service Owner", "Security Officer", "Government Tenant Owner"]))
check("IDS-15:billing-fields×13", all(k in (FIN / "cloud-cost-model.md").read_text(encoding="utf-8") for k in ["Billing Account", "Billing Period", "Resource Identifier", "Service Category", "Region", "Usage Quantity", "Unit Price", "Discounts", "Credits", "Taxes", "Total Cost", "Currency", "Cost Center"]))
check("IDS-16:environments×7", all(k in (FIN / "environment-cost-policy.md").read_text(encoding="utf-8") for k in ["Local", "Development", "Testing", "CI", "Staging", "Production", "DR"]))
check("GATES-1:§33×8", all(g in (FIN / "finops-validation-report.md").read_text(encoding="utf-8") for g in [
    "Gate 1 — Cost Visibility", "Gate 2 — Cost Allocation", "Gate 3 — Resource Economics",
    "Gate 4 — Budget Governance", "Gate 5 — Forecasting and Unit Economics", "Gate 6 — Provider Economics",
    "Gate 7 — Optimization Governance", "Gate 8 — Final FinOps Approval"]))

# --- Chain ×4 ---
def adr_nums(pattern):
    out = []
    for p in sorted(DEC.glob("ADR-*.md")):
        m = re.match(pattern, p.stem)
        if m:
            out.append(int(m.group(1)))
    return out

chain = adr_nums(r"^ADR-(\d{6})-")
chain1121 = [n for n in chain if 112101 <= n <= 112124]
check("CHAIN-1:count24", len(chain1121) == 24)
check("CHAIN-2:no-shift", chain1121 == list(range(112101, 112125)))
proposed_all = all("PROPOSED" in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for n in chain1121) if chain1121 else False
check("CHAIN-3:PROPOSED", proposed_all)
tmpl_keys = ["السياق (Context)", "بيان المشكلة (Problem Statement)", "محددات القرار (Decision Drivers)",
             "البدائل (Options Considered)", "القرار (Decision) والمسوغة (Rationale)",
             "العواقب الأمنية (Security Consequences)", "العواقب التشغيلية (Operational Consequences)",
             "الحالة (Status) ومالك الاعتماد (Approval Owner)"]
tmpl_all = all(all(k in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for k in tmpl_keys) for n in chain1121) if chain1121 else False
links_all = all("](../finops/" in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for n in chain1121) if chain1121 else False
check("CHAIN-4:template-§28+link", tmpl_all and links_all)

# --- Separation ×4 (النقطة الفارقة الحادية عشرة) ---
new1121 = [p.stem for p in DEC.glob("ADR-*.md") if re.match(r"^ADR-1121\d{2}-", p.stem)]
old_pentad1121 = [p.stem for p in DEC.glob("ADR-*.md") if re.match(r"^ADR-1121\d-", p.stem)]
old_quad1121 = [p.stem for p in DEC.glob("ADR-*.md") if re.match(r"^ADR-1121-", p.stem)]
check("SEP-1:new1121xx==24", len(new1121) == 24)
check("SEP-2:old-pentad1121x==10", len(old_pentad1121) == 10)
check("SEP-3:old-quad1121==0", len(old_quad1121) == 0)
chain1120 = [n for n in chain if 112001 <= n <= 112024]
check("SEP-4:chain1120-intact24", chain1120 == list(range(112001, 112025)))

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

# --- FROZEN ×15 (§32) ---
check("FROZEN-1:workflows==ci.yml", [p.name for p in (ROOT / ".github/workflows").glob("*")] == ["ci.yml"])
check("FROZEN-2:no-root-finops", not (ROOT / "finops").exists())
check("FROZEN-3:no-root-analytics", not (ROOT / "analytics").exists())
check("FROZEN-4:docs-finops-flat", not any(p.is_dir() for p in FIN.iterdir()))
check("FROZEN-5:governance-4-no-financial", sorted(p.name for p in (ROOT / "governance").iterdir() if p.is_dir()) == ["compliance", "open-source", "policies", "security"] and not (ROOT / "governance/financial-governance").exists())
check("FROZEN-6:infra-7-dirs-no-cost", sorted(p.name for p in (ROOT / "infrastructure").iterdir() if p.is_dir()) == ["cache", "database", "docker", "environments", "monitoring", "security", "storage"] and not (ROOT / "infrastructure/cost-inventory").exists())
check("FROZEN-7:no-tf", not list(ROOT.glob("**/*.tf")) and not list(ROOT.glob("**/*.tfstate")))
check("FROZEN-8:no-keys-certs", not list(ROOT.glob("**/*.pem")) and not list(ROOT.glob("**/*.key")) and not list(ROOT.glob("**/*.p12")))
VENV_PIP = "/tmp/nexus-venv/bin/pip"
installed = ""
try:
    installed = subprocess.run([VENV_PIP, "list"], capture_output=True, text=True, timeout=120).stdout.lower()
except Exception:
    pass
check("FROZEN-9:no-finops-tools", not any(x in installed for x in ["opencost", "prometheus", "grafana", "boto3", "awscli", "azure", "google-cloud", "kubernetes", "openai", "anthropic"]))
check("FROZEN-10:ci-yml-no-finops", not re.search(r"finops|billing|opencost|\bcost\b", (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8"), re.I))
compose = (ROOT / "infrastructure/docker/docker-compose.yml").read_text(encoding="utf-8")
check("FROZEN-11:compose-no-finops-service", "finops" not in compose.lower() and "cost" not in compose.lower())
check("FROZEN-12:pnpm-lock-2946", len((ROOT / "pnpm-lock.yaml").read_text(encoding="utf-8").splitlines()) == 2946)
migs = sorted(p.name for p in (ROOT / "apps/backend").rglob("migrations/0*.py"))
check("FROZEN-13:migrations-0001-only", migs == ["0001_initial.py"])
legacy_flat = (sorted(p.name for p in (ROOT / "tests/security").glob("*")) == ["README.md"]
               and not any(p.is_dir() for p in SEC.iterdir())
               and not any(p.is_dir() for p in (ROOT / "docs/security-testing").iterdir())
               and not any(p.is_dir() for p in (ROOT / "docs/security-operations").iterdir())
               and not any(p.is_dir() for p in (ROOT / "docs/resilience").iterdir()))
check("FROZEN-14:legacy-dirs-unchanged", legacy_flat)
check("FROZEN-15:prior-baseline-preserved", all((ROOT / "docs/engineering/infrastructure" / f).exists() for f in ["infrastructure-cost-governance.md", "cloud-provider-evaluation.md", "scalability-availability-assessment.md", "storage-architecture.md"]))

# --- LIVE ×3 ---
ruff_run = subprocess.run(["/tmp/nexus-venv/bin/ruff", "check", "apps"], cwd=ROOT, capture_output=True, text=True, timeout=120)
check("LIVE-1:ruff-apps-clean", ruff_run.returncode == 0 and "All checks passed!" in ruff_run.stdout)
pytest_run = subprocess.run(["/tmp/nexus-venv/bin/python", "-m", "pytest", "-q", "--tb=no"], cwd=ROOT / "apps/backend", capture_output=True, text=True, timeout=300)
check("LIVE-2:pytest-22-passed", "22 passed" in pytest_run.stdout and "failed" not in pytest_run.stdout)
check("LIVE-3:compose-5-services", all(f"nexus-{n}" in compose for n in ["postgres", "redis", "backend", "celery", "web"]))

# --- AC ×30 (26 primary + 4 doubles) ---
AC = [
    ("finops-architecture.md", "AC-01"),
    ("cloud-cost-model.md", "AC-02"),
    ("infrastructure-cost-inventory.md", "AC-03"),
    ("cost-allocation-specification.md", "AC-04"),
    ("resource-tagging-standard.md", "AC-05"),
    ("multi-tenant-cost-model.md", "AC-06"),
    ("compute-cost-optimization-specification.md", "AC-07"),
    ("database-cost-optimization-specification.md", "AC-08"),
    ("storage-cost-optimization-specification.md", "AC-09"),
    ("network-cost-optimization-specification.md", "AC-10"),
    ("observability-cost-specification.md", "AC-11"),
    ("ai-cost-governance-specification.md", "AC-12"),
    ("environment-cost-policy.md", "AC-13"),
    ("budget-governance-policy.md", "AC-14"),
    ("cost-forecasting-specification.md", "AC-15"),
    ("cost-anomaly-detection-specification.md", "AC-16"),
    ("unit-economics-specification.md", "AC-17"),
    ("cloud-provider-evaluation-matrix.md", "AC-18"),
    ("cloud-portability-cost-assessment.md", "AC-19"),
    ("cost-optimization-governance.md", "AC-20"),
    ("finops-dashboard-specification.md", "AC-21"),
    ("finops-kpi-catalog.md", "AC-22"),
    ("finops-adr-register.md", "AC-24"),
    ("finops-risk-register.md", "AC-25"),
    ("finops-validation-report.md", "AC-26"),
]
for i, (f, ac) in enumerate(AC):
    check(f"AC-{i+1}:{ac}", ac in (FIN / f).read_text(encoding="utf-8"))
check("AC-27:AC-23-in-architecture", "AC-23" in (FIN / "finops-architecture.md").read_text(encoding="utf-8"))
check("AC-28:AC-13-in-budget", "AC-13" in (FIN / "budget-governance-policy.md").read_text(encoding="utf-8"))
check("AC-29:AC-19-in-provider", "AC-19" in (FIN / "cloud-provider-evaluation-matrix.md").read_text(encoding="utf-8"))
check("AC-30:AC-16-in-kpi", "AC-16" in (FIN / "finops-kpi-catalog.md").read_text(encoding="utf-8"))
all_fin = "\n".join(p.read_text(encoding="utf-8") for p in FIN.glob("*.md"))
check("AC-31:AC-01..26-complete", all(f"AC-{n:02d}" in all_fin for n in range(1, 27)))

# --- Registry ×3 ---
reg = (ROOT / "docs/architecture/repository/repository-decisions.md").read_text(encoding="utf-8")
check("REG-1:C-52", reg.count("C-52") == 1)
check("REG-2:D-66", reg.count("D-66") == 1)
check("REG-3:phase-11.1.21", "11.1.21 هندسة تكاليف البنية التحتية" in reg)

# --- Prior strategy links ×1 ---
check("LEGVAL-1:links-prior-D-111616+111605", "../engineering/infrastructure/infrastructure-cost-governance.md" in (FIN / "finops-architecture.md").read_text(encoding="utf-8") and "../engineering/infrastructure/storage-architecture.md" in (FIN / "storage-cost-optimization-specification.md").read_text(encoding="utf-8"))

# --- VR/CR ×2 ---
vr = ROOT / "docs/validation/phase-11.1.21-validation-report.md"
cr = ROOT / "docs/reports/phase-11.1.21-completion-report.md"
vrt = vr.read_text(encoding="utf-8") if vr.exists() else ""
crt = cr.read_text(encoding="utf-8") if cr.exists() else ""
check("VR-1", vr.exists() and "160" in vrt and "EXIT 0" in vrt)
check("CR-1", cr.exists() and "PHASE 11.1.21 — DOCUMENTATION COMPLETE" in crt and "Cloud Provider: NOT SELECTED" in crt and "Budget: NOT APPROVED" in crt)

# --- README/CHANGELOG ×2 ---
readme = (ROOT / "README.md").read_text(encoding="utf-8")
check("README-1", "PHASE 11.1.20 — Business Continuity, Disaster Recovery, Backup Architecture & Operational Resilience Engineering" in readme and "11.1.21" in readme and "11.1.22" in readme)
chlog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
i21 = chlog.find("المرحلة الفرعية 11.1.21")
i20 = chlog.find("المرحلة الفرعية 11.1.20")
i19 = chlog.find("المرحلة الفرعية 11.1.19")
i18 = chlog.find("المرحلة الفرعية 11.1.18")
i17 = chlog.find("المرحلة الفرعية 11.1.17")
i16 = chlog.find("المرحلة الفرعية 11.1.16")
check("CHANGELOG-1", 0 < i16 and (i17 != -1 and i17 < i16) and (i18 != -1 and i18 < i17) and (i19 != -1 and i19 < i18) and (i20 != -1 and i20 < i19) and (i21 != -1 and i21 < i20))

# --- الحالة الختامية ×2 ---
tmpl = (FIN / "finops-validation-report.md").read_text(encoding="utf-8")
check("GATE-1:statuses", all(s in tmpl for s in ["FinOps Architecture: PROPOSED", "Cost Inventory: SPECIFICATION PROPOSED", "Cost Allocation: PENDING APPROVAL", "Cloud Provider: NOT SELECTED", "Budget: NOT APPROVED", "FinOps Tooling: NOT SELECTED", "Cost Optimization: NOT IMPLEMENTED", "Financial Audit: NOT PERFORMED", "Completion Status: NOT APPROVED"]))
check("GATE-2:final-principles", "Every Resource Must Have an Owner." in tmpl and "Cost Optimization Must Be Evidence-Based." in tmpl and "Reliability Must Not Be Sacrificed for Savings." in tmpl and "FinOps Must Be a Continuous Engineering Practice." in tmpl)

total = 160
print(f"phase-11.1.21: {ok}/{total} checks passed")
if fails:
    for f in fails:
        print(f"  FAIL: {f}")
    sys.exit(1)
sys.exit(0)
