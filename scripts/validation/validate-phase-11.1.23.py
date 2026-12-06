#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Phase 11.1.23 validator — Validation & Audit, DevOps Foundation Readiness & Final Engineering Validation (160 checks)."""
import re
import os  # اجتياز ملفات المصدر مع استثناء الاعتماديات المولدة
import shutil  # البحث عن أداة Ruff في مسارات البيئة النشطة
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AUD = ROOT / "docs/audits"
DEC = ROOT / "docs/decisions"
REGP = ROOT / "docs/architecture/repository/repository-decisions.md"
ok = 0
fails = []


def check(name, cond):
    global ok
    if cond:
        ok += 1
    else:
        fails.append(name)


def no_local_key_material():  # فحص ملفات الشهادات والمفاتيح في ملفات المشروع فقط
    generated_directories = {".git", ".next", ".venv", "coverage", "dist", "node_modules", "__pycache__"}  # استثناء مخرجات الأدوات والاعتماديات
    protected_extensions = {".key", ".p12", ".pem"}  # الامتدادات التي يجب ألا توجد ضمن ملفات المصدر
    for current_root, directories, filenames in os.walk(ROOT):  # اجتياز شجرة المستودع من الجذر
        directories[:] = [name for name in directories if name not in generated_directories]  # استثناء المجلدات المولدة قبل النزول إليها
        if any(Path(filename).suffix.lower() in protected_extensions for filename in filenames):  # فحص امتدادات الملفات الموجودة
            return False  # إيقاف الفحص عند العثور على مادة مفتاح أو شهادة
    return True  # تأكيد خلو ملفات المشروع من الامتدادات المحمية


DOCS = [
    "phase-11-validation-strategy.md", "architecture-verification-report.md",
    "repository-audit-report.md", "workstation-readiness-report.md",
    "frontend-readiness-report.md", "backend-readiness-report.md",
    "database-readiness-report.md", "dependency-supply-chain-audit.md",
    "configuration-secrets-audit.md", "containerization-audit.md",
    "testing-readiness-report.md", "cicd-readiness-report.md",
    "infrastructure-readiness-report.md", "security-readiness-report.md",
    "monitoring-operations-audit.md", "business-continuity-dr-audit.md",
    "finops-readiness-report.md", "infrastructure-governance-audit.md",
    "cross-phase-consistency-matrix.md", "requirements-traceability-matrix.md",
    "audit-findings-register.md", "remediation-plan.md",
    "readiness-scoring-report.md", "devops-foundation-readiness-report.md",
    "final-engineering-validation-decision.md",
]
SECTIONS = ["## الغرض", "## النطاق", "## التفاصيل التقنية", "## الاعتماديات", "## معايير القبول", "## المراجع"]

# --- DOC ×25 ---
for i, name in enumerate(DOCS):
    p = AUD / name
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    check(f"DOC-{i+1}:{name}", p.exists()
          and f"MVB-PH11.1.23-D-{112301+i}" in t
          and "Proposed — Pending Approval" in t
          and "2026-12-04" in t
          and all(s in t for s in SECTIONS))

texts = {name: (AUD / name).read_text(encoding="utf-8") for name in DOCS}

