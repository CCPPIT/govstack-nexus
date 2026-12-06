#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Phase 11.1.16 validator — Infrastructure Architecture, Environment Provisioning & IaC Engineering (89 checks)."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INF = ROOT / "docs/engineering/infrastructure"
DEC = ROOT / "docs/decisions"
ok = 0
fails = []


def check(name, cond):
    global ok
    if cond:
        ok += 1
    else:
        fails.append(name)


DOCS = [
    "infrastructure-architecture.md", "compute-architecture.md", "network-architecture.md",
    "edge-infrastructure.md", "storage-architecture.md", "database-infrastructure.md",
    "cloud-provider-evaluation.md", "environment-provisioning.md", "iac-architecture.md",
    "iac-module-design.md", "iac-state-management-policy.md", "infrastructure-security.md",
    "infrastructure-monitoring-strategy.md", "backup-recovery-strategy.md", "disaster-recovery-plan.md",
    "infrastructure-cost-governance.md", "scalability-availability-assessment.md",
    "infrastructure-change-policy.md", "adr-register.md", "acceptance-report.md",
]
SECTIONS = ["## الغرض", "## النطاق", "## التفاصيل التقنية", "## الاعتماديات", "## معايير القبول", "## المراجع"]

# --- DOC ×20 ---
for i, name in enumerate(DOCS):
    p = INF / name
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    check(f"DOC-{i+1}:{name}", p.exists()
          and f"MVB-PH11.1.16-D-{111601+i}" in t
          and "Proposed — Pending Approval (بوابة §28)" in t
          and all(s in t for s in SECTIONS))

# --- LIT ×26 ---
LIT = [
    ("infrastructure-architecture.md", "لا يجوز افتراض أن جميع الحكومات يمكنها استخدام نفس نموذج الاستضافة أو نفس مزود Cloud"),
    ("infrastructure-architecture.md", "هذا نموذج تصوري، وليس قراراً نهائياً بأن كل مكون سيعمل كخدمة مستقلة"),
    ("infrastructure-architecture.md", "لا يجب إنشاء هذا الهيكل كاملاً قبل اعتماد أدوات IaC ونموذج الاستضافة والاحتياجات الفعلية"),
    ("infrastructure-architecture.md", "دون فرض تعقيد تشغيلي أو تكاليف غير مبررة في المراحل المبكرة"),
    ("compute-architecture.md", "يجب تقييم أبسط نموذج يحقق المتطلبات المعتمدة"),
    ("compute-architecture.md", "لا يُنصح ببدء المشروع ببنية Microservices أو Kubernetes لمجرد أن المشروع عالمي"),
    ("network-architecture.md", "لا تعرض PostgreSQL مباشرة للإنترنت"),
    ("edge-infrastructure.md", "لكن يجب عدم تخزين بيانات المستخدمين أو البيانات الحكومية الحساسة في CDN Cache دون سياسة واضحة"),
    ("storage-architecture.md", "لا ينبغي تخزين ملفات المستخدمين داخل Application Container Filesystem باعتباره تخزيناً دائماً"),
    ("database-infrastructure.md", "لكن نموذج الاستضافة لم يعتمد بعد"),
    ("database-infrastructure.md", "لا ينبغي تفعيل كل هذه الخصائص دون تحديد RTO وRPO وAvailability Requirements"),
    ("database-infrastructure.md", "لا يتم إدخال Redis أو Celery لمجرد وجودها ضمن Technology Stack محتمل"),
    ("database-infrastructure.md", "يجب تحديد Use Case يثبت الحاجة إلى Background Processing أو Shared Cache"),
    ("cloud-provider-evaluation.md", "يجب اختيار مزود الاستضافة بناءً على متطلبات المشروع الفعلية، وليس بناءً على شهرة المزود أو انتشار استخدامه"),
    ("cloud-provider-evaluation.md", "لا يعني أن MVP يجب أن يبدأ بـ Multi-Cloud Architecture"),
    ("cloud-provider-evaluation.md", "لا يوجد مزود معتمد حالياً"),
    ("environment-provisioning.md", "Repeatable Provisioning"),
    ("environment-provisioning.md", "Teardown Governance"),
    ("iac-architecture.md", "هذه خيارات للتقييم وليست قرارات معتمدة"),
    ("iac-architecture.md", "لا يتم إدخال Terraform أو OpenTofu في المشروع تلقائياً"),
    ("iac-state-management-policy.md", "لا يجوز حفظ State Files حساسة داخل Git Repository بصورة غير محمية"),
    ("iac-module-design.md", "هذا مثال مفاهيمي، وليس ملف Terraform أو OpenTofu جاهزاً للتنفيذ"),
    ("infrastructure-security.md", "Zero Trust Assessment"),
    ("infrastructure-monitoring-strategy.md", "يجب اختيار المنظومة وفق Hosting Strategy وحجم النظام والقدرات التشغيلية المتاحة"),
    ("backup-recovery-strategy.md", "Restore Testing"),
    ("disaster-recovery-plan.md", "لا يتم تحديد قيم نهائية دون تحليل أهمية الخدمات والبيانات وتكلفة الاستعادة ومتطلبات العملاء الحكوميين"),
    ("scalability-availability-assessment.md", "High Availability ليست مجرد تشغيل نسختين من التطبيق"),
    ("scalability-availability-assessment.md", "لا يتم إدخال Multi-Region أو Multi-Cloud أو Kubernetes دون متطلبات تشغيلية واضحة تبرر تكلفتها"),
    ("infrastructure-change-policy.md", "تتطلب هذه العمليات مراجعة واعتماداً صريحاً وخطة استعادة مناسبة"),
    ("acceptance-report.md", "كل ذلك يتطلب موافقة صريحة وخطة تنفيذ مستقلة"),
    ("acceptance-report.md", "لا تبدأ بالبنية التحتية المعقدة. ابدأ بتصميم قابل للتشغيل والصيانة، ثم أضف High Availability وMulti-Region وAdvanced IaC عندما تثبت المتطلبات الحاجة إليها"),
    ("acceptance-report.md", "PRODUCTION READINESS: NOT ASSESSED"),
]
for i, (f, s) in enumerate(LIT):
    t = (INF / f).read_text(encoding="utf-8")
    check(f"LIT-{i+1}", s in t)

