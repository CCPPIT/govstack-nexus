#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Phase 11.1.20 validator — Business Continuity, Disaster Recovery, Backup Architecture & Operational Resilience Engineering (156 checks)."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "docs/resilience"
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
    "business-continuity-architecture.md", "business-impact-analysis-specification.md", "critical-business-services-catalog.md",
    "service-dependency-matrix.md", "rto-rpo-requirements-matrix.md", "business-continuity-plan-template.md",
    "disaster-recovery-architecture.md", "disaster-scenario-catalog.md", "disaster-recovery-plan-resilience.md",
    "backup-architecture.md", "backup-policy.md", "backup-retention-matrix.md",
    "postgresql-recovery-specification.md", "object-storage-recovery-specification.md", "application-recovery-specification.md",
    "high-availability-architecture.md", "failover-failback-procedures.md", "dr-environment-isolation-specification.md",
    "recovery-integrity-requirements.md", "recovery-testing-strategy.md", "disaster-recovery-exercise-plan.md",
    "ransomware-recovery-plan.md", "data-sovereignty-assessment.md", "resilience-adr-register.md",
    "resilience-risk-register.md", "recovery-validation-report-template.md",
]
SECTIONS = ["## الغرض", "## النطاق", "## التفاصيل التقنية", "## الاعتماديات", "## معايير القبول", "## المراجع"]

# --- DOC ×26 ---
for i, name in enumerate(DOCS):
    p = RES / name
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    check(f"DOC-{i+1}:{name}", p.exists()
          and f"MVB-PH11.1.20-D-{112001+i}" in t
          and "Proposed — Pending Approval" in t
          and all(s in t for s in SECTIONS))

