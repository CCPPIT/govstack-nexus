#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Phase 11.1.15 validator — CI/CD Pipeline Architecture & Continuous Delivery Engineering (84 checks)."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CICD = ROOT / "docs/engineering/development-environment/cicd"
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
    "cicd-architecture.md", "build-strategy.md", "artifact-management.md",
    "container-image-strategy.md", "registry-evaluation.md", "environment-architecture.md",
    "environment-promotion-policy.md", "deployment-architecture.md", "migration-governance.md",
    "release-management.md", "deployment-approval-policy.md", "rollback-recovery-plan.md",
    "deployment-security.md", "configuration-management-strategy.md", "post-deployment-verification.md",
    "release-observability.md", "iac-assessment.md", "adr-register.md", "acceptance-report.md",
]
SECTIONS = ["## الغرض", "## النطاق", "## التفاصيل التقنية", "## الاعتماديات", "## معايير القبول", "## المراجع"]

# --- DOC ×19 ---
for i, name in enumerate(DOCS):
    p = CICD / name
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    check(f"DOC-{i+1}:{name}", p.exists()
          and f"MVB-PH11.1.15-D-{111501+i}" in t
          and "Proposed — Pending Approval (بوابة §29)" in t
          and all(s in t for s in SECTIONS))

# --- LIT ×24 ---
LIT = [
    ("cicd-architecture.md", "اعتماد Continuous Delivery كتصور مبدئي، مع إبقاء Production Deployment خاضعاً لموافقة صريحة وسياسة Release Governance"),
    ("cicd-architecture.md", "هذه استراتيجية أكثر تقدماً، وليست افتراضاً مناسباً لكل نظام حكومي"),
    ("cicd-architecture.md", "هذا تصور مستهدف، وليس وصفاً للبنية الحالية"),
    ("cicd-architecture.md", "لا ينبغي دمج جميع العمليات في Workflow ضخم يصعب فهمه وصيانته"),
    ("build-strategy.md", "يجب عدم افتراض أن جميع Builds ستكون متطابقة على مستوى Binary Hash دون تحديد ما إذا كانت الأدوات تدعم Reproducible Builds فعلياً"),
    ("artifact-management.md", "بعد اعتماد Artifact، يجب ألا يتم استبدال محتواه بصمت"),
    ("artifact-management.md", "لا ينبغي إعادة بناء نسخة مختلفة من الكود عند نقلها من Staging إلى Production؛ يجب ترقية نفس Artifact الذي تم التحقق منه"),
    ("container-image-strategy.md", "هذه الصور ليست موجودة حالياً، ويجب عدم إنشاء Dockerfiles قبل اعتماد تفاصيل Containerization"),
    ("container-image-strategy.md", "عدم الاعتماد على latest كمرجع وحيد لنسخة إنتاج"),
    ("registry-evaluation.md", "لا يتم اختيار Registry قبل تحديد Hosting Strategy والقيود الأمنية والتشغيلية"),
    ("environment-architecture.md", "يجب منع استخدام Production Credentials في بيئات Development أو Testing"),
    ("environment-architecture.md", "لا يجوز نسخ بيانات المواطنين أو البيانات الحكومية الحقيقية إلى بيئات التطوير والاختبار دون أساس قانوني وسياسة أمنية معتمدة"),
    ("environment-promotion-policy.md", "يجب أن يبقى Artifact Identity ثابتاً خلال عملية الترقية"),
    ("deployment-architecture.md", "هذه الاستراتيجيات خيارات تقييمية، ولا ينبغي اعتماد إحداها دون معرفة البنية التحتية ومتطلبات Availability"),
    ("deployment-architecture.md", "تجنب إدخال Kubernetes دون مبرر"),
    ("migration-governance.md", "يجب ألا يتم تشغيل Django Migrations بصورة عشوائية أو متزامنة من عدة Application Instances"),
    ("migration-governance.md", "لا تفترض أن Database Migration قابلة للتراجع دائماً"),
    ("deployment-approval-policy.md", "الأدوار هنا مقترحة، ويجب مطابقتها مع الهيكل التنظيمي الفعلي"),
    ("deployment-approval-policy.md", "لا يجوز أن تتحول Emergency Release إلى مسار دائم لتجاوز الجودة"),
    ("rollback-recovery-plan.md", "لا يمكن افتراض أن التراجع عن التطبيق سيعيد قاعدة البيانات تلقائياً إلى حالتها السابقة"),
    ("deployment-security.md", "لا يعني إدراج هذه الأدوات اعتمادها؛ يجب تحديد الأولويات حسب مخاطر المشروع"),
    ("post-deployment-verification.md", "نجاح Deployment لا يعني بالضرورة أن التطبيق يعمل بصورة صحيحة"),
    ("iac-assessment.md", "لا يتم إدخال Terraform أو OpenTofu في المشروع تلقائياً"),
    ("acceptance-report.md", "أي تنفيذ يتطلب فحصاً للمستودع، ومراجعة للمتطلبات، وموافقة صريحة منفصلة"),
]
for i, (f, s) in enumerate(LIT):
    t = (CICD / f).read_text(encoding="utf-8")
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
chain1115 = [n for n in chain if 111501 <= n <= 111519]
check("CHAIN-1:count19", len(chain1115) == 19)
check("CHAIN-2:no-shift", chain1115 == list(range(111501, 111520)))
proposed_all = all("PROPOSED" in (DEC / f"ADR-{n}-" ).parent.joinpath(
    next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for n in chain1115) if chain1115 else False
check("CHAIN-3:PROPOSED", proposed_all)
gate_all = all("بوابة §29" in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for n in chain1115) if chain1115 else False
check("CHAIN-4:بوابة §29", gate_all)

# --- Legacy chains ×7 ---
check("LEG-1:11121..11129", len([n for n in adr_nums(r"^ADR-(\d{5})-") if 11121 <= n <= 11129]) == 9)
check("LEG-2:11130..11136", len([n for n in adr_nums(r"^ADR-(\d{5})-") if 11130 <= n <= 11136]) == 7)
check("LEG-3:111101..111114", len([n for n in chain if 111101 <= n <= 111114]) == 14)
check("LEG-4:111201..111216", len([n for n in chain if 111201 <= n <= 111216]) == 16)
check("LEG-5:111301..111317", len([n for n in chain if 111301 <= n <= 111317]) == 17)
check("LEG-6:111401..111418", len([n for n in chain if 111401 <= n <= 111418]) == 18)
legacy1115 = [p.stem for p in DEC.glob("ADR-1115-*.md")
              if not re.match(r"^ADR-1115\d{2}-", p.stem)]
check("LEG-7:ADR-1115-cd-governance", legacy1115 == ["ADR-1115-cd-governance"])

# --- FROZEN ×14 ---
wf = list((ROOT / ".github/workflows").glob("*")) if (ROOT / ".github/workflows").exists() else []
check("FROZEN-1:workflows==ci.yml", [p.name for p in wf] == ["ci.yml"])
ci = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8") if (ROOT / ".github/workflows/ci.yml").exists() else ""
check("FROZEN-2:ci.yml-no-deploy", ci != "" and "deploy" not in ci.lower())
docker = sorted(p.name for p in (ROOT / "infrastructure/docker").glob("*")) if (ROOT / "infrastructure/docker").exists() else []
check("FROZEN-3:docker×3", docker == ["backend.Dockerfile", "docker-compose.yml", "web.Dockerfile"])
web_df = (ROOT / "infrastructure/docker/web.Dockerfile").read_text(encoding="utf-8") if (ROOT / "infrastructure/docker/web.Dockerfile").exists() else ""
check("FROZEN-4:web-node20-corepack", "node:20-alpine" in web_df and "corepack" in web_df)
be_df = (ROOT / "infrastructure/docker/backend.Dockerfile").read_text(encoding="utf-8") if (ROOT / "infrastructure/docker/backend.Dockerfile").exists() else ""
check("FROZEN-5:backend-python312", "python:3.12-slim" in be_df and "pip install" in be_df)
compose = (ROOT / "infrastructure/docker/docker-compose.yml").read_text(encoding="utf-8") if (ROOT / "infrastructure/docker/docker-compose.yml").exists() else ""
names5 = all(f"nexus-{n}" in compose for n in ["postgres", "redis", "backend", "celery", "web"])
check("FROZEN-6:compose-5-services", names5 and "kubernetes" not in compose.lower())
envs = ROOT / "infrastructure/environments"
env_ok = envs.exists() and all(
    (envs / d / "README.md").exists() and (envs / d / ".env.example").exists()
    for d in ["development", "staging", "production"])
check("FROZEN-7:environments×3×2", env_ok)
SECRET_RE = re.compile(r"(AKIA[0-9A-Z]{16}|sk-[A-Za-z0-9]{20}|-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----)")
env_clean = True
for d in ["development", "staging", "production"]:
    ex = envs / d / ".env.example"
    if ex.exists() and SECRET_RE.search(ex.read_text(encoding="utf-8")):
        env_clean = False
check("FROZEN-8:no-secrets-in-examples", env_clean)
rel = sorted(p.name for p in (ROOT / "scripts/release").glob("*")) if (ROOT / "scripts/release").exists() else []
check("FROZEN-9:release-scripts×2", rel == ["README.md", "init-git.ps1"])
pkg = (ROOT / "package.json").read_text(encoding="utf-8") if (ROOT / "package.json").exists() else ""
check("FROZEN-10:version-pnpm", '"version": "0.1.0"' in pkg and '"packageManager": "pnpm@9.15.9"' in pkg)
migs = sorted(p.name for p in ROOT.glob("apps/backend/**/migrations/*.py") if p.name != "__init__.py")
check("FROZEN-11:migrations-0001-only", migs == ["0001_initial.py"])
check("FROZEN-12:no-terraform", not list(ROOT.glob("**/*.tf")))
check("FROZEN-13:no-k8s", not (ROOT / "kubernetes").exists() and not (ROOT / "k8s").exists())
check("FROZEN-14:no-CODEOWNERS", not (ROOT / "CODEOWNERS").exists() and not (ROOT / ".github/CODEOWNERS").exists())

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
    "cicd-architecture.md": ["AC-01", "AC-02", "AC-03"],
    "build-strategy.md": ["AC-04"],
    "artifact-management.md": ["AC-05", "AC-06"],
    "container-image-strategy.md": ["AC-07"],
    "registry-evaluation.md": ["AC-08"],
    "environment-architecture.md": ["AC-09"],
    "environment-promotion-policy.md": ["AC-10"],
    "deployment-architecture.md": ["AC-11"],
    "migration-governance.md": ["AC-12"],
    "release-management.md": ["AC-13"],
    "deployment-approval-policy.md": ["AC-14"],
    "rollback-recovery-plan.md": ["AC-15"],
    "deployment-security.md": ["AC-16"],
    "configuration-management-strategy.md": ["AC-17"],
    "post-deployment-verification.md": ["AC-18"],
    "release-observability.md": ["AC-19"],
    "iac-assessment.md": ["AC-20"],
    "adr-register.md": ["AC-21"],
    "acceptance-report.md": ["AC-22", "AC-23"],
}
ac_ok = all(a in (CICD / f).read_text(encoding="utf-8") for f, ids in AC_MAP.items() for a in ids)
check("AC-1:mapping-D-to-AC", ac_ok)