# --- Chain ×4 ---
def adr_nums(pattern):
    out = []
    for p in sorted(DEC.glob("ADR-*.md")):
        m = re.match(pattern, p.stem)
        if m:
            out.append(int(m.group(1)))
    return out

chain = adr_nums(r"^ADR-(\d{6})-")
chain1116 = [n for n in chain if 111601 <= n <= 111620]
check("CHAIN-1:count20", len(chain1116) == 20)
check("CHAIN-2:no-shift", chain1116 == list(range(111601, 111621)))
proposed_all = all("PROPOSED" in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for n in chain1116) if chain1116 else False
check("CHAIN-3:PROPOSED", proposed_all)
gate_all = all("بوابة §28" in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for n in chain1116) if chain1116 else False
check("CHAIN-4:بوابة §28", gate_all)

# --- Legacy chains ×8 ---
check("LEG-1:11121..11129", len([n for n in adr_nums(r"^ADR-(\d{5})-") if 11121 <= n <= 11129]) == 9)
check("LEG-2:11130..11136", len([n for n in adr_nums(r"^ADR-(\d{5})-") if 11130 <= n <= 11136]) == 7)
check("LEG-3:111101..111114", len([n for n in chain if 111101 <= n <= 111114]) == 14)
check("LEG-4:111201..111216", len([n for n in chain if 111201 <= n <= 111216]) == 16)
check("LEG-5:111301..111317", len([n for n in chain if 111301 <= n <= 111317]) == 17)
check("LEG-6:111401..111418", len([n for n in chain if 111401 <= n <= 111418]) == 18)
check("LEG-7:111501..111519", len([n for n in chain if 111501 <= n <= 111519]) == 19)
legacy1116 = [p.stem for p in DEC.glob("ADR-1116-*.md")
              if not re.match(r"^ADR-1116\d{2}-", p.stem)]