# --- LIT ×40 ---
LIT = [
    ("business-continuity-architecture.md", "يجب ألا تعتمد المنصة على افتراض أن الخوادم أو قواعد البيانات أو مزودي الخدمات سيعملون دون انقطاع"),
    ("business-impact-analysis-specification.md", "ليست كل الوظائف متساوية في الأولوية؛ يجب تحديد أهمية كل وظيفة من خلال Business Impact Analysis"),
    ("critical-business-services-catalog.md", "هذا تصنيف أولي مقترح، ويجب التحقق منه مع أصحاب الأعمال والجهات الحكومية"),
    ("rto-rpo-requirements-matrix.md", "هذه أهداف تصميمية توضيحية وليست SLA معتمدة"),
    ("rto-rpo-requirements-matrix.md", "القيم النهائية تحتاج إلى BIA وتحليل التكلفة والقدرات التقنية"),
    ("business-continuity-architecture.md", "لا ينبغي تشغيل أي وضع بديل دون تحديد أثره على الاتساق والصلاحيات والبيانات"),
    ("disaster-recovery-architecture.md", "Disaster Recovery جزء من Business Continuity، وليس بديلاً عنها"),
    ("disaster-recovery-architecture.md", "لا يُنصح باعتماد Active-Active أو Multi-Region من البداية دون مبرر تشغيلي ومالي واضح"),
    ("backup-architecture.md", "يجب التعامل مع الأسرار ومفاتيح التشفير بطريقة مستقلة وآمنة، وعدم وضعها في نسخ احتياطية عادية غير محمية"),
    ("postgresql-recovery-specification.md", "يجب اختبار هذه الآلية عملياً قبل اعتبارها وسيلة تعافٍ معتمدة"),
    ("backup-policy.md", "هذه قاعدة تصميمية وليست ضماناً مطلقاً للحماية"),
    ("postgresql-recovery-specification.md", "منع استعادة النسخ فوق قاعدة الإنتاج دون موافقة"),
    ("object-storage-recovery-specification.md", "حتى لا تتم استعادة قاعدة البيانات دون الملفات المرتبطة بها أو العكس"),
    ("application-recovery-specification.md", "يجب ألا تكون استعادة التطبيق معتمدة على جهاز مطور واحد أو ملفات غير موثقة"),
    ("high-availability-architecture.md", "HA لا يغني عن Backup، لأن الأخطاء أو عمليات الحذف قد تنتقل عبر أنظمة النسخ المتماثل"),
    ("dr-environment-isolation-specification.md", "اختيار المنطقة أو المزود يجب أن يراعي سيادة البيانات الحكومية والقوانين المحلية"),
    ("recovery-integrity-requirements.md", "يجب تصميم آلية Reconciliation لمعالجة هذه الحالات"),
    ("business-continuity-architecture.md", "لا ينبغي السماح بتجاوز ضوابط الهوية أو الأمن كحل مؤقت عند تعطل مزود خارجي"),
    ("business-continuity-architecture.md", "يجب تحديد الحدود التي تمنع وضع النظام في حالة تؤثر على سلامة البيانات أو أمنها"),
    ("recovery-testing-strategy.md", "لا يمكن اعتبار خطة التعافي فعالة لمجرد كتابتها"),
    ("backup-policy.md", "يجب ألا تعمل النسخ الاحتياطية دون مراقبة"),
    ("backup-policy.md", "فصل مسؤوليات النسخ عن الحذف"),
    ("ransomware-recovery-plan.md", "يجب التنسيق بين خطة التعافي وخطة Incident Response الواردة في Phase 11.1.19"),
    ("data-sovereignty-assessment.md", "الاستناد إلى هذه المراجع لا يعني الحصول على شهادة أو تحقيق امتثال رسمي"),
    ("backup-architecture.md", "يجب تقييم كل تقنية وفق توافقها مع البيئة الفعلية قبل اعتمادها"),
    ("resilience-adr-register.md", "الهيكل التالي تنظيمي مقترح فقط"),
    ("recovery-validation-report-template.md", "Backup without Restore Testing is not proven Recovery"),
    ("recovery-validation-report-template.md", "RTO and RPO must be business-driven, not arbitrarily selected"),
    ("recovery-validation-report-template.md", "Every Recovery Action must be authorized and auditable"),
    ("recovery-validation-report-template.md", "Business Continuity Architecture: PROPOSED"),
    ("recovery-validation-report-template.md", "Disaster Recovery Architecture: PROPOSED"),
    ("recovery-validation-report-template.md", "Backup Architecture: PROPOSED"),
    ("recovery-validation-report-template.md", "RTO/RPO: PENDING BUSINESS APPROVAL"),
    ("recovery-validation-report-template.md", "DR Infrastructure: NOT DEPLOYED"),
    ("recovery-validation-report-template.md", "Recovery Testing: NOT PERFORMED"),
    ("recovery-validation-report-template.md", "Final Approval: PENDING"),
    ("recovery-validation-report-template.md", "Completion Status: NOT APPROVED"),
    ("rto-rpo-requirements-matrix.md", "وفقاً لقدرات الحل المعتمد"),
    ("failover-failback-procedures.md", "يجب ألا يحدث تلقائياً دون التحقق من"),
    ("disaster-recovery-architecture.md", "البدء بتصميم Backup and Restore مع تقييم Pilot Light للأنظمة الحيوية"),
]
for i, (f, s) in enumerate(LIT):
    t = (RES / f).read_text(encoding="utf-8")
    check(f"LIT-{i+1}", s in t)