# --- LIT ×41 ---
LIT = [
    ("phase-11-validation-strategy.md", "إنها مرحلة Verification & Audit."),
    ("phase-11-validation-strategy.md", "الهدف النهائي: إصدار DevOps Foundation Readiness Report"),
    ("phase-11-validation-strategy.md", "VAL-018 Implementation Gate"),
    ("phase-11-validation-strategy.md", "Level 5 — Evidence-Based Audit"),
    ("phase-11-validation-strategy.md", "ملاحظة: لا تُعد هذه القائمة دليلاً على أن جميع المكونات قد أُنشئت أو نُفذت."),
    ("phase-11-validation-strategy.md", "بعد الحصول على صلاحية التنفيذ والموافقة اللازمة"),
    ("architecture-verification-report.md", "Phase 10 (Repository Foundation)"),
    ("repository-audit-report.md", "لا يجوز اعتبار ملف موجود دليلاً على أن الوظيفة التي يصفها تعمل فعلياً"),
    ("repository-audit-report.md", "الجرد الفعلي للمستودع (Level 3"),
    ("workstation-readiness-report.md", "لا يتم الادعاء بأن جهاز المطور يحقق هذه المتطلبات قبل فحصه فعلياً"),
    ("workstation-readiness-report.md", "Runtime Availability if Approved"),
    ("frontend-readiness-report.md", "Documented Runtime Strategy"),
    ("frontend-readiness-report.md", "Defined Localization"),
    ("backend-readiness-report.md", "Domain Layer لا يعتمد على Django ORM"),
    ("backend-readiness-report.md", "لا يُشترط أن تكون جميع Bounded Contexts المستقبلية قد نُفذت"),
    ("database-readiness-report.md", "DBV-012"),
    ("dependency-supply-chain-audit.md", "vulnerability-scanning-strategy"),
    ("configuration-secrets-audit.md", "لا تُحفظ الأسرار داخل Git."),
    ("configuration-secrets-audit.md", "لا تُعرض الأسرار في Logs."),
    ("containerization-audit.md", "لا ينبغي إضافة خدمات اختيارية لمجرد وجودها في التصاميم السابقة"),
    ("testing-readiness-report.md", "وجود Testing Strategy لا يعني نجاح الاختبارات"),
    ("testing-readiness-report.md", "pytest 22 passed"),
    ("cicd-readiness-report.md", "إنشاء CI/CD Pipeline فعلي"),
    ("infrastructure-readiness-report.md", "لا يوجد مزود معتمد حالياً"),
    ("infrastructure-readiness-report.md", "Cloud Provider: NOT SELECTED"),
    ("security-readiness-report.md", "تنفيذ Security Remediation"),
    ("monitoring-operations-audit.md", "Observability حية جزئياً"),
    ("business-continuity-dr-audit.md", "لا تُعتبر النسخ الاحتياطية أو إجراءات الاستعادة فعالة قبل تنفيذ اختبارات استعادة موثقة"),
    ("business-continuity-dr-audit.md", "DR Infrastructure: NOT DEPLOYED"),
    ("readiness-scoring-report.md", "Significant Gaps"),
    ("infrastructure-governance-audit.md", "Policy Engine: NOT SELECTED"),
    ("cross-phase-consistency-matrix.md", "تعارضات حرجة: صفر"),
    ("cross-phase-consistency-matrix.md", "Architecture Conflict → Conflict Identification"),
    ("requirements-traceability-matrix.md", "Pending"),
    ("audit-findings-register.md", "بلا Critical"),
    ("remediation-plan.md", "موافقة منفصلة"),
    ("readiness-scoring-report.md", "التقييم مبدئي آلي غير رسمي"),
    ("devops-foundation-readiness-report.md", "READY WITH CONDITIONS"),
    ("devops-foundation-readiness-report.md", "لا يُنشأ هذا الهيكل إلا بعد اعتماد مكان حفظ أدلة التدقيق ضمن المستودع"),
    ("final-engineering-validation-decision.md", "لا يجوز استخدام READY لمجرد اكتمال المستندات"),
    ("final-engineering-validation-decision.md", "Documentation Is Not Implementation."),
]
for i, (f, s) in enumerate(LIT):
    check(f"LIT-{i+1}", s in texts[f])

# --- IDS ×20 ---
check("IDS-1:VAL-001..018", all(f"VAL-{n:03d}" in texts["phase-11-validation-strategy.md"] for n in range(1, 19)))
check("IDS-2:levels-L1..L5", all(k in texts["phase-11-validation-strategy.md"] for k in
      ["Level 1 — Document Verification", "Level 2 — Architecture Verification", "Level 3 — Repository Inspection",
       "Level 4 — Technical Validation", "Level 5 — Evidence-Based Audit"]))