check("LEG-8:ADR-1116-secrets-management", legacy1116 == ["ADR-1116-secrets-management"])

# --- FROZEN ×15 ---
wf = list((ROOT / ".github/workflows").glob("*")) if (ROOT / ".github/workflows").exists() else []
check("FROZEN-1:workflows==ci.yml", [p.name for p in wf] == ["ci.yml"])
infra_dirs = sorted(p.name for p in (ROOT / "infrastructure").iterdir() if p.is_dir())
check("FROZEN-2:infra-7-dirs", infra_dirs == ["cache", "database", "docker", "environments", "monitoring", "security", "storage"])
docker = sorted(p.name for p in (ROOT / "infrastructure/docker").glob("*"))
check("FROZEN-3:docker×3", docker == ["backend.Dockerfile", "docker-compose.yml", "web.Dockerfile"])
web_df = (ROOT / "infrastructure/docker/web.Dockerfile").read_text(encoding="utf-8")
check("FROZEN-4:web-node20-corepack", "node:20-alpine" in web_df and "corepack" in web_df)
be_df = (ROOT / "infrastructure/docker/backend.Dockerfile").read_text(encoding="utf-8")
check("FROZEN-5:backend-python312", "python:3.12-slim" in be_df)
compose = (ROOT / "infrastructure/docker/docker-compose.yml").read_text(encoding="utf-8")
check("FROZEN-6:compose-5-services", all(f"nexus-{n}" in compose for n in ["postgres", "redis", "backend", "celery", "web"]))
envs = ROOT / "infrastructure/environments"
check("FROZEN-7:environments×3×2", all((envs / d / "README.md").exists() and (envs / d / ".env.example").exists() for d in ["development", "staging", "production"]))
SECRET_RE = re.compile(r"(AKIA[0-9A-Z]{16}|sk-[A-Za-z0-9]{20}|-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----)")
check("FROZEN-8:no-secrets-in-examples", not any(SECRET_RE.search((envs / d / ".env.example").read_text(encoding="utf-8")) for d in ["development", "staging", "production"]))
rel = sorted(p.name for p in (ROOT / "scripts/release").glob("*"))
check("FROZEN-9:release-scripts×2", rel == ["README.md", "init-git.ps1"])
pkg = (ROOT / "package.json").read_text(encoding="utf-8")
check("FROZEN-10:version-pnpm", '"version": "0.1.0"' in pkg and '"packageManager": "pnpm@9.15.9"' in pkg)
migs = sorted(p.name for p in ROOT.glob("apps/backend/**/migrations/*.py") if p.name != "__init__.py")
check("FROZEN-11:migrations-0001-only", migs == ["0001_initial.py"])
check("FROZEN-12:no-tf", not list(ROOT.glob("**/*.tf")) and not list(ROOT.glob("**/*.tfstate")))
check("FROZEN-13:no-k8s", not (ROOT / "kubernetes").exists() and not (ROOT / "k8s").exists())
check("FROZEN-14:no-infra-new-dirs", not (ROOT / "infrastructure/iac").exists() and not (ROOT / "infrastructure/deployment").exists() and not (ROOT / "infrastructure/architecture").exists() and not (ROOT / "infrastructure/disaster-recovery").exists())
infra_files = list((ROOT / "infrastructure").rglob("*"))
check("FROZEN-15:infra-15-files", len([p for p in infra_files if p.is_file()]) == 15)

# --- LIVE ×2 ---
py_count = len(list(ROOT.glob("apps/backend/**/*.py")))
check("LIVE-1:backend-84py", py_count == 84)
venv = Path("/tmp/nexus-venv/bin/python")
pytest_out = ""
if venv.exists():
    r = subprocess.run([str(venv), "-m", "pytest", "-q", "."], cwd=ROOT / "apps/backend",
                       capture_output=True, text=True, timeout=600)
    pytest_out = (r.stdout or "") + (r.stderr or "")
check("LIVE-2:pytest-22-passed", "22 passed" in pytest_out)

