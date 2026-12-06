#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Phase 11.1.17 validator — Infrastructure Security, IAM, Secrets Management & Zero Trust Engineering (93 checks)."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SEC = ROOT / "docs/security"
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
    "infrastructure-security-architecture.md", "iam-architecture.md", "authentication-specification.md",
    "authorization-specification.md", "rbac-matrix.md", "abac-policy-specification.md",
    "pam-specification.md", "workload-identity-specification.md", "secrets-management-specification.md",
    "key-management-specification.md", "encryption-architecture.md", "zero-trust-architecture.md",
    "network-security-specification.md", "cspm-assessment.md", "vulnerability-management-plan.md",
    "secure-iac-specification.md", "cicd-security-specification.md", "security-logging-specification.md",
    "incident-response-plan.md", "government-security-governance.md", "adr-register.md",
    "risk-register.md", "validation-plan.md",
]
SECTIONS = ["## الغرض", "## النطاق", "## التفاصيل التقنية", "## الاعتماديات", "## معايير القبول", "## المراجع"]

# --- DOC ×23 ---
for i, name in enumerate(DOCS):
    p = SEC / name
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    check(f"DOC-{i+1}:{name}", p.exists()
          and f"MVB-PH11.1.17-D-{111701+i}" in t
          and "Proposed — Pending Approval" in t
          and all(s in t for s in SECTIONS))

# --- LIT ×32 ---
LIT = [
    ("infrastructure-security-architecture.md", "هذا مخطط معماري مقترح، وليس وصفاً لبنية منشورة أو منفذة"),
    ("infrastructure-security-architecture.md", "الهدف ليس مجرد إضافة تسجيل دخول أو إعداد Firewall، بل بناء نموذج أمني متكامل"),
    ("infrastructure-security-architecture.md", "الهيكل التالي تصور تنظيمي، ولا يعني إنشاء هذه الملفات أو المجلدات حالياً"),
    ("infrastructure-security-architecture.md", "No security-sensitive configuration may be implemented before its architecture, ownership, risk, and approval requirements are established."),
    ("iam-architecture.md", "لا يجوز مشاركة حساب شخصي بين الخدمات أو استخدام حساب مسؤول بشري لتشغيل العمليات الآلية"),
    ("iam-architecture.md", "قرار الاختيار: PENDING APPROVAL"),
    ("authentication-specification.md", "مطلوبة للحسابات الحساسة"),
    ("authentication-specification.md", "ليس بروتوكول مصادقة بحد ذاته"),
    ("authentication-specification.md", "منع تخزين كلمات المرور بصيغ قابلة للاسترجاع"),
    ("authorization-specification.md", "التحقق من الصلاحيات في Backend وليس في واجهة المستخدم فقط"),
    ("authorization-specification.md", "منع الوصول غير المصرح به إلى بيانات المؤسسات الأخرى"),
    ("rbac-matrix.md", "هذه الأدوار مقترحة، وتحتاج إلى اعتمادها ضمن Identity and Access Management Architecture"),
    ("abac-policy-specification.md", "user.organization_id != submission.provider_organization_id"),
    ("pam-specification.md", "فصل الحساب الإداري عن الحساب اليومي"),
    ("pam-specification.md", "تطبيق Break-glass Access بسياسات محكمة"),
    ("workload-identity-specification.md", "يجب تفضيل الهويات قصيرة العمر والابتعاد عن Static Credentials طويلة العمر عندما تتوفر آلية أكثر أماناً"),
    ("workload-identity-specification.md", "منع استخدام حسابات مشتركة غير قابلة للتتبع"),
    ("secrets-management-specification.md", "Never Hardcode Secrets"),
    ("secrets-management-specification.md", "Never Commit Secrets to Git"),
    ("secrets-management-specification.md", "لا يُعتبر تخزين الأسرار في Kubernetes Secrets وحده ضماناً كافياً لحمايتها"),
    ("secrets-management-specification.md", "يجب منع إعادة استخدام Production Secrets في Development أو Testing"),
    ("key-management-specification.md", "منع إدراج المفاتيح الخاصة في مستودع Git"),
    ("encryption-architecture.md", "استخدام TLS بإعدادات آمنة، وتقييم mTLS للاتصالات الداخلية الحساسة"),
    ("zero-trust-architecture.md", "Zero Trust ليس منتجاً يتم تثبيته، بل نموذج معماري وسياسات أمنية مستمرة"),
    ("zero-trust-architecture.md", "عدم الاعتماد على موقع الشبكة وحده"),
    ("network-security-specification.md", "لا يتم فتح أي منفذ أو تعديل قاعدة Firewall دون مراجعة وموافقة"),
    ("cspm-assessment.md", "اختيار الأداة يعتمد على مزود السحابة والبنية المعتمدة"),
    ("vulnerability-management-plan.md", "يجب عدم وضع مدد إصلاح ثابتة قبل اعتماد Vulnerability Management Policy ومراعاة مستوى المخاطر والمتطلبات التنظيمية"),
    ("cicd-security-specification.md", "يجب تفضيل Workload Federation أو آليات المصادقة قصيرة العمر عند دعمها، بدلاً من تخزين Cloud Credentials ثابتة وطويلة العمر في متغيرات Pipeline"),
    ("security-logging-specification.md", "يجب منع تسجيل كلمات المرور أو Tokens أو Secrets داخل السجلات"),
    ("government-security-governance.md", "هذه مراجع للتقييم والمواءمة، ولا يعني إدراجها أن المنصة حاصلة على شهادة أو اعتماد رسمي"),
    ("government-security-governance.md", "لا يتم اختيار نموذج العزل قبل اعتماد Multi-Tenancy Architecture ومتطلبات العملاء الحكوميين"),
]
# fix placeholder: real §22 verbatim in D-111701
for i, (f, s) in enumerate(LIT):
    t = (SEC / f).read_text(encoding="utf-8")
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
chain1117 = [n for n in chain if 111701 <= n <= 111722]
check("CHAIN-1:count22", len(chain1117) == 22)
check("CHAIN-2:no-shift", chain1117 == list(range(111701, 111723)))
proposed_all = all("PROPOSED" in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for n in chain1117) if chain1117 else False
check("CHAIN-3:PROPOSED", proposed_all)
tmpl_all = all(all(k in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for k in ["السياق (Context)", "بيان المشكلة (Problem Statement)", "البدائل (Options Considered)", "القرار (Decision)", "الحالة (Status)"]) for n in chain1117) if chain1117 else False
check("CHAIN-4:template-§23", tmpl_all)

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