check("IDS-3:workflow×14", all(k in texts["phase-11-validation-strategy.md"] for k in
      ["Audit Scope Approval", "Collect Existing Documentation", "Inspect Repository", "Verify Architecture",
       "Perform Technical Validation", "Collect Evidence", "Identify Findings", "Classify Risks",
       "Prepare Remediation Plan", "Calculate Readiness", "Independent Review", "Final Approval Gate",
       "Implementation Authorization", "Remediation Required and Re-Audit"]))
check("IDS-4:scope×19", all(k in texts["phase-11-validation-strategy.md"] for k in
      ["Repository", "Workstation", "Frontend", "Backend", "Database", "Dependencies", "Configuration",
       "Local Services", "Containers", "Development Workflow", "Testing", "Test Data", "CI/CD", "Infrastructure",
       "Security", "Monitoring", "Resilience", "FinOps", "Governance"]))
check("IDS-5:REP-001..015", all(f"REP-{n:03d}" in texts["repository-audit-report.md"] for n in range(1, 16)))
check("IDS-6:WSA-001..012", all(f"WSA-{n:03d}" in texts["workstation-readiness-report.md"] for n in range(1, 13)))
check("IDS-7:FE-001..018", all(f"FE-{n:03d}" in texts["frontend-readiness-report.md"] for n in range(1, 19)))
check("IDS-8:BE-001..020", all(f"BE-{n:03d}" in texts["backend-readiness-report.md"] for n in range(1, 21)))
check("IDS-9:DDD-boundaries×7", all(k in texts["backend-readiness-report.md"] for k in
      ["Domain Layer لا يعتمد على Django ORM", "Domain Layer لا يعتمد على HTTP", "Application Layer يدير Use Cases",
       "Infrastructure Layer تنفذ تفاصيل التخزين والتكامل", "Presentation Layer تبقى Thin",
       "Repository Interfaces لا تعتمد على تفاصيل قاعدة البيانات", "Domain Events لها حدود ومسؤوليات واضحة"]))
check("IDS-10:DBV-001..012", all(f"DBV-{n:03d}" in texts["database-readiness-report.md"] for n in range(1, 13)))
check("IDS-11:DEP-001..010", all(f"DEP-{n:03d}" in texts["dependency-supply-chain-audit.md"] for n in range(1, 11)))
check("IDS-12:CICD-001..016", all(f"CICD-{n:03d}" in texts["cicd-readiness-report.md"] for n in range(1, 17)))
check("IDS-13:INF-001..015", all(f"INF-{n:03d}" in texts["infrastructure-readiness-report.md"] for n in range(1, 16)))
check("IDS-14:SEC-001..014", all(f"SEC-{n:03d}" in texts["security-readiness-report.md"] for n in range(1, 15)))
check("IDS-15:REC-001..012", all(f"REC-{n:03d}" in texts["business-continuity-dr-audit.md"] for n in range(1, 13)))
check("IDS-16:FINV-001..011", all(f"FINV-{n:03d}" in texts["finops-readiness-report.md"] for n in range(1, 12)))
check("IDS-17:GOVV-001..011", all(f"GOVV-{n:03d}" in texts["infrastructure-governance-audit.md"] for n in range(1, 12)))
check("IDS-18:REQ-001..006-Pending", all(f"REQ-{n:03d}" in texts["requirements-traceability-matrix.md"] for n in range(1, 7)) and texts["requirements-traceability-matrix.md"].count("| Pending |") == 6)
check("IDS-19:severity×5", all(k in texts["audit-findings-register.md"] for k in ["Critical", "High", "Medium", "Low", "Informational"]))
check("IDS-20:scoring-0..5", all(k in texts["readiness-scoring-report.md"] for k in
      ["0 = Not Defined", "1 = Conceptual", "2 = Documented", "3 = Reviewed", "4 = Approved", "5 = Implemented and Verified"]))