# --- AC ×1 (خريطة D→AC) ---
AC_MAP = {
    "infrastructure-architecture.md": ["AC-01", "AC-19"],
    "compute-architecture.md": ["AC-02"],
    "network-architecture.md": ["AC-03"],
    "edge-infrastructure.md": ["AC-04"],
    "storage-architecture.md": ["AC-05"],
    "database-infrastructure.md": ["AC-06"],
    "cloud-provider-evaluation.md": ["AC-07"],
    "environment-provisioning.md": ["AC-08"],
    "iac-architecture.md": ["AC-09", "AC-10"],
    "iac-module-design.md": ["AC-09"],
    "iac-state-management-policy.md": ["AC-11"],
    "infrastructure-security.md": ["AC-12"],
    "infrastructure-monitoring-strategy.md": ["AC-13"],
    "backup-recovery-strategy.md": ["AC-14"],
    "disaster-recovery-plan.md": ["AC-15"],
    "infrastructure-cost-governance.md": ["AC-16"],
    "scalability-availability-assessment.md": ["AC-17"],
    "infrastructure-change-policy.md": ["AC-18"],
    "adr-register.md": ["AC-20"],
    "acceptance-report.md": ["AC-21", "AC-22"],
}
ac_ok = all(a in (INF / f).read_text(encoding="utf-8") for f, ids in AC_MAP.items() for a in ids)
check("AC-1:mapping-D-to-AC", ac_ok)

# --- REG ×3 ---
reg = (ROOT / "docs/architecture/repository/repository-decisions.md").read_text(encoding="utf-8")
check("REG-1:C-47", reg.count("| C-47 |") == 1)
check("REG-2:D-61", reg.count("| D-61 |") == 1)
check("REG-3:ADR-111601-registered", "ADR-111601" in reg)

# --- سلفي ×1 ---
check("LEGACY-VAL:11.1.15", (ROOT / "scripts/validation/validate-phase-11.1.15.py").exists())

# --- VR/CR + README/CHANGELOG ×4 ---
vr = ROOT / "docs/validation/phase-11.1.16-validation-report.md"
cr = ROOT / "docs/reports/phase-11.1.16-completion-report.md"
vrt = vr.read_text(encoding="utf-8") if vr.exists() else ""
crt = cr.read_text(encoding="utf-8") if cr.exists() else ""
check("VR-1", vr.exists() and "95" in vrt and "EXIT 0" in vrt)
check("CR-1", cr.exists() and "PRODUCTION READINESS: NOT ASSESSED" in crt)
readme = (ROOT / "README.md").read_text(encoding="utf-8")
check("README-1", "PHASE 11.1.16 — Infrastructure Architecture, Environment Provisioning & Infrastructure as Code Engineering" in readme and "PHASE 11.1.17" in readme)
chlog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
i16 = chlog.find("المرحلة الفرعية 11.1.16")
i15 = chlog.find("المرحلة الفرعية 11.1.15")
check("CHANGELOG-1", 0 < i15 and (i16 != -1 and i16 < i15))

# --- بوابة §28 ×3 ---
ar = (INF / "acceptance-report.md").read_text(encoding="utf-8")
check("GATE-1:PROPOSED×4", ar.count("| PROPOSED |") == 4)
check("GATE-2:PENDING×4", ar.count("| **PENDING** |") == 4)
check("GATE-3:NOT×3", "Infrastructure Implementation | **NOT STARTED**" in ar and "Cloud Resources | **NOT CREATED**" in ar and "Security Audit | **NOT PERFORMED**" in ar)

# --- §29 ×2 ---
check("STAGES-1:five", all(s in ar for s in ["Stage 1 — Infrastructure Discovery", "Stage 2 — Infrastructure Architecture", "Stage 3 — IaC Foundation", "Stage 4 — Environment Provisioning", "Stage 5 — Operational Infrastructure"]))
check("STAGES-2:final-rec", "لا تبدأ بالبنية التحتية المعقدة" in ar)

total = 95
print(f"phase-11.1.16: {ok}/{total} checks passed")
if fails:
    for f in fails:
        print(f"  FAIL: {f}")
    sys.exit(1)
sys.exit(0)