# --- ID sets ×12 + Gates ×1 + Principles ×1 ---
arch = (RES / "business-continuity-architecture.md").read_text(encoding="utf-8")
check("IDS-1:BCR-001..014", all(f"BCR-{n:03d}" in arch for n in range(1, 15)))
check("IDS-2:DR-001..015", all(f"DR-{n:03d}" in (RES / "disaster-scenario-catalog.md").read_text(encoding="utf-8") for n in range(1, 16)))
check("IDS-3:DR-models×5", all(m in (RES / "disaster-recovery-architecture.md").read_text(encoding="utf-8") for m in ["Backup and Restore (Low)", "Pilot Light (Medium)", "Warm Standby (High)", "Hot Standby (Very High)", "Active-Active (Very High)"]))
check("IDS-4:Tier0..4×2", all(f"Tier {n}" in (RES / "rto-rpo-requirements-matrix.md").read_text(encoding="utf-8") for n in range(0, 5)))
check("IDS-5:32110", all(k in (RES / "backup-policy.md").read_text(encoding="utf-8") for k in ["3 Copies", "2 Media Types", "1 Offsite Copy", "1 Offline or Immutable Copy", "0 Backup Errors"]))
check("IDS-6:PG-tools×6", all(k in (RES / "postgresql-recovery-specification.md").read_text(encoding="utf-8") for k in ["pg_dump", "pg_dumpall", "pg_restore", "pg_basebackup", "WAL Archiving", "pg_verifybackup"]))
check("IDS-7:HA×9", all(k in (RES / "high-availability-architecture.md").read_text(encoding="utf-8") for k in ["Frontend", "Backend API", "Database", "Object Storage", "Load Balancer", "Cache", "Message Broker", "DNS", "Identity Provider"]))
check("IDS-8:failover-states×8", all(k in (RES / "failover-failback-procedures.md").read_text(encoding="utf-8") for k in ["PRIMARY_ACTIVE", "FAILURE_DETECTED", "RECOVERY_ASSESSMENT", "FAILOVER_APPROVED", "SECONDARY_ACTIVE", "PRIMARY_RESTORED", "DATA_RECONCILIATION", "FAILBACK_APPROVED"]))
check("IDS-9:test-types×9+levels×5", all(k in (RES / "recovery-testing-strategy.md").read_text(encoding="utf-8") for k in ["Backup Verification", "Restore Test", "Database PITR Test", "File Recovery Test", "Failover Test", "Failback Test", "DR Simulation", "Tabletop Exercise", "Full DR Exercise", "Level 1", "Level 2", "Level 3", "Level 4", "Level 5"]))
check("IDS-10:evidence×14", all(k in (RES / "recovery-testing-strategy.md").read_text(encoding="utf-8") for k in ["Test ID", "Scenario", "Environment", "Test Date", "Test Owner", "Backup Reference", "Recovery Start Time", "Recovery Completion Time", "Data Validation Result", "RTO Result", "RPO Result", "Issues", "Corrective Actions", "Approval"]))
check("IDS-11:frameworks×6", all(k in (RES / "data-sovereignty-assessment.md").read_text(encoding="utf-8") for k in ["ISO 22301", "ISO/IEC 27001", "ISO/IEC 27031", "NIST Cybersecurity Framework", "NIST SP 800-34", "NIST SP 800-53"]))
check("IDS-12:R-112001..112012", all(f"R-112{n:03d}" in (RES / "resilience-risk-register.md").read_text(encoding="utf-8") for n in range(1, 13)))
check("GATES-1:§32×8", all(g in (RES / "recovery-validation-report-template.md").read_text(encoding="utf-8") for g in [
    "Gate 1 Business Impact Approval", "Gate 2 RTO/RPO Approval", "Gate 3 Backup Architecture Review",
    "Gate 4 Disaster Recovery Architecture Review", "Gate 5 Data Sovereignty Review", "Gate 6 Recovery Procedure Review",
    "Gate 7 Recovery Testing Approval", "Gate 8 Final Resilience Approval"]))
check("PRINC-1:§33×10", all(p in (RES / "recovery-validation-report-template.md").read_text(encoding="utf-8") for p in [
    "Backup without Restore Testing is not proven Recovery", "High Availability does not replace Disaster Recovery",
    "Replication does not replace Backup", "Recovery must preserve Data Integrity", "Recovery Credentials must be protected independently",
    "Recovery Procedures must be documented and tested", "Government Data Sovereignty must be considered",
    "RTO and RPO must be business-driven, not arbitrarily selected", "Every Recovery Action must be authorized and auditable",
    "Operational Resilience must be continuously improved"]))

