#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة الفرعية 11.1.11 — Code Quality & Static Analysis
GOVSTACK NEXUS — MVB-PH11.1.11 (CQ-001..014 + ADR-111101..111114)
الاستخدام: python scripts/validation/validate-phase-11.1.11.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §20 + معايير القبول 20
============================================================================
"""
import subprocess  # تشغيل فاحص 11.1.10 والطبقات وpytest فعلياً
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
PENDING = "Proposed — Pending Approval (بوابة §22)"  # حالة كل مخرجات المرحلة

CQ_DOCS = [  # وثائق 11.1.11 الأربعة عشر: (المسار، المعرف، كلمات اتساق)
    ("docs/engineering/development-environment/quality/code-quality-architecture.md", "MVB-PH11.1.11-CQ-001", ["Code Quality must be automated, measurable, reviewable, and continuously enforced", "Standards Layer", "Developer Tooling Layer", "Static Analysis Layer", "Automated Validation Layer", "CI Governance Layer", "اجتياز الفحوصات الآلية لا يعني أن الكود صحيح وظيفياً أو آمناً بشكل مطلق", "Tool Installation: NOT AUTHORIZED", "Configuration Changes: NOT AUTHORIZED", "No implementation has been performed or authorized"]),
    ("docs/engineering/development-environment/quality/frontend-coding-standards.md", "MVB-PH11.1.11-CQ-002", ["KISS", "Secure by Design", "Fail Fast", "هذه قواعد معمارية مقترحة، ويجب التحقق من ملاءمتها مع التصميم المعتمد قبل تحويلها إلى فحوصات آلية", "منع Circular Imports", "الأسماء التالية أمثلة تخطيطية فقط، وليست أوامر مؤكداً وجودها في المشروع", "يجب تعريف أوامر موحدة بعد مراجعة بنية المستودع والـ Package Scripts الفعلية", "Bounded Contexts"]),
    ("docs/engineering/development-environment/quality/backend-coding-standards.md", "MVB-PH11.1.11-CQ-003", ["لا يمكن ضمانها جميعاً باستخدام Linter واحد", "عدم وضع Business Logic داخل Views", "N+1 Query Risks", "Migration Safety", "Multi-Tenancy Boundaries", "Serializers Validation", "line-length = 160"]),
    ("docs/engineering/development-environment/quality/static-analysis-strategy.md", "MVB-PH11.1.11-CQ-004", ["لا يعني ذلك أن الملف موجود أو تم إنشاؤه", "select = [\"E\", \"F\", \"I\", \"N\", \"W\"]", "line-length = 160", "التعليقات العربية الإلزامية", "eslint.config.mjs", "tseslint.configs.recommended", "يجب تجنب تداخل مسؤوليات ESLint وPrettier", ".prettierrc.json", "quote-style = \"double\""]),
    ("docs/engineering/development-environment/quality/type-safety-policy.md", "MVB-PH11.1.11-CQ-005", ["يجب تقييم التوافق مع المكتبات الحالية وعبء ترحيل الكود قبل فرض جميع الخيارات", "noUncheckedIndexedAccess", "noFallthroughCasesInSwitch", "exactOptionalPropertyTypes", "لا يتم اعتماد الأداة النهائية قبل تجربة ممثلة على الكود الفعلي", "False-positive rate", "PENDING EVALUATION"]),
    ("docs/engineering/development-environment/quality/security-scanning-strategy.md", "MVB-PH11.1.11-CQ-006", ["لا يجوز تخزين أسرار حقيقية داخل Git Repository أو ملفات الأمثلة أو Test Fixtures", "Semgrep", "Bandit", "CodeQL", "Gitleaks", "detect-secrets", "Deserialization", "Sensitive Information Disclosure", "الترخيص، ودعم اللغات، والتكامل مع CI، والخصوصية، والتكلفة"]),
    ("docs/engineering/development-environment/quality/complexity-maintainability-policy.md", "MVB-PH11.1.11-CQ-007", ["Cyclomatic Complexity", "Cognitive Complexity", "Code Duplication", "Dependency Cycles", "Dead Code", "لا ينبغي فرض حدود رقمية عشوائية قبل تحليل Codebase وتحديد Baseline", "Module Coupling"]),
    ("docs/engineering/development-environment/quality/ci-quality-gates-specification.md", "MVB-PH11.1.11-CQ-008", ["QG-01", "QG-06", "QG-09", "Architecture Boundary Checks", "منع تجاوز الفحص دون موافقة مخولة", "ألا تطبع الأسرار ضمن Logs", "قابلة لإعادة الإنتاج", "Block Merge and Report Findings"]),
    ("docs/engineering/development-environment/quality/code-review-policy.md", "MVB-PH11.1.11-CQ-009", ["Change Summary", "Testing Evidence", "Security Impact", "Known Limitations", "CR-001", "CR-010", "عدد الموافقات المطلوب وسياسة CODEOWNERS يحددان لاحقاً وفق نموذج الحوكمة المعتمد", "CODEOWNERS"]),
    ("docs/engineering/development-environment/quality/test-coverage-governance.md", "MVB-PH11.1.11-CQ-010", ["Coverage لا يساوي Quality", "يتم تحديد النسب النهائية بعد قياس المشروع، وليس باختيار نسبة اعتباطية مسبقاً", "Line Coverage", "Business Risk", "Architecture Tests", "عدم استهداف رفع الرقم عبر اختبارات بلا قيمة"]),
    ("docs/engineering/development-environment/quality/tool-evaluation-report.md", "MVB-PH11.1.11-CQ-011", ["Primary Candidate", "Alternative Candidate", "Husky", "lint-staged", "يجب أولاً اكتشاف الملفات الموجودة وتجنب استبدال أو تكرار الإعدادات الحالية", "الملفات التالية أهداف محتملة، ولا يعني ذكرها أنها موجودة أو معتمدة", "عدم تشغيل أدوات متعددة تؤدي الوظيفة نفسها دون مبرر", "mirrors-prettier"]),
    ("docs/engineering/development-environment/quality/quality-metrics-specification.md", "MVB-PH11.1.11-CQ-012", ["Lint Errors", "Test Pass Rate", "Coverage Trend", "Secret Findings", "Build Success Rate", "Complexity Trend", "PR Quality Gate Pass Rate", "لا ينبغي اعتبار هذه المؤشرات أهدافاً رقمية نهائية قبل بناء Baseline واقعي"]),
    ("docs/engineering/development-environment/quality/adr-register.md", "MVB-PH11.1.11-CQ-013", ["111101..111114", "بلا إزاحة", "ADR-11110..11115", "PROPOSED ×14", "لا يعتبر أي ADR معتمداً قبل مراجعته والموافقة عليه", "ADR-111114-quality-reporting-strategy"]),
    ("docs/engineering/development-environment/quality/phase-readiness-report.md", "MVB-PH11.1.11-CQ-014", ["Tool Installation: NOT AUTHORIZED", "Configuration Changes: NOT AUTHORIZED", "بوابة §22", "11.1.12 — Automated Testing", "No implementation has been performed or authorized", "Secret Exposure", "Too Many Lint Rules", "Arbitrary Coverage Thresholds"]),
]

ADR_MAPPING = {  # خريطة القرار → الوثيقة التفصيلية (الأسماء الفعلية — سلسلة ستّية حرة)
    111101: "code-quality-architecture.md", 111102: "static-analysis-strategy.md", 111103: "static-analysis-strategy.md", 111104: "type-safety-policy.md", 111105: "static-analysis-strategy.md",
    111106: "type-safety-policy.md", 111107: "security-scanning-strategy.md", 111108: "security-scanning-strategy.md", 111109: "complexity-maintainability-policy.md", 111110: "tool-evaluation-report.md",
    111111: "ci-quality-gates-specification.md", 111112: "code-review-policy.md", 111113: "test-coverage-governance.md", 111114: "quality-metrics-specification.md",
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
    print("تدقيق المرحلة الفرعية 11.1.11 — Code Quality, Static Analysis & Standards Toolchain")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق CQ الأربعة عشر ----------
    section("1) وثائق المواصفة الأربعة عشر (CQ-001..014)")  # عنوان
    for rel, doc_id, keywords in CQ_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"معرف الوثيقة صحيح: {doc_id}", doc_id in content, "معرف غائب")  # المعرف
        check(f"حالة معلقة: {doc_id}", PENDING in content, "حالة خاطئة")  # البوابة §22
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-111101..111114 (ستّية — بلا إزاحة) ----------
    section("2) سلسلة قرارات ADR-111101..111114 (الأقسام الأحد عشر + حالة §16 — حرة بلا إزاحة)")  # عنوان
    for num in range(111101, 111115):  # القرارات الأربعة عشر
        matches = list((ROOT / "docs/decisions").glob(f"ADR-{num}-*.md"))  # الملف بالرقم
        check(f"موجد: ADR-{num}", len(matches) == 1, f"الحالة: {len(matches)} ملف")  # الوجود الفريد
        if not matches:  # بلا ملف
            continue  # التالي
        content = matches[0].read_text(encoding="utf-8")  # المحتوى
        name = matches[0].stem  # الاسم
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام أحد عشر: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", PENDING in content, "حالة خاطئة")  # البوابة §22
        check(f"حالة §16 الحرفية (PROPOSED): {name}", "حالة §16 الحرفية: PROPOSED" in content, "حالة غائبة")  # حالة §16
        check(f"الوثيقة التفصيلية: {name}", f"engineering/development-environment/quality/{ADR_MAPPING[num]}" in content, "رابط ناقص")  # الربط بCQ
        check(f"الآثار الثلاثة: {name}", "Security Impact" in content and "Operational Impact" in content and "Testing Impact" in content, "أقسام غائبة")  # امتداد السلسلة
    referenced_ids = set(re.findall(r"ADR-(1111(?:0[1-9]|1[0-4]))(?!\d)", "".join(read(rel) or "" for rel, _, _ in CQ_DOCS)))  # معرفات ستّية داخل وثائق CQ
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"ADR-{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-111101..111114 في وثائق CQ يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    register = read("docs/architecture/repository/repository-decisions.md") or ""  # السجل المركزي
    check("سلسلة §16 الستّية حرة موثقة بالسجل المركزي (بلا إزاحة)", "بلا إزاحة" in register and "111101..111114" in register, "توثيق ناقص")  # النقطة الفارقة
    check("التمايز عن الخماسية السلفية موثق (ADR-11110..11115 لم تتمس)", "ADR-11110..11115" in register, "تمايز غير موثق")  # الخماسية
    old_series = [1111, 11110, 11111, 11112, 11113, 11114, 11115]  # الأقدمية الخماسية
    check("سلسلة الأقدمية الخماسية السلفية لم تتمس (ADR-1111 و11110..11115)", all(list((ROOT / "docs/decisions").glob(f"ADR-{n}-*.md")) for n in old_series), "سلف متغير")  # بلا دمج
    check("قرارات سلسلة 11.1.8 لم تتم (ADR-11186..11197)", all(list((ROOT / "docs/decisions").glob(f"ADR-{n}-*.md")) for n in range(11186, 11198)), "سلف متغير")  # بلا دمج
    check("قرارات سلسلة 11.1.9 لم تتم (ADR-11198..11210)", all(list((ROOT / "docs/decisions").glob(f"ADR-{n}-*.md")) for n in range(11198, 11211)), "سلف متغير")  # بلا دمج
    check("قرارات سلسلة 11.1.10 لم تتم (ADR-11211..11225)", all(list((ROOT / "docs/decisions").glob(f"ADR-{n}-*.md")) for n in range(11211, 11226)), "سلف متغير")  # بلا دمج
    check("التسوية C-42 موثقة (منظومة الجودة بجرد فعلي والسلسلة الحرة)", "C-42" in register, "ناقصة")  # C-42
    check("المؤجل D-55 موثق (حدود §20 الأربعة عشر وNOT AUTHORIZED الثنائي)", "D-55" in register, "ناقص")  # D-55

    # ---------- [3] قيود §20 — لا تثبيت أدوات ولا تكوينات ولا فحوص ----------
    section("3) قيود §20 — تصميم-وثائقي بجرد فعلي (Tool Installation & Configuration Changes NOT AUTHORIZED)")  # عنوان
    pyproject = (ROOT / "apps/backend/pyproject.toml").read_text(encoding="utf-8")  # الجسد الحي
    frozen_ruff = ["line-length = 160", 'target-version = "py312"', 'extend-exclude = ["migrations"]', 'quote-style = "double"', 'indent-style = "space"', "docstring-code-format = true", 'select = ["E", "F", "I", "N", "W"]', '"config/settings/*" = ["F403", "F405", "F821", "E402"]']  # الثمانية
    check("[tool.ruff] كما هي (160 · py312 · E/F/I/N/W · per-file-ignores Django)", all(k in pyproject for k in frozen_ruff), f"نواقص: {[k for k in frozen_ruff if k not in pyproject]}")  # §20 (لا تعديل pyproject)
    check("التعليق الحاكم كما هو (التعليقات العربية الإلزامية)", "واسع لاستيعاب التعليقات العربية الإلزامية لكل سطر" in pyproject, "تعليق متغير")  # الجسد
    dev_block = pyproject.split("dev = [", 1)[1].split("]", 1)[0] if "dev = [" in pyproject else ""  # كتلة dev
    check("dev trio كما هي (لا mypy ولا coverage ولا bandit)", all(t in dev_block for t in ["pytest>=8.3,<9", "pytest-django>=4.9,<5", "ruff>=0.8,<1"]) and not any(t in dev_block for t in ["mypy", "coverage", "bandit"]), "أداة جديدة")  # §20 (تثبيت mypy وأدوات SAST محظور)
    frozen_deps = ['"Django>=5.1,<5.3"', '"djangorestframework>=3.15,<3.17"', '"celery[redis]>=5.4,<6"', '"redis>=5.0,<7"', '"python-dotenv>=1.0,<2"', '"psycopg[binary]>=3.2,<4"']  # الست
    check("اعتماديات التشغيل الست كما هي", all(d in pyproject for d in frozen_deps), "اعتمادية متغيرة")  # §20
    eslint_src = (ROOT / "packages/eslint-config/index.js").read_text(encoding="utf-8")  # Flat
    frozen_eslint = ["tseslint.configs.recommended", "no-unused-vars", 'argsIgnorePattern: "^_"', "consistent-type-imports", "no-console", 'allow: ["warn", "error"]']  # الستة
    check("ESLint Flat Config كما هي (index.js بالستة)", all(k in eslint_src for k in frozen_eslint), f"نواقص: {[k for k in frozen_eslint if k not in eslint_src]}")  # §20 (لا تعديل Configuration)
    web_eslint = (ROOT / "apps/web/eslint.config.mjs").read_text(encoding="utf-8")  # الاستهلاك
    check("apps/web/eslint.config.mjs كما هو (يستهلك @nexus/eslint-config)", 'import sharedConfig from "@nexus/eslint-config"' in web_eslint, "استهلاك متغير")  # §20
    prettierrc = (ROOT / ".prettierrc.json").read_text(encoding="utf-8")  # التنسيق
    frozen_prettier = ['"printWidth": 120', '"tabWidth": 2', '"semi": true', '"singleQuote": false', '"trailingComma": "all"', '"arrowParens": "always"', '"endOfLine": "lf"', '"proseWrap": "preserve"']  # الثمانية
    check(".prettierrc.json كما هي (السمات الثماني)", all(k in prettierrc for k in frozen_prettier), f"نواقص: {[k for k in frozen_prettier if k not in prettierrc]}")  # §20
    check(".prettierignore موجودة كما هي", (ROOT / ".prettierignore").exists(), "غائبة")  # الجسد
    tsconfig = (ROOT / "packages/typescript-config/base.json").read_text(encoding="utf-8")  # الصرامة
    frozen_ts = ['"strict": true', '"noUncheckedIndexedAccess": true', '"noUnusedLocals": true', '"noUnusedParameters": true', '"noFallthroughCasesInSwitch": true']  # الخمسة
    check("tsconfig كما هي (الخمسة المفعلة)", all(k in tsconfig for k in frozen_ts), f"نواقص: {[k for k in frozen_ts if k not in tsconfig]}")  # §20
    check("exactOptionalPropertyTypes غير مفعلة (التقييم المعلق)", "exactOptionalPropertyTypes" not in tsconfig, "خيار مضاف")  # §20 (لا تعديل tsconfig)
    precommit_src = (ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8")  # الخطافات
    frozen_pc = ["v5.0.0", "v0.8.4", "v3.1.0", "trailing-whitespace", "end-of-file-fixer", "check-yaml", "check-json", "check-added-large-files", "ruff-pre-commit", "ruff-format", "mirrors-prettier"]  # الأحد عشر
    check(".pre-commit-config.yaml كما هي (×3 مستودعات بالخطافات)", all(k in precommit_src for k in frozen_pc), f"نواقص: {[k for k in frozen_pc if k not in precommit_src]}")  # §20 (تثبيت Git Hooks محظور)
    ci_src = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")  # الخط الحي
    frozen_ci = ["ruff check .", "ruff format --check .", "python manage.py check --settings=config.settings.testing", "python -m pytest tests/unit -q", "pnpm install --frozen-lockfile", "pnpm format:check", "cache: pnpm"]  # السبعة
    check("ci.yml كما هي (ruff + format --check + pytest + frozen)", all(k in ci_src for k in frozen_ci), f"نواقص: {[k for k in frozen_ci if k not in ci_src]}")  # §20 (تعديل GitHub Actions محظور)
    check("ci.yml بلا خط typecheck وفحوص أمنية (الفجوات بقراراتها)", "turbo run typecheck" not in ci_src and not any(t in ci_src for t in ["mypy", "pyright", "semgrep", "bandit", "codeql", "gitleaks", "coverage"]), "فحص مضاف")  # §20
    workflows = sorted(p.name for p in (ROOT / ".github/workflows").iterdir() if p.is_file())  # الخطوط
    check("workflows كما هي (ci.yml وحيداً — لا CodeQL)", workflows == ["ci.yml"], f"الحالة: {workflows}")  # §20
    absents = [".github/pull_request_template.md", ".github/CODEOWNERS", ".semgrep", ".gitleaks.toml", ".husky"]  # الغائبات
    check("صفر أدوات وتكوينات جديدة (PR Template · CODEOWNERS · .semgrep · gitleaks · husky)", not any((ROOT / a).exists() for a in absents), f"موجود: {[a for a in absents if (ROOT / a).exists()]}")  # §20
    check("لا Quality Dashboard (§20)", not any("dashboard" in p.name.lower() for p in (ROOT / "docs/engineering/development-environment/quality").glob("*") if p.suffix != ".md"), "dashboard موجود")  # §20
    root_pkg = (ROOT / "package.json").read_text(encoding="utf-8")  # الجذر
    check("package.json كما هو (prettier ^3.4.2 + scripts الجذر)", '"prettier": "^3.4.2"' in root_pkg and '"format:check"' in root_pkg and '"packageManager": "pnpm@9.15.9"' in root_pkg, "جذر متغير")  # §20 (لا تعديل package.json)
    check("لا Playwright ولا Husky بالاعتماديات", "playwright" not in root_pkg.lower() and "husky" not in root_pkg.lower(), "أداة جديدة")  # §20
    pkg_files = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob("package.json") if not any(seg in p.parts for seg in ["node_modules", ".next"]))  # المفاصل
    check("11 package.json كما هي", len(pkg_files) == 11, f"الحالة: {len(pkg_files)}")  # §20
    lock = (ROOT / "pnpm-lock.yaml").read_text(encoding="utf-8", errors="ignore")  # القفل
    check("pnpm-lock.yaml كما هو (2946 سطراً)", lock.count("\n") == 2946, f"الحالة: {lock.count(chr(10))} سطر")  # §20
    modules_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # الوحدات
    check("صفر Models جديدة (45 ملفاً — لا تغيير كود التطبيق)", modules_py_count == 45, f"الحالة: {modules_py_count}")  # §20 (تغيير كود التطبيق محظور)
    backend_py_count = len([p for p in (ROOT / "apps/backend").rglob("*.py") if "__pycache__" not in p.parts])  # الباك إند
    check("جرد الباك إند كما هو (84 ملفاً — لا Migrations جديدة)", backend_py_count == 84, f"الحالة: {backend_py_count}")  # §20 (إجراء Migrations محظور)
    mig_files = [p.name for p in (ROOT / "apps/backend/modules/identity_access/infrastructure/persistence/migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §20
    web_src_files = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/web/src").rglob("*") if p.is_file())  # الواجهة
    check("apps/web/src كما هي (26 ملفاً)", len(web_src_files) == 26, f"الحالة: {len(web_src_files)}")  # §20
    integrations_count = len([p for p in (ROOT / "integrations").rglob("*") if p.is_file()])  # التكاملات
    check("integrations كما هي (27 ملفاً)", integrations_count == 27, f"الحالة: {integrations_count}")  # §20
    env_file = (ROOT / ".env").exists()  # الأسرار
    check("لا .env فعلي (القاعدة الأمنية §8.4)", not env_file, ".env موجود")  # §20/§8.4
    check("دليل الجودة كما هو (14 وثيقة — لا ملفات تنفيذية)", len(list((ROOT / "docs/engineering/development-environment/quality").glob("*.md"))) == 14, "عدد متغير")  # §20
    check("وثائق السلاسل السابقة كما هي (dependencies 18 + configuration 16 + workflow 15)", len(list((ROOT / "docs/engineering/development-environment/dependencies").glob("*.md"))) == 18 and len(list((ROOT / "docs/engineering/development-environment/configuration").glob("*.md"))) == 16 and len(list((ROOT / "docs/engineering/development-environment/workflow").glob("*.md"))) == 15, "سلاسل متغيرة")  # السلسلة
    prev = subprocess.run([sys.executable, str(ROOT / "scripts/validation/validate-phase-11.1.10.py")], capture_output=True, text=True, cwd=ROOT)  # سلف المرحلة (يسلسل 11.1.9→...→الطبقات وpytest)
    check("فاحص المرحلة السابقة 11.1.10 يمر (سلسلة الاعتماديات)", prev.returncode == 0, prev.stdout[-160:] or prev.stderr[-160:])  # السلسلة
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل
    check("فاحص طبقات الباك إند يمر (QG-09 فعلياً — صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # الحدود
    ruff_run = subprocess.run([sys.executable, "-m", "ruff", "check", "."], capture_output=True, text=True, cwd=ROOT / "apps/backend")  # ruff حي
    check("ruff check حي نظيف (QG-02 فعلياً — صفر مخالفات)", ruff_run.returncode == 0, ruff_run.stdout[-120:])  # الجسد
    pytest_run = subprocess.run([sys.executable, "-m", "pytest", "--tb=short", "-q"], capture_output=True, text=True, cwd=ROOT / "apps/backend")  # الحي
    check("حزمة الاختبار المجمدة تمر حياً (22 passed — QG-04 فعلياً)", pytest_run.returncode == 0 and "22 passed" in pytest_run.stdout, pytest_run.stdout[-160:] or pytest_run.stderr[-160:])  # §20

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    vreport = read("docs/validation/phase-11.1.11-validation-report.md")  # التحقق
    creport = read("docs/reports/phase-11.1.11-completion-report.md")  # الإكمال
    check("تقرير التحقق صادر (MVB-PH11.1.11-VR)", vreport is not None, "غائب")  # التحقق
    check("تقرير الإكمال صادر (MVB-PH11.1.11-CR)", creport is not None, "غائب")  # الإكمال
    check("التقارير تحمل حالة البوابة (PENDING APPROVAL + NOT AUTHORIZED الثنائي)", vreport is not None and creport is not None and all(s in vreport for s in ["PENDING APPROVAL", "Tool Installation: NOT AUTHORIZED", "Configuration Changes: NOT AUTHORIZED"]) and all(s in creport for s in ["PENDING APPROVAL", "Tool Installation: NOT AUTHORIZED", "Configuration Changes: NOT AUTHORIZED"]), "حالة ناقصة")  # §22

    # ---------- خلاصة معايير القبول (§18 — 20 بنداً) ----------
    section("خلاصة معايير القبول (§18)")  # عنوان
    def doc(rel: str) -> str:  # مساعد
        return read(rel) or ""  # المحتوى
    q = "docs/engineering/development-environment/quality/"  # الدليل
    ac = {  # خريطة البنود العشرين (§18)
        "AC-01 توثيق معمارية Code Quality": "Code Quality must be automated, measurable, reviewable, and continuously enforced" in doc(q + "code-quality-architecture.md") and "CI Governance Layer" in doc(q + "code-quality-architecture.md"),  # CQ-001
        "AC-02 تحديد معايير Frontend": "هذه قواعد معمارية مقترحة، ويجب التحقق من ملاءمتها مع التصميم المعتمد قبل تحويلها إلى فحوصات آلية" in doc(q + "frontend-coding-standards.md") and "منع Circular Imports" in doc(q + "frontend-coding-standards.md"),  # CQ-002
        "AC-03 تحديد معايير Backend": "لا يمكن ضمانها جميعاً باستخدام Linter واحد" in doc(q + "backend-coding-standards.md") and "N+1 Query Risks" in doc(q + "backend-coding-standards.md"),  # CQ-003
        "AC-04 توثيق ESLint Strategy": "لا يعني ذلك أن الملف موجود أو تم إنشاؤه" in doc(q + "static-analysis-strategy.md") and "tseslint.configs.recommended" in doc(q + "static-analysis-strategy.md"),  # CQ-004
        "AC-05 توثيق Prettier Strategy": ".prettierrc.json" in doc(q + "static-analysis-strategy.md") and "يجب تجنب تداخل مسؤوليات ESLint وPrettier" in doc(q + "static-analysis-strategy.md"),  # CQ-004
        "AC-06 تحديد TypeScript Strictness Approach": "يجب تقييم التوافق مع المكتبات الحالية وعبء ترحيل الكود قبل فرض جميع الخيارات" in doc(q + "type-safety-policy.md") and "noUncheckedIndexedAccess" in doc(q + "type-safety-policy.md"),  # CQ-005
        "AC-07 توثيق Ruff Strategy": 'select = ["E", "F", "I", "N", "W"]' in doc(q + "static-analysis-strategy.md") and "line-length = 160" in doc(q + "static-analysis-strategy.md"),  # CQ-004
        "AC-08 تقييم mypy وPyright": "لا يتم اعتماد الأداة النهائية قبل تجربة ممثلة على الكود الفعلي" in doc(q + "type-safety-policy.md") and "False-positive rate" in doc(q + "type-safety-policy.md"),  # CQ-005
        "AC-09 تحديد SAST Evaluation Criteria": "الترخيص، ودعم اللغات، والتكامل مع CI، والخصوصية، والتكلفة" in doc(q + "security-scanning-strategy.md") and "CodeQL" in doc(q + "security-scanning-strategy.md"),  # CQ-006
        "AC-10 تحديد Secret Scanning Strategy": "لا يجوز تخزين أسرار حقيقية داخل Git Repository أو ملفات الأمثلة أو Test Fixtures" in doc(q + "security-scanning-strategy.md") and "Gitleaks" in doc(q + "security-scanning-strategy.md"),  # CQ-006
        "AC-11 توثيق Complexity Policy": "لا ينبغي فرض حدود رقمية عشوائية قبل تحليل Codebase وتحديد Baseline" in doc(q + "complexity-maintainability-policy.md") and "Cognitive Complexity" in doc(q + "complexity-maintainability-policy.md"),  # CQ-007
        "AC-12 تحديد CI Quality Gates": "منع تجاوز الفحص دون موافقة مخولة" in doc(q + "ci-quality-gates-specification.md") and "QG-09" in doc(q + "ci-quality-gates-specification.md"),  # CQ-008
        "AC-13 توثيق Code Review Governance": "عدد الموافقات المطلوب وسياسة CODEOWNERS يحددان لاحقاً وفق نموذج الحوكمة المعتمد" in doc(q + "code-review-policy.md") and "CR-010" in doc(q + "code-review-policy.md"),  # CQ-009
        "AC-14 تحديد Test Coverage Policy": "Coverage لا يساوي Quality" in doc(q + "test-coverage-governance.md") and "يتم تحديد النسب النهائية بعد قياس المشروع، وليس باختيار نسبة اعتباطية مسبقاً" in doc(q + "test-coverage-governance.md"),  # CQ-010
        "AC-15 تحديد Quality Metrics": "لا ينبغي اعتبار هذه المؤشرات أهدافاً رقمية نهائية قبل بناء Baseline واقعي" in doc(q + "quality-metrics-specification.md") and "PR Quality Gate Pass Rate" in doc(q + "quality-metrics-specification.md"),  # CQ-012
        "AC-16 مراجعة التوافق بين الأدوات": "عدم تشغيل أدوات متعددة تؤدي الوظيفة نفسها دون مبرر" in doc(q + "tool-evaluation-report.md") and "mirrors-prettier" in doc(q + "tool-evaluation-report.md"),  # CQ-011
        "AC-17 تحديد آلية إدارة الاستثناءات": "توثيق الاستثناء إذا كان ضرورياً" in doc(q + "ci-quality-gates-specification.md") and "منع تجاوز الفحص دون موافقة مخولة" in doc(q + "ci-quality-gates-specification.md"),  # CQ-008 (§10.3)
        "AC-18 توثيق ADRs": all(list((ROOT / "docs/decisions").glob(f"ADR-{n}-*.md")) for n in range(111101, 111115)) and "PROPOSED ×14" in register,  # CQ-013/السجل
        "AC-19 عدم وجود تعارض غير محلول مع المراحل السابقة": all(list((ROOT / "docs/decisions").glob(f"ADR-{n}-*.md")) for n in [1111, 11110, 11111, 11112, 11113, 11114, 11115] + list(range(11186, 11226))) and "ADR-11110..11115" in register,  # السلاسل الخمس سليمة
        "AC-20 تقديم Phase Readiness Report": creport is not None and "PENDING APPROVAL" in creport and "Tool Installation: NOT AUTHORIZED" in creport,  # CQ-014+CR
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
    print("✅ خرجات المرحلة الفرعية 11.1.11 مكتملة ومتسقة — الحالة: PROPOSED — PENDING APPROVAL (بوابة §22)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
