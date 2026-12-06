#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة الفرعية 11.1.10 — Dependency Management & Supply Chain
GOVSTACK NEXUS — MVB-PH11.1.10 (DEP-001..018 + ADR-11211..11225)
الاستخدام: python scripts/validation/validate-phase-11.1.10.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §26 + معايير القبول 17
============================================================================
"""
import subprocess  # تشغيل فاحص 11.1.9 والطبقات وpytest فعلياً
import sys  # رمز الخروج
from pathlib import Path  # المسارات
import re  # استخراج معرفات ADR من الوثائق

ROOT = Path(__file__).resolve().parents[2]  # جذر المستودع

REQUIRED_METADATA = [  # الترويسة الإلزامية (نمط المراحل الموحدة)
    "| **عنوان الوثيقة** |",  # العنوان
    "| **معرف الوثيقة** |",  # المعرف
    "| **الإصدار / الحالة** |",  # الإصدار والحالة
    "| **المالك** |",  # المالك
    "| **تاريخ الإنشاء / آخر تحديث** |",  # التواريخ
    "| **المرحلة** |",  # المرحلة
]
REQUIRED_SECTIONS = ["## الغرض", "## النطاق", "## التفاصيل التقنية", "## الاعتماديات", "## معايير القبول", "## المراجع"]  # الأقسام الست
PENDING = "Proposed — Pending Approval (بوابة §27)"  # حالة كل مخرجات المرحلة

DEP_DOCS = [  # وثائق 11.1.10 الثمانية عشر: (المسار، المعرف، كلمات اتساق)
    ("docs/engineering/development-environment/dependencies/dependency-management-architecture.md", "MVB-PH11.1.10-DEP-001", ["Every Dependency Must Be Justified, Versioned, Auditable, and Security-Assessed", "Transitive", "Peer Dependency", "Build Tool", "pnpmpn" if False else "pnpm-lock.yaml", "Supply Chain Audit", "SBOM", "لا تختفي مسؤولية المراجعة والتوثيق", "Dependency Installation: NOT AUTHORIZED"]),
    ("docs/engineering/development-environment/dependencies/javascript-dependency-strategy.md", "MVB-PH11.1.10-DEP-002", ["هذا الهيكل مقترح، ويخضع لمراجعة Repository الفعلي", "هذه أمثلة أولية وليست قائمة اعتماديات نهائية", "يجب تجنب وضع جميع المكتبات في Root", "pnpm@9.15.9", "frozen-lockfile", "prefer-frozen-lockfile=true", "Exact Pinning", "Lockfile Resolution"]),
    ("docs/engineering/development-environment/dependencies/python-dependency-strategy.md", "MVB-PH11.1.10-DEP-003", ["لا يتم اعتماد أداة نهائية قبل تقييم توافقها مع Python Runtime وDjango وWindows Workflow", "هذه البنية توضيحية", "عدم الجمع بين عدة أنظمة Locking دون سبب", "pip-tools", "Reproducible Installation", "فجوة", "Django>=5.1,<5.3"]),
    ("docs/engineering/development-environment/dependencies/package-manager-evaluation.md", "MVB-PH11.1.10-DEP-004", ["Poetry", "uv", "Candidate", "لا يتم اعتماد أداة نهائية قبل تقييم توافقها", "معلق بالبوابة", "أسلوب locking واحد", "REP-005"]),
    ("docs/engineering/development-environment/dependencies/dependency-versioning-policy.md", "MVB-PH11.1.10-DEP-005", ["MAJOR", "MINOR", "PATCH", "عدم افتراض أن كل الحزم تلتزم بـ Semantic Versioning بصورة مثالية", "لا تُحدد أرقام إصدارات نهائية قبل تنفيذ Compatibility Audit", "Controlled Updates", "Priority Review", "Node >=20.11.0"]),
    ("docs/engineering/development-environment/dependencies/lockfile-governance-policy.md", "MVB-PH11.1.10-DEP-006", ["pnpm → pnpm-lock.yaml", "Depends on Selected Tool", "2946 سطراً", "pnpm install --frozen-lockfile", "قدر الإمكان عبر Workstations وCI", "Consistent Environment", "Lockfile Changes: NOT AUTHORIZED"]),
    ("docs/engineering/development-environment/dependencies/dependency-approval-checklist.md", "MVB-PH11.1.10-DEP-007", ["لا ينبغي إضافة مكتبة جديدة دون تقييم", "Business Need", "Lock-in", "Security Specialist Review", "Architecture and Data Privacy Review", "Platform and Supply Chain Review", "Approval Status", "Last Reviewed"]),
    ("docs/engineering/development-environment/dependencies/supply-chain-security-strategy.md", "MVB-PH11.1.10-DEP-008", ["Typosquatting", "Dependency Confusion", "Malicious Package", "Account Compromise", "Compromised Release", "Build Tampering", "Registry Risk", "Security Scanning Setup: NOT AUTHORIZED"]),
    ("docs/engineering/development-environment/dependencies/vulnerability-scanning-strategy.md", "MVB-PH11.1.10-DEP-009", ["OSV Scanner", "GitHub Dependabot", "npm Audit", "pip-audit", "Trivy", "Snyk", "Renovate", "هذه أدوات مرشحة للتقييم، ولا يعني ذكرها اعتمادها جميعاً", "وليس رقم CVSS وحده", "Risk Assessment Required"]),
    ("docs/engineering/development-environment/dependencies/license-compliance-policy.md", "MVB-PH11.1.10-DEP-010", ["MIT", "Apache-2.0", "ISC", "MPL-2.0", "LGPL", "AGPL", "هذا وصف عام وليس حكماً قانونياً", "لا يجوز رفض مكتبة تلقائياً بناءً على اسم الترخيص دون تحليل شروطه وسياق الاستخدام والتوزيع", "Prohibited Licenses"]),
    ("docs/engineering/development-environment/dependencies/sbom-generation-specification.md", "MVB-PH11.1.10-DEP-011", ["Software Bill of Materials", "SPDX", "CycloneDX", "يمكن تقييم المعيارين واختيار ما يناسب متطلبات المشروع", "Package Integrity Information", "Combined Software Inventory"]),
    ("docs/engineering/development-environment/dependencies/dependency-update-policy.md", "MVB-PH11.1.10-DEP-012", ["يجب ألا تحدث تحديثات المكتبات بصورة عشوائية", "Deprecated Package", "Abandoned Package", "Update Lockfile", "Merge Approval", "Rollback Strategy", "عدم تجاهل الحزم المتوقفة"]),
    ("docs/engineering/development-environment/dependencies/dependency-health-assessment.md", "MVB-PH11.1.10-DEP-013", ["Maintenance Activity", "Security Advisories", "Deprecation Status", "لا يكفي عدد النجوم أو Downloads للحكم على موثوقية المكتبة", "Critical Dependency", "أثر تعطل المكتبة على وظائف المنصة"]),
    ("docs/engineering/development-environment/dependencies/internal-package-governance.md", "MVB-PH11.1.10-DEP-014", ["تجنب Circular Dependencies", "يجب أن يكون اتجاه الاعتماد واضحاً", "أن تتجنب الحزم المشتركة الاعتماد على تطبيقات أعلى منها في البنية", "لا يُعتمد Private Registry إلا إذا ظهرت حاجة فعلية", "عدم تخزين Registry Tokens في Git", "@nexus", "Package Provenance"]),
    ("docs/engineering/development-environment/dependencies/ci-dependency-quality-gates.md", "MVB-PH11.1.10-DEP-015", ["PASS WITH WARNINGS", "BLOCKED", "FAILED", "يجب أن تكون قواعد الحظر واضحة ومتناسبة مع مستوى الخطر", "pnpm install --frozen-lockfile", "عدم تسريب Registry Credentials", "SBOM Generation"]),
    ("docs/engineering/development-environment/dependencies/dependency-inventory-specification.md", "MVB-PH11.1.10-DEP-016", ["Package Name", "Source Registry", "Security Status", "Last Reviewed", "هذه قائمة توضيحية مبنية على Stack المشروع المقترح وليست جرداً لاعتماديات موجودة فعلياً", "Release Manager", "لا تختفي مسؤولية المراجعة والتوثيق"]),
    ("docs/engineering/development-environment/dependencies/dependency-governance-adr-register.md", "MVB-PH11.1.10-DEP-017", ["إزاحة +10", "11201..11215", "11211..11225", "PROPOSED ×15", "ADR-11225-supply-chain-security-controls", "بلا دمج ولا إعادة ترقيم"]),
    ("docs/engineering/development-environment/dependencies/dependency-readiness-report.md", "MVB-PH11.1.10-DEP-018", ["Dependency Installation: NOT AUTHORIZED", "Lockfile Changes: NOT AUTHORIZED", "Security Scanning Setup: NOT AUTHORIZED", "بوابة §27", "11.1.11 — Code Quality", "لا تعتبر أي أداة مثبتة أو أي فحص أمني ناجحاً بمجرد إدراجه في هذه الوثيقة", "Supply Chain Compromise", "Dependency Confusion"]),
]

ADR_STATUS = {n: "PROPOSED" for n in range(11211, 11226)}  # حالة §22 الحرفية (PROPOSED ×15 — بإزاحة +10 عن معرفات §22 المعلنة)

ADR_MAPPING = {  # خريطة القرار → الوثيقة التفصيلية (بالأسماء الفعلية)
    11211: "javascript-dependency-strategy.md", 11212: "package-manager-evaluation.md", 11213: "javascript-dependency-strategy.md", 11214: "lockfile-governance-policy.md", 11215: "dependency-versioning-policy.md",
    11216: "lockfile-governance-policy.md", 11217: "dependency-approval-checklist.md", 11218: "internal-package-governance.md", 11219: "vulnerability-scanning-strategy.md", 11220: "license-compliance-policy.md",
    11221: "sbom-generation-specification.md", 11222: "dependency-update-policy.md", 11223: "internal-package-governance.md", 11224: "ci-dependency-quality-gates.md", 11225: "supply-chain-security-strategy.md",
}

ADR_SECTIONS = [  # أقسام السلسلة الأحد عشر (الثلاثية-الأثرية كما في المراحل الموحدة)
    "## السياق",  # Context
    "## بيان المشكلة",  # Problem
    "## محددات القرار",  # Decision Drivers
    "## البدائل",  # Options
    "## القرار المقترح",  # Decision
    "## العواقب",  # Consequences
    "## المخاطر",  # Risks
    "## الأثر الأمني",  # Security Impact
    "## الأثر التشغيلي",  # Operational Impact
    "## الأثر على الاختبار",  # Testing Impact
    "## حالة الاعتماد",  # Approval Status
]

PASSED: list[str] = []  # الناجحة
FAILED: list[str] = []  # الفاشلة

def check(name: str, ok: bool, detail: str = "") -> None:  # تسجيل فحص
    """إضافة للقائمة وطباعة الرمز."""
    if ok:  # نجاح
        PASSED.append(name)  # للناجحة
        print(f"  ✓ {name}")  # النجاح
    else:  # فشل
        FAILED.append(f"{name} — {detail}".strip())  # للفاشلة
        print(f"  ✗ {name} — {detail}")  # الفشل

def read(rel: str) -> str | None:  # قراءة آمنة
    """محتوى ملف نسبي أو None."""
    target = ROOT / rel  # المسار
    return target.read_text(encoding="utf-8") if target.exists() else None  # قراءة

def section(title: str) -> None:  # عنوان مجموعة
    """طباعة عنوان مجموعة فحوص."""
    print(f"\n[{title}]")  # العنوان

def main() -> int:  # الرئيسية
    """تنفيذ مجموعات الفحص وخلاصة AC."""
    print("=" * 64)  # فاصل
    print("تدقيق المرحلة الفرعية 11.1.10 — Dependency Management & Software Supply Chain")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق DEP الثمانية عشر ----------
    section("1) وثائق المواصفة الثمانية عشر (DEP-001..018)")  # عنوان
    for rel, doc_id, keywords in DEP_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"معرف الوثيقة صحيح: {doc_id}", doc_id in content, "معرف غائب")  # المعرف
        check(f"حالة معلقة: {doc_id}", PENDING in content, "حالة خاطئة")  # البوابة §27
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-11211..11225 ----------
    section("2) سلسلة قرارات ADR-11211..11225 (الأقسام الأحد عشر + حالة §22 — بإزاحة +10)")  # عنوان
    for num in range(11211, 11226):  # القرارات الخمسة عشر
        matches = list((ROOT / "docs/decisions").glob(f"ADR-{num}-*.md"))  # الملف بالرقم
        check(f"موجد: ADR-{num}", len(matches) == 1, f"الحالة: {len(matches)} ملف")  # الوجود الفريد
        if not matches:  # بلا ملف
            continue  # التالي
        content = matches[0].read_text(encoding="utf-8")  # المحتوى
        name = matches[0].stem  # الاسم
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام أحد عشر: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", PENDING in content, "حالة خاطئة")  # البوابة §27
        check(f"حالة §22 الحرفية (PROPOSED): {name}", "حالة §22 الحرفية: PROPOSED" in content, "حالة غائبة")  # حالة §22
        check(f"الوثيقة التفصيلية: {name}", f"engineering/development-environment/dependencies/{ADR_MAPPING[num]}" in content, "رابط ناقص")  # الربط بDEP
        check(f"الآثار الثلاثة: {name}", "Security Impact" in content and "Operational Impact" in content and "Testing Impact" in content, "أقسام غائبة")  # امتداد السلسلة
    referenced_ids = set(re.findall(r"ADR-(1121[1-9]|1122[0-5])(?!\d)", "".join(read(rel) or "" for rel, _, _ in DEP_DOCS)))  # معرفات داخل وثائق DEP
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"ADR-{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-11211..11225 في وثائق DEP يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    register = read("docs/architecture/repository/repository-decisions.md") or ""  # السجل المركزي
    check("الإزاحة +10 موثقة بالسجل المركزي (تعارض معرفات §22 مع سلسلة 11.1.9)", "إزاحة السلسلة +10" in register and "11201..11215" in register, "إزاحة غير موثقة")  # التوثيق
    check("قرارات سلسلة 11.1.7 لم تتم (ADR-11181..11185)", all(list((ROOT / "docs/decisions").glob(f"ADR-{n}-*.md")) for n in range(11181, 11186)), "سلف متغير")  # بلا دمج
    check("قرارات سلسلة 11.1.8 لم تتم (ADR-11186..11197)", all(list((ROOT / "docs/decisions").glob(f"ADR-{n}-*.md")) for n in range(11186, 11198)), "سلف متغير")  # بلا دمج
    check("قرارات سلسلة 11.1.9 لم تتم (ADR-11198..11210)", all(list((ROOT / "docs/decisions").glob(f"ADR-{n}-*.md")) for n in range(11198, 11211)), "سلف متغير")  # بلا دمج
    check("التسوية C-41 موثقة (حوكمة الاعتماديات بجرد فعلي وإزاحة السلسلة)", "C-41" in register, "ناقصة")  # C-41
    check("المؤجل D-54 موثق (حدود §26 الخمسة عشر وNOT AUTHORIZED الثلاثي)", "D-54" in register, "ناقص")  # D-54

    # ---------- [3] قيود §26 — لا تثبيت ولا قفل جديد ولا فحص أمني ----------
    section("3) قيود §26 — تصميم-وثائقي بجرد فعلي (Dependency Installation & Lockfile Changes & Security Scanning Setup NOT AUTHORIZED)")  # عنوان
    root_pkg = (ROOT / "package.json").read_text(encoding="utf-8")  # الجذر
    check("package.json الجذري كما هو (pnpm@9.15.9 + engines + private)", '"packageManager": "pnpm@9.15.9"' in root_pkg and '"node": ">=20.11.0"' in root_pkg and '"private": true' in root_pkg, "جذر متغير")  # §26 (تعديل package.json محظور)
    frozen_root_deps = ['"turbo": "^2.3.3"', '"prettier": "^3.4.2"', '"vitest": "^3.0.0"']  # الثلاثة
    check("devDependencies الجذرية الثلاثة كما هي (بلا إضافات)", all(d in root_pkg for d in frozen_root_deps) and "zod" not in root_pkg and "zustand" not in root_pkg and "react-query" not in root_pkg, "حزمة جديدة")  # §26 (تثبيت Node.js Packages محظور)
    ws = (ROOT / "pnpm-workspace.yaml").read_text(encoding="utf-8")  # المساحات
    check("pnpm-workspace.yaml كما هو (apps/* + packages/* + REP-005)", '"apps/*"' in ws and '"packages/*"' in ws and "REP-005" in ws, "مساحات متغيرة")  # §26
    npmrc = (ROOT / ".npmrc").read_text(encoding="utf-8")  # الإعدادات
    check(".npmrc كما هو (الثلاثية الآمنة)", "engine-strict=true" in npmrc and "auto-install-peers=true" in npmrc and "prefer-frozen-lockfile=true" in npmrc, "إعدادات متغيرة")  # §26
    check(".npmrc بلا Private Registry ولا Tokens (§17)", "registry=" not in npmrc and "_authToken" not in npmrc, "سجل خاص أو رمز")  # §26 (إنشاء Private Registry محظور)
    lock = (ROOT / "pnpm-lock.yaml").read_text(encoding="utf-8", errors="ignore")  # القفل
    check("pnpm-lock.yaml كما هو (2946 سطراً + '9.0')", lock.count("\n") == 2946 and "lockfileVersion: '9.0'" in lock, f"الحالة: {lock.count(chr(10))} سطر")  # §26 (Lockfile Changes NOT AUTHORIZED)
    pkg_files = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob("package.json") if not any(seg in p.parts for seg in ["node_modules", ".next"]))  # المفاصل
    check("11 package.json كما هي (الجذر + web + packages ×9)", len(pkg_files) == 11, f"الحالة: {len(pkg_files)}")  # §26
    pyproject = (ROOT / "apps/backend/pyproject.toml").read_text(encoding="utf-8")  # الاعتماديات
    frozen_deps = ['"Django>=5.1,<5.3"', '"djangorestframework>=3.15,<3.17"', '"celery[redis]>=5.4,<6"', '"redis>=5.0,<7"', '"python-dotenv>=1.0,<2"', '"psycopg[binary]>=3.2,<4"']  # الست
    check("pyproject.toml كما هو (الست المجمدة — تعديل محظور)", all(d in pyproject for d in frozen_deps), "اعتمادية متغيرة")  # §26
    dev_block = pyproject.split("dev = [", 1)[1].split("]", 1)[0] if "dev = [" in pyproject else ""  # كتلة dev
    check("أدوات التطوير الثلاث كما هي (dev trio — بلا mypy/coverage)", all(t in dev_block for t in ["pytest>=8.3,<9", "pytest-django>=4.9,<5", "ruff>=0.8,<1"]) and "mypy" not in dev_block, "أداة جديدة")  # §26
    py_locks = [p.name for p in ROOT.rglob("*") if p.name in {"uv.lock", "poetry.lock", "Pipfile.lock", "requirements.txt"} and "node_modules" not in p.parts]  # أقفال Python
    check("لا Python Lockfiles ولا requirements (الفجوة الموثقة — §26)", not py_locks, f"الحالة: {py_locks}")  # §26 (إنشاء Lockfiles محظور)
    workflows = sorted(p.name for p in (ROOT / ".github/workflows").iterdir() if p.is_file())  # الخطوط
    check("workflows كما هي (ci.yml وحيداً)", workflows == ["ci.yml"], f"الحالة: {workflows}")  # §26
    ci_src = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")  # القائم
    check("ci.yml كما هو (frozen-lockfile + action-setup من packageManager)", "pnpm install --frozen-lockfile" in ci_src and "pnpm/action-setup@v4" in ci_src and "cache: pnpm" in ci_src, "خط متغير")  # §26
    check("ci.yml بلا أدوات أمنية (صفر Dependabot/Renovate/Trivy/audit/SBOM)", not any(t in ci_src for t in ["dependabot", "renovate", "trivy", "pip-audit", "npm audit", "sbom", "osv", "snyk"]), "فحص أمني مضاف")  # §26 (تشغيل Security Scans محظور)
    check("لا dependabot.yml ولا renovate.json بالمستودع (§26)", not (ROOT / ".github/dependabot.yml").exists() and not (ROOT / "renovate.json").exists(), "إعداد أتمتة موجود")  # §26 (إعداد Dependabot/Renovate محظور)
    sbom_files = [p.name for p in ROOT.rglob("*") if p.suffix == ".spdx" or ".cdx" in p.name or "cyclonedx" in p.name.lower() and "node_modules" not in p.parts]  # SBOM
    check("صفر ملفات SBOM (نشر فعلي محظور)", not sbom_files, f"الحالة: {sbom_files[:3]}")  # §26
    compose_src = (ROOT / "infrastructure/docker/docker-compose.yml").read_text(encoding="utf-8")  # القائم
    check("Docker Images كما هي (postgres:16-alpine · redis:7-alpine)", "postgres:16-alpine" in compose_src and "redis:7-alpine" in compose_src, "صور متغيرة")  # §26 (تغيير Docker Images محظور)
    dockerfiles = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and p.name.lower().endswith("dockerfile") and "node_modules" not in p.parts)  # الصور
    check("Dockerfiles كما هي (المعلنان فقط)", dockerfiles == ["infrastructure/docker/backend.Dockerfile", "infrastructure/docker/web.Dockerfile"], f"الحالة: {dockerfiles}")  # §26
    makefile_src = (ROOT / "Makefile").read_text(encoding="utf-8")  # الجسد
    check("Makefile كما هو (بلا أهداف تثبيت/فحص أمني جديدة)", "docker compose -f infrastructure/docker/docker-compose.yml up -d" in makefile_src and "audit" not in makefile_src.lower(), "هدف متغير")  # §26
    env_file = (ROOT / ".env").exists()  # الأسرار
    check("لا .env فعلي (الأسرار خارج المستودع)", not env_file, ".env موجود")  # §26
    gitignore_src = (ROOT / ".gitignore").read_text(encoding="utf-8")  # التجاهل
    check(".gitignore كما هو (.env — لا Tokens بGit)", ".venv/" in gitignore_src and ".env" in gitignore_src, "تجاهل متغير")  # §26/§17
    modules_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # الوحدات
    check("صفر Models جديدة (45 ملفاً كما هي)", modules_py_count == 45, f"الحالة: {modules_py_count}")  # §26 (تثبيت Django Packages محظور)
    backend_py_count = len([p for p in (ROOT / "apps/backend").rglob("*.py") if "__pycache__" not in p.parts])  # الباك إند
    check("جرد الباك إند كما هو (84 ملفاً)", backend_py_count == 84, f"الحالة: {backend_py_count}")  # §26
    integrations_count = len([p for p in (ROOT / "integrations").rglob("*") if p.is_file()])  # التكاملات
    check("integrations كما هي (27 ملفاً — بلا SDKs جديدة)", integrations_count == 27, f"الحالة: {integrations_count}")  # §26
    package_dirs = sorted(p.name for p in (ROOT / "packages").iterdir() if not p.name.startswith("."))  # الحزم
    check("packages كما هي (تسع حزم)", package_dirs == ["api-client", "api-contracts", "design-system", "eslint-config", "i18n", "shared-types", "typescript-config", "ui", "utilities"], f"الحالة: {package_dirs}")  # §26
    web_src_files = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/web/src").rglob("*") if p.is_file())  # الواجهة
    check("apps/web/src كما هي (26 ملفاً)", len(web_src_files) == 26, f"الحالة: {len(web_src_files)}")  # §26
    precommit_src = (ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8")  # الخطافات
    check("pre-commit كما هو (v5.0.0/v0.8.4/v3.1.0)", "v5.0.0" in precommit_src and "v0.8.4" in precommit_src and "v3.1.0" in precommit_src, "خطافات متغيرة")  # §26
    check("دليل docs/engineering/dependency-management/ غير منشأ (الهيكل المقترح §21)", not (ROOT / "docs/engineering/dependency-management").exists(), "دليل منشأ")  # §26 (لا تعديل Repository)
    check("وثائق السلاسل السابقة كما هي (configuration 16 + workflow 15 + containers 16)", len(list((ROOT / "docs/engineering/development-environment/configuration").glob("*.md"))) == 16 and len(list((ROOT / "docs/engineering/development-environment/workflow").glob("*.md"))) == 15 and len(list((ROOT / "docs/engineering/development-environment/containers").glob("*.md"))) == 16, "سلاسل متغيرة")  # السلسلة
    prev = subprocess.run([sys.executable, str(ROOT / "scripts/validation/validate-phase-11.1.9.py")], capture_output=True, text=True, cwd=ROOT)  # سلف المرحلة (يسلسل 11.1.8→11.1.7→... والطبقات وpytest)
    check("فاحص المرحلة السابقة 11.1.9 يمر (سلسلة الاعتماديات)", prev.returncode == 0, prev.stdout[-160:] or prev.stderr[-160:])  # السلسلة
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # الحدود
    pytest_run = subprocess.run([sys.executable, "-m", "pytest", "--tb=short", "-q"], capture_output=True, text=True, cwd=ROOT / "apps/backend")  # الحي
    check("حزمة الاختبار المجمدة تمر حياً (22 passed على :memory: + EAGER)", pytest_run.returncode == 0 and "22 passed" in pytest_run.stdout, pytest_run.stdout[-160:] or pytest_run.stderr[-160:])  # §26

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    vreport = read("docs/validation/phase-11.1.10-validation-report.md")  # التحقق
    creport = read("docs/reports/phase-11.1.10-completion-report.md")  # الإكمال
    check("تقرير التحقق صادر (MVB-PH11.1.10-VR)", vreport is not None, "غائب")  # التحقق
    check("تقرير الإكمال صادر (MVB-PH11.1.10-CR)", creport is not None, "غائب")  # الإكمال
    check("التقارير تحمل حالة البوابة (PENDING APPROVAL + NOT AUTHORIZED الثلاثي)", vreport is not None and creport is not None and all(s in vreport for s in ["PENDING APPROVAL", "Dependency Installation: NOT AUTHORIZED", "Lockfile Changes: NOT AUTHORIZED", "Security Scanning Setup: NOT AUTHORIZED"]) and all(s in creport for s in ["PENDING APPROVAL", "Dependency Installation: NOT AUTHORIZED", "Lockfile Changes: NOT AUTHORIZED", "Security Scanning Setup: NOT AUTHORIZED"]), "حالة ناقصة")  # §27

    # ---------- خلاصة معايير القبول (§24 — 17 بنداً) ----------
    section("خلاصة معايير القبول (§24)")  # عنوان
    def doc(rel: str) -> str:  # مساعد
        return read(rel) or ""  # المحتوى
    dep = "docs/engineering/development-environment/dependencies/"  # الدليل
    ac = {  # خريطة البنود السبعة عشر (§24)
        "AC-01 توثيق Dependency Architecture": "Every Dependency Must Be Justified, Versioned, Auditable, and Security-Assessed" in doc(dep + "dependency-management-architecture.md") and "Build Tool" in doc(dep + "dependency-management-architecture.md"),  # DEP-001
        "AC-02 تحديد استراتيجية JavaScript Dependencies": "pnpm@9.15.9" in doc(dep + "javascript-dependency-strategy.md") and "هذه أمثلة أولية وليست قائمة اعتماديات نهائية" in doc(dep + "javascript-dependency-strategy.md"),  # DEP-002
        "AC-03 تقييم Python Package Managers": "لا يتم اعتماد أداة نهائية قبل تقييم توافقها مع Python Runtime وDjango وWindows Workflow" in doc(dep + "package-manager-evaluation.md") and "pip-tools" in doc(dep + "package-manager-evaluation.md"),  # DEP-004
        "AC-04 تحديد Lockfile Strategy": "Depends on Selected Tool" in doc(dep + "lockfile-governance-policy.md") and "pnpm install --frozen-lockfile" in doc(dep + "lockfile-governance-policy.md"),  # DEP-006
        "AC-05 تحديد Versioning Policy": "عدم افتراض أن كل الحزم تلتزم بـ Semantic Versioning بصورة مثالية" in doc(dep + "dependency-versioning-policy.md") and "لا تُحدد أرقام إصدارات نهائية قبل تنفيذ Compatibility Audit" in doc(dep + "dependency-versioning-policy.md"),  # DEP-005
        "AC-06 توثيق Dependency Approval Process": "لا ينبغي إضافة مكتبة جديدة دون تقييم" in doc(dep + "dependency-approval-checklist.md") and "Security Specialist Review" in doc(dep + "dependency-approval-checklist.md"),  # DEP-007
        "AC-07 تحديد Supply Chain Security Controls": "Typosquatting" in doc(dep + "supply-chain-security-strategy.md") and "Build Tampering" in doc(dep + "supply-chain-security-strategy.md"),  # DEP-008
        "AC-08 توثيق Vulnerability Management": "وليس رقم CVSS وحده" in doc(dep + "vulnerability-scanning-strategy.md") and "هذه أدوات مرشحة للتقييم، ولا يعني ذكرها اعتمادها جميعاً" in doc(dep + "vulnerability-scanning-strategy.md"),  # DEP-009
        "AC-09 اعتماد License Review Process": "لا يجوز رفض مكتبة تلقائياً بناءً على اسم الترخيص دون تحليل شروطه وسياق الاستخدام والتوزيع" in doc(dep + "license-compliance-policy.md") and "AGPL" in doc(dep + "license-compliance-policy.md"),  # DEP-010
        "AC-10 اختيار SBOM Standard": "SPDX" in doc(dep + "sbom-generation-specification.md") and "CycloneDX" in doc(dep + "sbom-generation-specification.md"),  # DEP-011
        "AC-11 تحديد Dependency Update Workflow": "يجب ألا تحدث تحديثات المكتبات بصورة عشوائية" in doc(dep + "dependency-update-policy.md") and "Merge Approval" in doc(dep + "dependency-update-policy.md"),  # DEP-012
        "AC-12 توثيق Internal Package Governance": "أن تتجنب الحزم المشتركة الاعتماد على تطبيقات أعلى منها في البنية" in doc(dep + "internal-package-governance.md") and "Circular Dependencies" in doc(dep + "internal-package-governance.md"),  # DEP-014
        "AC-13 تحديد CI Security Gates": "PASS WITH WARNINGS" in doc(dep + "ci-dependency-quality-gates.md") and "يجب أن تكون قواعد الحظر واضحة ومتناسبة مع مستوى الخطر" in doc(dep + "ci-dependency-quality-gates.md"),  # DEP-015
        "AC-14 توثيق Dependency Inventory": "هذه قائمة توضيحية مبنية على Stack المشروع المقترح وليست جرداً لاعتماديات موجودة فعلياً" in doc(dep + "dependency-inventory-specification.md") and "Security Status" in doc(dep + "dependency-inventory-specification.md"),  # DEP-016
        "AC-15 تحديد Package Registry Policy": "لا يُعتمد Private Registry إلا إذا ظهرت حاجة فعلية" in doc(dep + "internal-package-governance.md") and "Package Provenance" in doc(dep + "internal-package-governance.md"),  # DEP-014 (§17)
        "AC-16 مراجعة جميع ADRs": all(list((ROOT / "docs/decisions").glob(f"ADR-{n}-*.md")) for n in range(11211, 11226)) and "PROPOSED ×15" in register,  # DEP-017/السجل
        "AC-17 إصدار Dependency Readiness Report": creport is not None and "PENDING APPROVAL" in creport and "Dependency Installation: NOT AUTHORIZED" in creport,  # DEP-018+CR
    }  # نهاية الخريطة
    for ac_id, ok in ac.items():  # الطباعة
        check(ac_id, bool(ok), "غير محقق")  # سطر لكل بند

    print("\n" + "=" * 64)  # فاصل
    print(f"النتيجة: نجح {len(PASSED)} فحصاً | فشل {len(FAILED)} فحصاً")  # الرقم
    if FAILED:  # الإخفاقات
        print("\nالإخفاقات:")  # عنوان
        for item in FAILED:  # طباعة
            print(f"  - {item}")  # سطر
        return 1  # فشل
    print("✅ خرجات المرحلة الفرعية 11.1.10 مكتملة ومتسقة — الحالة: PROPOSED — PENDING APPROVAL (بوابة §27)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