# --- Chain ×4 ---
def adr_nums(pattern):
    out = []
    for p in sorted(DEC.glob("ADR-*.md")):
        m = re.match(pattern, p.stem)
        if m:
            out.append(int(m.group(1)))
    return out

chain = adr_nums(r"^ADR-(\d{6})-")
chain1120 = [n for n in chain if 112001 <= n <= 112024]
check("CHAIN-1:count24", len(chain1120) == 24)
check("CHAIN-2:no-shift", chain1120 == list(range(112001, 112025)))
proposed_all = all("PROPOSED" in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for n in chain1120) if chain1120 else False
check("CHAIN-3:PROPOSED", proposed_all)
tmpl_keys = ["السياق (Context)", "بيان المشكلة (Problem Statement)", "محددات القرار (Decision Drivers)",
             "البدائل (Options Considered)", "القرار (Decision) والمسوغة (Rationale)",
             "العواقب الأمنية (Security Consequences)", "العواقب التشغيلية (Operational Consequences)",
             "الحالة (Status) ومالك الاعتماد (Approval Owner)"]
tmpl_all = all(all(k in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for k in tmpl_keys) for n in chain1120) if chain1120 else False
links_all = all("](../resilience/" in (DEC / next(DEC.glob(f"ADR-{n}-*.md")).name).read_text(encoding="utf-8") for n in chain1120) if chain1120 else False
check("CHAIN-4:template-§27+link", tmpl_all and links_all)

# --- Separation ×4 (النقطة الفارقة العاشرة) ---
new1120 = [p.stem for p in DEC.glob("ADR-*.md") if re.match(r"^ADR-1120\d{2}-", p.stem)]
old_pentad = [p.stem for p in DEC.glob("ADR-*.md") if re.match(r"^ADR-1120\d-", p.stem)]
old_quad = [p.stem for p in DEC.glob("ADR-*.md") if re.match(r"^ADR-1120-", p.stem)]
check("SEP-1:new1120xx==24", len(new1120) == 24)
check("SEP-2:old-pentad1120x==10", len(old_pentad) == 10)
check("SEP-3:old-quad1120==1", len(old_quad) == 1 and "developer-documentation" in old_quad[0])
chain1119 = [n for n in chain if 111901 <= n <= 111922]
check("SEP-4:chain1119-intact22", chain1119 == list(range(111901, 111923)))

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

# --- FROZEN ×15 (§31) ---
check("FROZEN-1:workflows==ci.yml", [p.name for p in (ROOT / ".github/workflows").glob("*")] == ["ci.yml"])
check("FROZEN-2:no-root-resilience", not (ROOT / "resilience").exists())
check("FROZEN-3:tests-security-legacy-unchanged", sorted(p.name for p in (ROOT / "tests/security").glob("*")) == ["README.md"])
check("FROZEN-4:no-resilience-workflow", not (ROOT / ".github/workflows/resilience").exists())
check("FROZEN-5:docs-security-flat", not any(p.is_dir() for p in SEC.iterdir()))
check("FROZEN-6:docs-security-testing-flat", not any(p.is_dir() for p in (ROOT / "docs/security-testing").iterdir()))
check("FROZEN-7:docs-security-operations-flat", not any(p.is_dir() for p in (ROOT / "docs/security-operations").iterdir()))
check("FROZEN-8:docs-resilience-flat", not any(p.is_dir() for p in RES.iterdir()))
check("FROZEN-9:governance-legacy-unchanged", sorted(p.name for p in (ROOT / "governance").iterdir() if p.is_dir()) == ["compliance", "open-source", "policies", "security"])
check("FROZEN-10:infra-7-dirs", sorted(p.name for p in (ROOT / "infrastructure").iterdir() if p.is_dir()) == ["cache", "database", "docker", "environments", "monitoring", "security", "storage"])
check("FROZEN-11:no-tf", not list(ROOT.glob("**/*.tf")) and not list(ROOT.glob("**/*.tfstate")))
check("FROZEN-12:no-keys-certs", not list(ROOT.glob("**/*.pem")) and not list(ROOT.glob("**/*.key")) and not list(ROOT.glob("**/*.p12")))
VENV_PIP = "/tmp/nexus-venv/bin/pip"
installed = ""
try:
    installed = subprocess.run([VENV_PIP, "list"], capture_output=True, text=True, timeout=120).stdout.lower()