# --- Chain ×4 ---
def adr_nums(pattern):
    out = []
    for p in sorted(DEC.glob("ADR-*.md")):
        m = re.match(pattern, p.stem)
        if m:
            out.append(int(m.group(1)))
    return out


chain = adr_nums(r"^ADR-(\d{6})-")
chain1123 = [n for n in chain if 112301 <= n <= 112324]
check("CHAIN-1:count24", len(chain1123) == 24)
check("CHAIN-2:no-shift", chain1123 == list(range(112301, 112325)))
proposed_all = all("PROPOSED" in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for n in chain1123) if chain1123 else False
check("CHAIN-3:PROPOSED", proposed_all)
tmpl_keys = ["السياق (Context)", "بيان المشكلة (Problem Statement)", "محددات القرار (Decision Drivers)",
             "البدائل (Options Considered)", "القرار (Decision) والمسوغة (Rationale)",
             "العواقب الأمنية (Security Consequences)", "العواقب التشغيلية (Operational Consequences)",
             "الحالة (Status) ومالك الاعتماد (Approval Owner)"]
tmpl_all = all(all(k in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for k in tmpl_keys) for n in chain1123) if chain1123 else False
links_all = all("](../audits/" in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for n in chain1123) if chain1123 else False
check("CHAIN-4:template-§25+link", tmpl_all and links_all)

# --- Separation ×4 (النقطة الفارقة الثالثة عشرة) ---
new1123 = [p.stem for p in DEC.glob("ADR-*.md") if re.match(r"^ADR-1123\d{2}-", p.stem)]
old_pentad1123 = [p.stem for p in DEC.glob("ADR-*.md") if re.match(r"^ADR-1123\d-", p.stem)]
old_quad1123 = [p.stem for p in DEC.glob("ADR-*.md") if re.match(r"^ADR-1123-", p.stem)]
check("SEP-1:new1123xx==24", len(new1123) == 24)
check("SEP-2:old-pentad1123x==0", len(old_pentad1123) == 0)
check("SEP-3:old-quad1123==0", len(old_quad1123) == 0)
chain1122 = [n for n in chain if 112201 <= n <= 112224]
check("SEP-4:chain1122-intact24", chain1122 == list(range(112201, 112225)))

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
check("FROZEN-2:audits-flat", not any(p.is_dir() for p in AUD.iterdir()))
check("FROZEN-3:no-tests-audits", not (ROOT / "tests/audits").exists())
check("FROZEN-4:governance-root-4", sorted(p.name for p in (ROOT / "governance").iterdir() if p.is_dir()) == ["compliance", "open-source", "policies", "security"])
check("FROZEN-5:infra-7-dirs", sorted(p.name for p in (ROOT / "infrastructure").iterdir() if p.is_dir()) == ["cache", "database", "docker", "environments", "monitoring", "security", "storage"])
check("FROZEN-6:no-tf", not list(ROOT.glob("**/*.tf")) and not list(ROOT.glob("**/*.tfstate")))
check("FROZEN-7:no-source-keys-certs", no_local_key_material())  # تجاهل ملفات الاعتماديات المولدة أثناء فحص الشهادات
PYTHON = sys.executable  # استخدام مفسر Python الذي شغّل الفاحص بدلاً من مسار Linux ثابت
installed = ""
try:
    installed = subprocess.run([PYTHON, "-m", "pip", "list"], capture_output=True, text=True, timeout=120).stdout.lower()  # قراءة حزم البيئة النشطة
except (OSError, subprocess.SubprocessError):  # متابعة الفحص حتى عند تعذر قراءة قائمة الحزم
    pass