# --- FROZEN ×15 ---
wf = list((ROOT / ".github/workflows").glob("*"))
check("FROZEN-1:workflows==ci.yml", [p.name for p in wf] == ["ci.yml"])
infra_dirs = sorted(p.name for p in (ROOT / "infrastructure").iterdir() if p.is_dir())
check("FROZEN-2:infra-7-dirs", infra_dirs == ["cache", "database", "docker", "environments", "monitoring", "security", "storage"])
compose = (ROOT / "infrastructure/docker/docker-compose.yml").read_text(encoding="utf-8")
check("FROZEN-3:compose-5-services", all(f"nexus-{n}" in compose for n in ["postgres", "redis", "backend", "celery", "web"]))
envs = ROOT / "infrastructure/environments"
check("FROZEN-4:environments×3×2", all((envs / d / "README.md").exists() and (envs / d / ".env.example").exists() for d in ["development", "staging", "production"]))
SECRET_RE = re.compile(r"(AKIA[0-9A-Z]{16}|sk-[A-Za-z0-9]{20}|-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----)")
check("FROZEN-5:no-secrets-in-examples", not any(SECRET_RE.search((envs / d / ".env.example").read_text(encoding="utf-8")) for d in ["development", "staging", "production"]))
pkg = (ROOT / "package.json").read_text(encoding="utf-8")
check("FROZEN-6:version-pnpm", '"version": "0.1.0"' in pkg and '"packageManager": "pnpm@9.15.9"' in pkg)
migs = sorted(p.name for p in ROOT.glob("apps/backend/**/migrations/*.py") if p.name != "__init__.py")
check("FROZEN-7:migrations-0001-only", migs == ["0001_initial.py"])
check("FROZEN-8:no-tf", not list(ROOT.glob("**/*.tf")) and not list(ROOT.glob("**/*.tfstate")))
check("FROZEN-9:no-keys-certs", not list(ROOT.glob("**/*.pem")) and not list(ROOT.glob("**/*.key")) and not list(ROOT.glob("**/*.p12")))
check("FROZEN-10:security-legacy-preserved", (SEC / "README.md").exists() and (SEC / "security-standards.md").exists())
check("FROZEN-11:no-security-subdirs", not any(p.is_dir() for p in SEC.iterdir()))
check("FROZEN-12:no-new-infra-security-dirs", not (ROOT / "infrastructure/security/iam").exists() and not (ROOT / "infrastructure/security/encryption").exists() and not (ROOT / "infrastructure/security/secrets").exists())
check("FROZEN-13:no-identity-providers-dir", not (ROOT / "integrations/identity-providers").exists())
shared = ROOT / "apps/backend/shared"
check("FROZEN-14:no-shared-security-dirs", not (shared / "security").exists() and not (shared / "authentication").exists() and not (shared / "authorization").exists() and not (shared / "audit").exists())
check("FROZEN-15:gov-legacy-preserved", (ROOT / "governance/security/README.md").exists() and not (ROOT / "governance/security-policies").exists())