except Exception:
    pass
check("FROZEN-13:no-recovery-tools", not any(x in installed for x in ["pgbackrest", "barman", "wal-g", "prometheus", "grafana"]))
check("FROZEN-14:ci-yml-no-recovery-tools", not re.search(r"pgbackrest|barman|wal-archiv|backup|replication|failover", (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8"), re.I))
check("FROZEN-15:prior-resilience-preserved", (ROOT / "docs/engineering/infrastructure/backup-recovery-strategy.md").exists() and (ROOT / "docs/engineering/infrastructure/disaster-recovery-plan.md").exists() and (ROOT / "docs/engineering/infrastructure/scalability-availability-assessment.md").exists())

# --- LIVE ×3 ---
ruff_run = subprocess.run(["/tmp/nexus-venv/bin/ruff", "check", "apps"], cwd=ROOT, capture_output=True, text=True, timeout=120)
check("LIVE-1:ruff-apps-clean", ruff_run.returncode == 0 and "All checks passed!" in ruff_run.stdout)
pytest_run = subprocess.run(["/tmp/nexus-venv/bin/python", "-m", "pytest", "-q", "--tb=no"], cwd=ROOT / "apps/backend", capture_output=True, text=True, timeout=300)
check("LIVE-2:pytest-22-passed", "22 passed" in pytest_run.stdout and "failed" not in pytest_run.stdout)
compose = (ROOT / "infrastructure/docker/docker-compose.yml").read_text(encoding="utf-8")
check("LIVE-3:compose-5-services", all(f"nexus-{n}" in compose for n in ["postgres", "redis", "backend", "celery", "web"]))

# --- AC ×30 (26 primary + 4 doubles) ---
AC = [
    ("business-continuity-architecture.md", "AC-01"),
    ("business-impact-analysis-specification.md", "AC-03"),
    ("critical-business-services-catalog.md", "AC-02"),
    ("service-dependency-matrix.md", "AC-04"),
    ("rto-rpo-requirements-matrix.md", "AC-05"),
    ("business-continuity-plan-template.md", "AC-26"),
    ("disaster-recovery-architecture.md", "AC-07"),
    ("disaster-scenario-catalog.md", "AC-08"),
    ("disaster-recovery-plan-resilience.md", "AC-07"),
    ("backup-architecture.md", "AC-09"),
    ("backup-policy.md", "AC-12"),
    ("backup-retention-matrix.md", "AC-11"),
    ("postgresql-recovery-specification.md", "AC-13"),
    ("object-storage-recovery-specification.md", "AC-14"),
    ("application-recovery-specification.md", "AC-15"),
    ("high-availability-architecture.md", "AC-16"),
    ("failover-failback-procedures.md", "AC-17"),
    ("dr-environment-isolation-specification.md", "AC-18"),
    ("recovery-integrity-requirements.md", "AC-19"),
    ("recovery-testing-strategy.md", "AC-20"),
    ("disaster-recovery-exercise-plan.md", "AC-21"),
    ("ransomware-recovery-plan.md", "AC-22"),
    ("data-sovereignty-assessment.md", "AC-23"),
    ("resilience-adr-register.md", "AC-24"),
    ("resilience-risk-register.md", "AC-25"),
    ("recovery-validation-report-template.md", "AC-26"),
]
for i, (f, ac) in enumerate(AC):
    check(f"AC-{i+1}:{ac}", ac in (RES / f).read_text(encoding="utf-8"))
check("AC-27:AC-06-rto-rpo", "AC-06" in (RES / "rto-rpo-requirements-matrix.md").read_text(encoding="utf-8"))
check("AC-28:AC-10-backup-arch", "AC-10" in (RES / "backup-architecture.md").read_text(encoding="utf-8"))
check("AC-29:AC-26-recovery-template", "AC-26" in (RES / "recovery-validation-report-template.md").read_text(encoding="utf-8"))
check("AC-30:AC-01..26-complete", all(f"AC-{n:02d}" in "\n".join(p.read_text(encoding="utf-8") for p in RES.glob("*.md")) for n in range(1, 27)))

# --- Registry ×3 ---
reg = (ROOT / "docs/architecture/repository/repository-decisions.md").read_text(encoding="utf-8")
check("REG-1:C-51", reg.count("C-51") == 1)
check("REG-2:D-65", reg.count("D-65") == 1)
check("REG-3:phase-11.1.20", "11.1.20 استمرارية الأعمال والتعافي" in reg)

# --- Prior strategy links ×1 ---
check("LEGVAL-1:links-prior-D-111614+111615", "../engineering/infrastructure/disaster-recovery-plan.md" in (RES / "business-continuity-architecture.md").read_text(encoding="utf-8") and "../engineering/infrastructure/backup-recovery-strategy.md" in (RES / "backup-architecture.md").read_text(encoding="utf-8"))

# --- VR/CR ×2 ---
vr = ROOT / "docs/validation/phase-11.1.20-validation-report.md"
cr = ROOT / "docs/reports/phase-11.1.20-completion-report.md"
vrt = vr.read_text(encoding="utf-8") if vr.exists() else ""
crt = cr.read_text(encoding="utf-8") if cr.exists() else ""
check("VR-1", vr.exists() and "156" in vrt and "EXIT 0" in vrt)
check("CR-1", cr.exists() and "PHASE 11.1.20 — DOCUMENTATION COMPLETE" in crt and "RTO/RPO: PENDING BUSINESS APPROVAL" in crt)

# --- README/CHANGELOG ×2 ---
readme = (ROOT / "README.md").read_text(encoding="utf-8")
check("README-1", "PHASE 11.1.19 — Security Operations, Monitoring, Incident Detection & Response Engineering" in readme and "11.1.20" in readme and "11.1.21" in readme)
chlog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
i20 = chlog.find("المرحلة الفرعية 11.1.20")
i19 = chlog.find("المرحلة الفرعية 11.1.19")
i18 = chlog.find("المرحلة الفرعية 11.1.18")
i17 = chlog.find("المرحلة الفرعية 11.1.17")
i16 = chlog.find("المرحلة الفرعية 11.1.16")
check("CHANGELOG-1", 0 < i16 and (i17 != -1 and i17 < i16) and (i18 != -1 and i18 < i17) and (i19 != -1 and i19 < i18) and (i20 != -1 and i20 < i19))

# --- الحالة الختامية ×2 ---
tmpl = (RES / "recovery-validation-report-template.md").read_text(encoding="utf-8")
check("GATE-1:statuses", all(s in tmpl for s in ["Business Continuity Architecture: PROPOSED", "Disaster Recovery Architecture: PROPOSED", "Backup Architecture: PROPOSED", "RTO/RPO: PENDING BUSINESS APPROVAL", "DR Infrastructure: NOT DEPLOYED", "Recovery Testing: NOT PERFORMED", "Final Approval: PENDING", "Completion Status: NOT APPROVED"]))
check("GATE-2:final-principles", "Backup without Restore Testing is not proven Recovery" in tmpl and "Every Recovery Action must be authorized and auditable" in tmpl and "Operational Resilience must be continuously improved" in tmpl)

total = 156
print(f"phase-11.1.20: {ok}/{total} checks passed")
if fails:
    for f in fails:
        print(f"  FAIL: {f}")
    sys.exit(1)
sys.exit(0)