monitoring_tools = ["prometheus", "grafana", "wazuh", "splunk", "sentinel", "opencost"]  # أسماء الأدوات التي يجب ألا تظهر في بيئة التطوير
check("FROZEN-8:no-monitoring-tools", not any(tool in installed for tool in monitoring_tools))  # التحقق من غياب أدوات الرصد غير المعتمدة
check("FROZEN-9:ci-yml-no-secrets-no-audit-tools", not re.search(r"password|secret|token", (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8"), re.I) and not re.search(r"sonarqube|snyk|trivy|anchore", (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8"), re.I))
compose = (ROOT / "infrastructure/docker/docker-compose.yml").read_text(encoding="utf-8")
check("FROZEN-10:compose-unchanged-5-services", all(f"nexus-{n}" in compose for n in ["postgres", "redis", "backend", "celery", "web"]) and "mailpit" not in compose.lower() and "minio" not in compose.lower())
pnpm_lock = (ROOT / "pnpm-lock.yaml").read_text(encoding="utf-8")  # قراءة ملف قفل pnpm الحالي
check("FROZEN-11:pnpm-lock-governed", "lockfileVersion: '9.0'" in pnpm_lock and "eslint-config-next@15.5.29" in pnpm_lock and "'@eslint/eslintrc@3.3.7'" in pnpm_lock)  # التحقق من إصدار القفل والاعتماديات الجديدة
check("FROZEN-12:legacy-docs-preserved", all((ROOT / d).exists() for d in ["docs/resilience", "docs/finops", "docs/security-operations", "docs/security-testing", "docs/security", "docs/governance", "docs/engineering/infrastructure"]))
mig = [m for m in (ROOT / "apps/backend").glob("**/migrations/*.py") if not any(part in {".venv", "venv", "node_modules"} for part in m.parts)]  # استبعاد ترحيلات الاعتماديات والبيئات المولدة
check("FROZEN-13:migrations-0001-only", len([m for m in mig if m.name != "__init__.py"]) == 1 and any(m.name == "0001_initial.py" for m in mig))
check("FROZEN-14:pyproject-backend-only", not (ROOT / "pyproject.toml").exists() and (ROOT / "apps/backend/pyproject.toml").exists())
check("FROZEN-15:audits-25-complete", len(list(AUD.glob("*.md"))) == 25 and all(f"D-{112300+i}" in (AUD / DOCS[i-1]).read_text(encoding="utf-8") for i in range(1, 26)))

# --- LIVE ×3 ---
ruff_executable = shutil.which("ruff")  # العثور على Ruff في البيئة النشطة على Windows أو Linux
ruff_run = (  # تجهيز نتيجة Ruff عند وجود الأداة
    subprocess.run(  # تنفيذ فحص جودة Python
        [ruff_executable, "check", "apps"],  # فحص مجلد التطبيقات
        cwd=ROOT,  # تشغيل الأمر من جذر المستودع
        capture_output=True,  # جمع مخرجات الأداة للتحقق منها
        text=True,  # قراءة المخرجات كنص
        timeout=120,  # منع بقاء الفاحص عالقاً
    )  # إنهاء استدعاء Ruff
    if ruff_executable  # استخدام Ruff عند توفره في PATH
    else None  # تسجيل عدم توفر الأداة دون إسقاط الفاحص
)  # إنهاء إعداد نتيجة Ruff
ruff_is_clean = (  # تجميع شرط نجاح فحص Ruff
    ruff_run is not None  # التأكد من العثور على Ruff
    and ruff_run.returncode == 0  # التأكد من رمز خروج ناجح
    and "All checks passed!" in ruff_run.stdout  # التأكد من رسالة النجاح المتوقعة
)  # إنهاء شرط نجاح Ruff
check("LIVE-1:ruff-apps-clean", ruff_is_clean)  # تسجيل نتيجة Ruff دون تعطيل الفاحص
pytest_run = subprocess.run(  # تشغيل اختبارات الخلفية بمفسر البيئة النشطة
    [PYTHON, "-m", "pytest", "-q", "--tb=no"],  # تحديد pytest والخيارات المختصرة
    cwd=ROOT / "apps/backend",  # تشغيل الاختبارات من مجلد Backend
    capture_output=True,  # جمع المخرجات للتحقق من عدد الاختبارات
    text=True,  # قراءة المخرجات كنص
    timeout=300,  # منع بقاء الفاحص عالقاً
)  # إنهاء استدعاء pytest
pytest_passed = "22 passed" in pytest_run.stdout and "failed" not in pytest_run.stdout  # التأكد من نجاح الاختبارات المتوقعة
check("LIVE-2:pytest-22-passed", pytest_passed)  # تسجيل نتيجة الاختبارات الفعلية
check("LIVE-3:compose-healthchecks", "service_healthy" in compose)