# --- LIVE ×3 ---
py_count = len(list(ROOT.glob("apps/backend/**/*.py")))
check("LIVE-1:backend-84py", py_count == 84)
base = (ROOT / "apps/backend/config/settings/base.py").read_text(encoding="utf-8")
check("LIVE-2:jwt-deferred-verbatim", "يضاف JWT في مرحلة المصادقة الفعلية" in base and "AUTH_PASSWORD_VALIDATORS" in base)
venv = Path("/tmp/nexus-venv/bin/python")
pytest_out = ""
if venv.exists():
    r = subprocess.run([str(venv), "-m", "pytest", "-q", "."], cwd=ROOT / "apps/backend", capture_output=True, text=True, timeout=600)
    pytest_out = (r.stdout or "") + (r.stderr or "")
check("LIVE-3:pytest-22-passed", "22 passed" in pytest_out)

# --- AC ×1 ---
AC_MAP = {
    "infrastructure-security-architecture.md": ["AC-01"],
    "iam-architecture.md": ["AC-02", "AC-03"],
    "authentication-specification.md": ["AC-04"],
    "authorization-specification.md": ["AC-05"],
    "rbac-matrix.md": ["AC-06"],
    "abac-policy-specification.md": ["AC-07"],
    "pam-specification.md": ["AC-08"],
    "workload-identity-specification.md": ["AC-09", "AC-10"],
    "secrets-management-specification.md": ["AC-11"],
    "key-management-specification.md": ["AC-12"],
    "encryption-architecture.md": ["AC-13"],
    "zero-trust-architecture.md": ["AC-14"],
    "network-security-specification.md": ["AC-15"],
    "cspm-assessment.md": ["AC-16"],
    "vulnerability-management-plan.md": ["AC-17"],
    "secure-iac-specification.md": ["AC-18"],
    "cicd-security-specification.md": ["AC-19"],
    "security-logging-specification.md": ["AC-20"],
    "incident-response-plan.md": ["AC-21"],
    "government-security-governance.md": ["AC-22"],
    "adr-register.md": ["AC-23"],
    "risk-register.md": ["AC-23"],
    "validation-plan.md": ["AC-24"],
}
ac_ok = all(a in (SEC / f).read_text(encoding="utf-8") for f, ids in AC_MAP.items() for a in ids)
check("AC-1:mapping-D-to-AC", ac_ok)

# --- REG ×3 ---
reg = (ROOT / "docs/architecture/repository/repository-decisions.md").read_text(encoding="utf-8")
check("REG-1:C-48", reg.count("| C-48 |") == 1)
check("REG-2:D-62", reg.count("| D-62 |") == 1)
check("REG-3:ADR-111701-registered", "ADR-111701" in reg)

# --- سلفي ×1 ---
check("LEGACY-VAL:11.1.16", (ROOT / "scripts/validation/validate-phase-11.1.16.py").exists())

# --- VR/CR + README/CHANGELOG ×4 ---
vr = ROOT / "docs/validation/phase-11.1.17-validation-report.md"
cr = ROOT / "docs/reports/phase-11.1.17-completion-report.md"
vrt = vr.read_text(encoding="utf-8") if vr.exists() else ""
crt = cr.read_text(encoding="utf-8") if cr.exists() else ""
check("VR-1", vr.exists() and "98" in vrt and "EXIT 0" in vrt)
check("CR-1", cr.exists() and "PHASE 11.1.17 — DOCUMENTATION COMPLETE" in crt and "Security Audit: NOT PERFORMED" in crt)
readme = (ROOT / "README.md").read_text(encoding="utf-8")
check("README-1", "PHASE 11.1.17 — Infrastructure Security, IAM, Secrets Management & Zero Trust Engineering" in readme and "PHASE 11.1.18" in readme)
chlog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
i17 = chlog.find("المرحلة الفرعية 11.1.17")
i16 = chlog.find("المرحلة الفرعية 11.1.16")
check("CHANGELOG-1", 0 < i16 and (i17 != -1 and i17 < i16))

# --- الحالة الختامية ×2 ---
vp = (SEC / "validation-plan.md").read_text(encoding="utf-8")
check("GATE-1:statuses", "Current Status: PROPOSED — PENDING APPROVAL" in vp and "Implementation: NOT STARTED" in vp and "Security Audit: NOT PERFORMED" in vp and "Approval: PENDING" in vp)
check("GATE-2:final-rule", "Security is not a single feature or infrastructure component." in vp and "PHASE 11.1.17 — DOCUMENTATION COMPLETE" in vp and "11.1.18" in vp)

total = 98
print(f"phase-11.1.17: {ok}/{total} checks passed")
if fails:
    for f in fails:
        print(f"  FAIL: {f}")
    sys.exit(1)
sys.exit(0)