# --- REG ×3 ---
reg = (ROOT / "docs/architecture/repository/repository-decisions.md").read_text(encoding="utf-8")
check("REG-1:C-46", reg.count("| C-46 |") == 1)
check("REG-2:D-59", reg.count("| D-59 |") == 1)
check("REG-3:ADR-111501-registered", "ADR-111501" in reg)

# --- سلفي ×1 ---
check("LEGACY-VAL:11.1.14", (ROOT / "scripts/validation/validate-phase-11.1.14.py").exists())

# --- VR/CR + README/CHANGELOG ×4 ---
vr = ROOT / "docs/validation/phase-11.1.15-validation-report.md"
cr = ROOT / "docs/reports/phase-11.1.15-completion-report.md"
vrt = vr.read_text(encoding="utf-8") if vr.exists() else ""
crt = cr.read_text(encoding="utf-8") if cr.exists() else ""
check("VR-1", vr.exists() and "84" in vrt and "EXIT 0" in vrt)
check("CR-1", cr.exists() and "PRODUCTION READINESS: NOT ASSESSED" in crt)
readme = (ROOT / "README.md").read_text(encoding="utf-8")
check("README-1", "PHASE 11.1.15 — CI/CD Pipeline Architecture & Continuous Delivery Engineering" in readme and "PHASE 11.1.16" in readme)
chlog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
i15 = chlog.find("المرحلة الفرعية 11.1.15")
i14 = chlog.find("المرحلة الفرعية 11.1.14")
check("CHANGELOG-1", 0 < i14 and (i15 != -1 and i15 < i14))