# --- AC ×28 (27 primary + complete) ---
AC = [
    ("phase-11-validation-strategy.md", "AC-01"),
    ("phase-11-validation-strategy.md", "AC-02"),
    ("architecture-verification-report.md", "AC-03"),
    ("repository-audit-report.md", "AC-04"),
    ("workstation-readiness-report.md", "AC-05"),
    ("frontend-readiness-report.md", "AC-06"),
    ("backend-readiness-report.md", "AC-07"),
    ("database-readiness-report.md", "AC-08"),
    ("dependency-supply-chain-audit.md", "AC-09"),
    ("configuration-secrets-audit.md", "AC-10"),
    ("containerization-audit.md", "AC-11"),
    ("testing-readiness-report.md", "AC-12"),
    ("cicd-readiness-report.md", "AC-13"),
    ("infrastructure-readiness-report.md", "AC-14"),
    ("security-readiness-report.md", "AC-15"),
    ("monitoring-operations-audit.md", "AC-16"),
    ("business-continuity-dr-audit.md", "AC-17"),
    ("finops-readiness-report.md", "AC-18"),
    ("infrastructure-governance-audit.md", "AC-19"),
    ("cross-phase-consistency-matrix.md", "AC-20"),
    ("requirements-traceability-matrix.md", "AC-21"),
    ("audit-findings-register.md", "AC-22"),
    ("remediation-plan.md", "AC-23"),
    ("readiness-scoring-report.md", "AC-24"),
    ("readiness-scoring-report.md", "AC-25"),
    ("devops-foundation-readiness-report.md", "AC-26"),
    ("final-engineering-validation-decision.md", "AC-27"),
]
for i, (f, ac) in enumerate(AC):
    check(f"AC-{i+1}:{ac}", ac in texts[f])
check("AC-28:AC-01..27-complete", all(f"AC-{n:02d}" in "\n".join(texts.values()) for n in range(1, 28)))

# --- GATE ×2 (§36 + §35) ---
final = texts["final-engineering-validation-decision.md"]
check("GATE-1:status-table×16", all(f"| {a} | {s} |" in final for a, s in [
    ("Validation Methodology", "PROPOSED"), ("Architecture Verification", "NOT PERFORMED"),
    ("Repository Audit", "NOT PERFORMED"), ("Workstation Audit", "NOT PERFORMED"),
    ("Frontend Audit", "NOT PERFORMED"), ("Backend Audit", "NOT PERFORMED"),
    ("Database Audit", "NOT PERFORMED"), ("Dependency Audit", "NOT PERFORMED"),
    ("Testing Audit", "NOT PERFORMED"), ("CI/CD Audit", "NOT PERFORMED"),
    ("Infrastructure Audit", "NOT PERFORMED"), ("Security Audit", "NOT PERFORMED"),
    ("Resilience Audit", "NOT PERFORMED"), ("FinOps Audit", "NOT PERFORMED"),
    ("Governance Audit", "NOT PERFORMED"), ("Final Readiness Decision", "PENDING")]) and final.count("NOT PERFORMED") == 14)
check("GATE-2:principles×10+not-granted", all(k in final for k in [
    "Documentation Is Not Implementation.", "Architecture Approval Is Not Deployment Approval.",
    "Every Readiness Claim Must Have Evidence.", "Every Critical Finding Must Have an Owner.",
    "Every Architecture Conflict Must Be Resolved or Formally Accepted.", "Every Security Gate Must Be Verified.",
    "Every Recovery Strategy Must Be Tested Before It Is Claimed as Operational.",
    "Every Infrastructure Change Must Be Authorized.", "Readiness Scores Must Not Hide Critical Risks.",
    "Implementation Must Start Only After Explicit Approval.",
    "READY WITH CONDITIONS", "NOT READY", "BLOCKED", "AUDIT INCOMPLETE",
    "Phase 11 Implementation Authorization: NOT GRANTED", "Completion Status: NOT VERIFIED",
    "Phase 11.1.23 Status: PROPOSED — PENDING APPROVAL"]))

# --- Registry ×3 ---
reg = REGP.read_text(encoding="utf-8")
check("REG-1:C-54", reg.count("| C-54 |") == 1)
check("REG-2:D-68", reg.count("| D-68 |") == 1)
check("REG-3:phase-11.1.23", "11.1.23" in reg)

# --- Prior links ×1 ---
check("LEGVAL-1:links-prior-VR+resilience", "../validation/phase-11.1.22-validation-report.md" in texts["phase-11-validation-strategy.md"] and "../resilience/business-continuity-architecture.md" in texts["business-continuity-dr-audit.md"])

# --- VR/CR ×2 ---
vr = ROOT / "docs/validation/phase-11.1.23-validation-report.md"
cr = ROOT / "docs/reports/phase-11.1.23-completion-report.md"
vrt = vr.read_text(encoding="utf-8") if vr.exists() else ""
crt = cr.read_text(encoding="utf-8") if cr.exists() else ""
check("VR-1", vr.exists() and "160" in vrt and "EXIT 0" in vrt)
check("CR-1", cr.exists() and "PHASE 11.1.23 — DOCUMENTATION COMPLETE" in crt and "Implementation Authorization: NOT GRANTED" in crt and "Completion Status: NOT VERIFIED" in crt)

# --- README/CHANGELOG ×2 ---
readme = (ROOT / "README.md").read_text(encoding="utf-8")
check("README-1",  # التحقق من ظهور المرحلة الحالية وتسلسل المرحلتين السابقتين في README
    "PHASE 11.1.22" in readme  # بقاء توثيق المرحلة 11.1.22
    and "PHASE 11.1.23" in readme  # بقاء توثيق المرحلة 11.1.23
    and "PHASE 11.2" in readme  # توثيق بدء المرحلة الحالية 11.2
)  # إنهاء تحقق تسلسل المراحل
chlog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
i23 = chlog.find("المرحلة الفرعية 11.1.23")
i22 = chlog.find("المرحلة الفرعية 11.1.22")
i21 = chlog.find("المرحلة الفرعية 11.1.21")
i20 = chlog.find("المرحلة الفرعية 11.1.20")
i19 = chlog.find("المرحلة الفرعية 11.1.19")
i18 = chlog.find("المرحلة الفرعية 11.1.18")
i17 = chlog.find("المرحلة الفرعية 11.1.17")
i16 = chlog.find("المرحلة الفرعية 11.1.16")
check("CHANGELOG-1", 0 < i16 and (i17 != -1 and i17 < i16) and (i18 != -1 and i18 < i17) and (i19 != -1 and i19 < i18) and (i20 != -1 and i20 < i19) and (i21 != -1 and i21 < i20) and (i22 != -1 and i22 < i21) and (i23 != -1 and i23 < i22))

total = 160
print(f"phase-11.1.23: {ok}/{total} checks passed")
if fails:
    for f in fails:
        print(f"  FAIL: {f}")
    sys.exit(1)
sys.exit(0)