# --- بوابة §29 ×3 ---
ar = (CICD / "acceptance-report.md").read_text(encoding="utf-8")
check("GATE-1:PENDING×3", "CI/CD Platform | **PENDING**" in ar and "Artifact Registry | **PENDING**" in ar and "Deployment Platform | **PENDING**" in ar)
check("GATE-2:NOT-AUTHORIZED", "Deployment | **NOT AUTHORIZED**" in ar and "Security Audit | **NOT PERFORMED**" in ar and "Approval | **PENDING**" in ar)
check("GATE-3:NOT-ASSESSED", "Implementation | **NOT STARTED**" in ar and "Repository Inspection | **REQUIRED" in ar and "PRODUCTION READINESS: NOT ASSESSED" in ar)

# --- §30 ×2 ---
check("STAGES-1:five", all(s in ar for s in ["Stage 1 — CI Foundation", "Stage 2 — Artifact Engineering", "Stage 3 — Controlled Delivery", "Stage 4 — Deployment Engineering", "Stage 5 — Advanced Delivery"]))
check("STAGES-2:progressive", "لا حاجة إلى إدخال جميع تقنيات النشر المتقدمة في بداية المشروع" in ar)

total = 84
print(f"phase-11.1.15: {ok}/{total} checks passed")
if fails:
    for f in fails:
        print(f"  FAIL: {f}")
    sys.exit(1)
sys.exit(0)
