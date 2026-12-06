#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة الفرعية 11.1.3 — Frontend Environment Architecture
GOVSTACK NEXUS — MVB-PH11.1.3 (FE-001..018 + ADR-1131..1350)
الاستخدام: python scripts/validation/validate-phase-11.1.3.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح — وثائق + سلسلة ADR + قيود §24 + معايير القبول 20
============================================================================
"""
import subprocess  # تشغيل الفاحص المعماري وpytest فعلياً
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
PENDING = "Proposed — Pending Approval (بوابة §25)"  # حالة كل مخرجات المرحلة

FE_DOCS = [  # وثائق 11.1.3 الثماني عشرة: (المسار، المعرف، كلمات اتساق)
    ("docs/engineering/development-environment/frontend/frontend-architecture-specification.md", "MVB-PH11.1.3-FE-001", ["لا تهدف هذه المرحلة إلى بناء واجهات المستخدم أو تنفيذ خصائص المنصة، وإنما إلى تصميم البنية التقنية لبيئة تطوير Frontend", "هذه قائمة تقنية مقترحة وليست قراراً نهائياً معتمداً", "Zod", "TanStack Query", "Zustand", "Feature-Sliced Design مطبَّق فعلاً", "CSP Report-Only"]),
    ("docs/engineering/development-environment/frontend/runtime-specification.md", "MVB-PH11.1.3-FE-002", ["PENDING TECHNICAL REVIEW", "لا يتم تثبيت أي مدير إصدارات قبل مراجعة البيئة الحالية", "nvm-windows", "Volta", "Corepack", "Direct Installation"]),
    ("docs/engineering/development-environment/frontend/package-management-specification.md", "MVB-PH11.1.3-FE-003", ["سيكون pnpm مدير الحزم المقترح لمشاريع JavaScript وTypeScript داخل Monorepo", "frozen-lockfile", "2946", "عدم استخدام حزم غير موثوقة في بيئة الإنتاج", "workspace:*"]),
    ("docs/engineering/development-environment/frontend/nextjs-environment-specification.md", "MVB-PH11.1.3-FE-004", ["تطبيق Access Control في المكان الصحيح وعدم الاعتماد على إخفاء عناصر الواجهة فقط", "لا يتم اعتماد استراتيجية واحدة لجميع صفحات المنصة", "Streaming", "next.config.mjs", "transpilePackages", "pageExtensions"]),
    ("docs/engineering/development-environment/frontend/typescript-standards.md", "MVB-PH11.1.3-FE-005", ["يتم اعتماد الإعدادات بعد اختبار توافقها مع جميع التطبيقات والحزم", "noUncheckedIndexedAccess", "noPropertyAccessFromIndexSignature", "لا ينبغي الخلط بين نموذج البيانات القادم من Backend ونموذج العرض المستخدم داخل واجهة المستخدم", "Centralized Shared Types"]),
    ("docs/engineering/development-environment/frontend/styling-architecture.md", "MVB-PH11.1.3-FE-006", ["يجب ألا تتحول ملفات Tailwind إلى مصدر عشوائي لتعريف الألوان والمسافات", "Centralized Design Tokens", "Semantic Color Tokens", "Keyboard Navigation", "Screen Reader Support", "مشتقة حصراً من @nexus/design-system"]),
    ("docs/engineering/development-environment/frontend/workspace-structure.md", "MVB-PH11.1.3-FE-007", ["هذا هيكل مستهدف، وليس أمراً بإنشاء كل المجلدات الآن", "يجب مراجعة ملاءمة Feature-Sliced Design مع حدود Bounded Contexts الخاصة بالمشروع قبل اعتمادها", "Cross-Feature Workflows", "26 ملفاً"]),
    ("docs/engineering/development-environment/frontend/shared-packages-specification.md", "MVB-PH11.1.3-FE-008", ["يجب منع نسخ API Types يدوياً في أكثر من مكان عندما تكون هناك آلية موثوقة لتوليدها", "Design Tokens", "Error Normalization", "NEXT_PUBLIC_API_BASE_URL"]),
    ("docs/engineering/development-environment/frontend/api-client-specification.md", "MVB-PH11.1.3-FE-009", ["يجب ألا تعتمد واجهات المستخدم على تفاصيل Django الداخلية", "Centralized API Configuration", "Retry Policy Assessment", "File Upload Support", "/api/v1"]),
    ("docs/engineering/development-environment/frontend/internationalization-specification.md", "MVB-PH11.1.3-FE-010", ["يجب اختبار أن RTL ليس مجرد تغيير اتجاه النص، بل يشمل تخطيط المكونات والأيقونات والجداول والتنقل", "Avoid Hardcoded UI Text", "DEFAULT_LOCALE", "الافتراضي العربي", "i18next"]),
    ("docs/engineering/development-environment/frontend/environment-variables-policy.md", "MVB-PH11.1.3-FE-011", ["مراجعة متغيرات NEXT_PUBLIC_ بعناية", "عدم إرسال Private Variables إلى Browser", "عدم وضع Credentials حقيقية داخل المستودع", "فصل إعدادات Development عن Production", "لا أسرار حقيقية هنا أبداً"]),
    ("docs/engineering/development-environment/frontend/code-quality-specification.md", "MVB-PH11.1.3-FE-012", ["يجب تحديد تكلفة تشغيل كل Gate حتى لا تصبح دورة التطوير بطيئة دون داعٍ", "EditorConfig", "Build Validation", "Formatting Check"]),
    ("docs/engineering/development-environment/frontend/testing-environment-specification.md", "MVB-PH11.1.3-FE-013", ["يجب تحديد الأدوات النهائية بعد مراجعة التوافق مع Next.js وإعدادات المشروع", "هذه سيناريوهات اختبار مستهدفة، وليست دليلاً على وجود هذه الوظائف حالياً", "Visual Regression", "React Testing Library", "Arabic RTL"]),
    ("docs/engineering/development-environment/frontend/frontend-security-specification.md", "MVB-PH11.1.3-FE-014", ["Frontend Access Control لا يحل محل Backend Authorization", "يجب على Backend التحقق من صلاحيات المستخدم في كل عملية حساسة", "Content Security Policy Assessment", "Avoid Sensitive Data in Browser Storage", "Permissions-Policy"]),
    ("docs/engineering/development-environment/frontend/performance-specification.md", "MVB-PH11.1.3-FE-015", ["لا يتم وضع أهداف رقمية نهائية للأداء قبل تحديد NFRs وقياس Baseline", "Core Web Vitals", "Bundle Size", "Font Loading"]),
    ("docs/engineering/development-environment/frontend/frontend-developer-workflow.md", "MVB-PH11.1.3-FE-016", ["يجب توثيق الأوامر الفعلية بعد اعتماد الأدوات والإصدارات", "Validate Runtime", "Build Validation", "Conventional Commits", "dev-commands.ps1"]),
    ("docs/engineering/development-environment/frontend/adr-register.md", "MVB-PH11.1.3-FE-017", ["ADR-1131", "ADR-1350", "Proposed", "C-34", "D-47", "لا تعتبر ADR معتمدة إلا بعد توثيق القرار ومراجعته والموافقة عليه"]),
    ("docs/engineering/development-environment/frontend/frontend-readiness-report.md", "MVB-PH11.1.3-FE-018", ["Installation: NOT AUTHORIZED", "Configuration Changes: NOT AUTHORIZED", "السيناريوهات \"مستهدفة لا دليل وجود\"", "Secret Exposure", "بوابة §25"]),
]

ADR_STATUS = {  # حالة §20 الحرفية لكل قرار (Pending ×16 · Proposed ×4)
    1131: "Pending", 1132: "Pending", 1133: "Pending", 1134: "Proposed", 1135: "Proposed", 1136: "Pending", 1137: "Pending", 1138: "Proposed", 1139: "Proposed",
    1340: "Pending", 1341: "Pending", 1342: "Pending", 1343: "Pending", 1344: "Pending", 1345: "Pending", 1346: "Pending", 1347: "Pending", 1348: "Pending", 1349: "Pending", 1350: "Pending",
}

ADR_MAPPING = {  # خريطة القرار → الوثيقة التفصيلية (بالأسماء الفعلية)
    31: "runtime-specification.md", 32: "runtime-specification.md", 33: "package-management-specification.md", 34: "nextjs-environment-specification.md", 35: "typescript-standards.md",
    36: "styling-architecture.md", 37: "workspace-structure.md", 38: "shared-packages-specification.md", 39: "styling-architecture.md",
    40: "api-client-specification.md", 41: "api-client-specification.md", 42: "internationalization-specification.md", 43: "frontend-architecture-specification.md", 44: "frontend-architecture-specification.md",
    45: "testing-environment-specification.md", 46: "code-quality-specification.md", 47: "environment-variables-policy.md", 48: "frontend-security-specification.md", 49: "performance-specification.md", 50: "styling-architecture.md",
}

ADR_SECTIONS = [  # أقسام السلسلة الأحد عشر (الثلاثية-الأثرية كما في المراحل الموحدة)
    "## السياق",  # Context
    "## بيان المشكلة",  # Problem
    "## محددات القرار",  # Decision Drivers
    "## البدائل",  # Alternatives
    "## القرار المقترح",  # Proposed Decision
    "## العواقب",  # Consequences
    "## المخاطر",  # Risks
    "## الأثر الأمني",  # Security Impact
    "## الأثر التشغيلي",  # Operational Impact
    "## الأثر على الاختبار",  # Testing Impact
    "## حالة الاعتماد",  # Approval Status
]

TEST_FILES = [  # ملفات الاختبار الخمسة المجمدة
    "apps/backend/tests/architecture/test_layer_boundaries.py",
    "apps/backend/tests/architecture/test_module_graph.py",
    "apps/backend/tests/unit/api/test_observability.py",
    "apps/backend/tests/unit/application/test_register_user.py",
    "apps/backend/tests/unit/domain/test_user_entity.py",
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
    print("تدقيق المرحلة الفرعية 11.1.3 — Frontend Environment Architecture")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] وثائق FE الثماني عشرة ----------
    section("1) وثائق المواصفة الثماني عشرة (FE-001..018)")  # عنوان
    for rel, doc_id, keywords in FE_DOCS:  # المرور
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى
            continue  # التالي
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"ترويسة كاملة: {doc_id}", all("".join(m.split()) in squashed for m in REQUIRED_METADATA), "ترويسة ناقصة")  # الترويسة
        check(f"أقسام قياسية: {doc_id}", all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"معرف الوثيقة صحيح: {doc_id}", doc_id in content, "معرف غائب")  # المعرف
        check(f"حالة معلقة: {doc_id}", PENDING in content, "حالة خاطئة")  # البوابة §25
        check(f"اتساق المحتوى: {doc_id}", all(kw in content for kw in keywords), f"نواقص: {[k for k in keywords if k not in content]}")  # الاتساق

    # ---------- [2] سلسلة قرارات ADR-1131..1350 ----------
    section("2) سلسلة قرارات ADR-1131..1350 (الأقسام الأحد عشر + حالة §20)")  # عنوان
    for num in list(range(1131, 1140)) + list(range(1340, 1351)):  # القرارات العشرون (سلسلتان غير متصلتين)
        matches = list((ROOT / "docs/decisions").glob(f"ADR-{num}-*.md"))  # الملف بالرقم الرباعي
        check(f"موجد: ADR-{num}", len(matches) == 1, f"الحالة: {len(matches)} ملف")  # الوجود الفريد
        if not matches:  # بلا ملف
            continue  # التالي
        content = matches[0].read_text(encoding="utf-8")  # المحتوى
        name = matches[0].stem  # الاسم
        squashed = "".join(content.split())  # مقاومة التنسيق
        check(f"أقسام أحد عشر: {name}", all("".join(s.split()) in squashed for s in ADR_SECTIONS), "أقسام ناقصة")  # الأقسام
        check(f"حالة الاعتماد معلقة: {name}", PENDING in content, "حالة خاطئة")  # البوابة §25
        check(f"حالة §20 الحرفية ({ADR_STATUS[num]}): {name}", f"حالة §20 الحرفية: {ADR_STATUS[num]}" in content, "حالة غائبة")  # حالة §20
        check(f"الوثيقة التفصيلية: {name}", f"engineering/development-environment/frontend/{ADR_MAPPING[num - (1100 if num < 1200 else 1300)]}" in content, "رابط ناقص")  # الربط بFE
        check(f"الآثار الثلاثة: {name}", "Security Impact" in content and "Operational Impact" in content and "Testing Impact" in content, "أقسام غائبة")  # امتداد السلسلة
    referenced_ids = set(re.findall(r"ADR-(113[1-9]|134[0-9]|1350)(?!\d)", "".join(read(rel) or "" for rel, _, _ in FE_DOCS)))  # معرفات داخل وثائق FE
    unresolved = [aid for aid in sorted(referenced_ids) if not list((ROOT / "docs/decisions").glob(f"ADR-{aid}-*.md"))]  # غير المحلولة
    check("كل معرف ADR-113x/13xx في وثائق FE يحل لملف موجود", not unresolved, f"مفقود: {unresolved}")  # الحل
    register = read("docs/engineering/development-environment/frontend/adr-register.md") or ""  # سجل القرارات
    check("سجل FE-017 يغطي القرارات العشرين", all(f"ADR-{n}" in register for n in list(range(1131, 1140)) + list(range(1340, 1351))), "سجل ناقص")  # الاكتمال
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # السجل المركزي
    check("التسوية C-34 موثقة (معمارية الواجهة بجرد فعلي)", "C-34" in dec, "ناقصة")  # C-34
    check("المؤجل D-47 موثق (حدود §24 وNOT AUTHORIZED)", "D-47" in dec, "ناقص")  # D-47

    # ---------- [3] قيود §24 — لا إنشاء ولا تثبيت ولا تكوين ولا تعديل ----------
    section("3) قيود §24 — تصميم-وثائقي بجرد فعلي (Installation & Configuration NOT AUTHORIZED)")  # عنوان
    web_src_files = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/web/src").rglob("*") if p.is_file())  # ملفات مصدر web
    check("apps/web/src كما هي (26 ملفاً — بلا UI Components أو Authentication جديدة)", len(web_src_files) == 26, f"الحالة: {len(web_src_files)}")  # §24
    web_files = sorted(p.name for p in (ROOT / "apps/web").iterdir() if p.is_file())  # ملفات web الجذرية
    check("apps/web الجذرية كما هي (بلا next.config.ts — القائم mjs)", web_files == ["README.md", "eslint.config.mjs", "next-env.d.ts", "next.config.mjs", "package.json", "postcss.config.mjs", "tsconfig.json", "tsconfig.tsbuildinfo"], f"الحالة: {web_files}")  # §24
    next_config = (ROOT / "apps/web/next.config.mjs").read_text(encoding="utf-8")  # الإعدادات القائمة
    check("next.config.mjs كما هو (الرؤوس والترجمة والحصر)", "reactStrictMode" in next_config and "transpilePackages" in next_config and "Content-Security-Policy-Report-Only" in next_config and 'pageExtensions' in next_config, "إعدادات متغيرة")  # §24
    postcss_src = (ROOT / "apps/web/postcss.config.mjs").read_text(encoding="utf-8")  # PostCSS القائم
    check("postcss.config.mjs كما هو (Tailwind v4 CSS-first)", "@tailwindcss/postcss" in postcss_src, "إعدادات متغيرة")  # §24
    globals_css = (ROOT / "apps/web/src/styles/globals.css").read_text(encoding="utf-8")  # الرموز القائمة
    check("globals.css كما هو (@theme و@source)", "@theme" in globals_css and "@source" in globals_css and "@import" in globals_css, "رموز متغيرة")  # §24
    middleware_src = (ROOT / "apps/web/src/middleware.ts").read_text(encoding="utf-8")  # الوسيط اللغوي
    check("middleware.ts كما هو (كشف اللغة والافتراضي)", "detectLocale" in middleware_src and "DEFAULT_LOCALE" in middleware_src, "وسيط متغير")  # §24
    api_client_src = (ROOT / "apps/web/src/shared/api/api-client.ts").read_text(encoding="utf-8")  # طبقة العميل القائمة
    check("api-client.ts كما هو (NEXT_PUBLIC_API_BASE_URL ?? /api/v1)", "NEXT_PUBLIC_API_BASE_URL" in api_client_src and "/api/v1" in api_client_src, "عميل متغير")  # §24
    tsconfig_src = (ROOT / "apps/web/tsconfig.json").read_text(encoding="utf-8")  # تكوين web
    check("apps/web/tsconfig.json كما هو (الميراث المركزي)", "packages/typescript-config/nextjs.json" in tsconfig_src and "noPropertyAccessFromIndexSignature" in tsconfig_src, "تكوين متغير")  # §24
    ts_base = (ROOT / "packages/typescript-config/base.json").read_text(encoding="utf-8")  # الأساس المركزي
    check("typescript-config/base.json كما هو (strict وnoUncheckedIndexedAccess)", '"strict": true' in ts_base and '"noUncheckedIndexedAccess": true' in ts_base and '"noFallthroughCasesInSwitch": true' in ts_base, "أساس متغير")  # §24
    contract = ROOT / "packages/api-contracts/openapi/api-v1.yaml"  # العقد القائم
    check("عقد OpenAPI كما هو (api-v1.yaml غير معدل)", contract.exists() and contract.stat().st_size > 0, "عقد مفقود")  # §24
    design_files = sorted(p.name for p in (ROOT / "packages/design-system/src").iterdir())  # رموز التصميم
    check("design-system/src كما هي (الرموز الست)", design_files == ["breakpoints.ts", "colors.ts", "index.ts", "shadows.ts", "themes.ts", "typography.ts"], f"الحالة: {design_files}")  # §24
    i18n_locales = sorted(p.name for p in (ROOT / "packages/i18n/locales").iterdir())  # اللغات
    check("i18n locales كما هي (ar وen)", i18n_locales == ["ar", "en"], f"الحالة: {i18n_locales}")  # §24
    package_dirs = sorted(p.name for p in (ROOT / "packages").iterdir() if not p.name.startswith("."))  # الحزم
    check("packages كما هي (تسع حزم)", package_dirs == ["api-client", "api-contracts", "design-system", "eslint-config", "i18n", "shared-types", "typescript-config", "ui", "utilities"], f"الحالة: {package_dirs}")  # §24
    apps_dirs = sorted(p.name for p in (ROOT / "apps").iterdir())  # التطبيقات
    check("apps كما هي (ثلاثة)", apps_dirs == ["backend", "docs-site", "web"], f"الحالة: {apps_dirs}")  # §24
    package_json = (ROOT / "apps/web/package.json").read_text(encoding="utf-8")  # اعتماديات web
    no_new = ["zod", "react-hook-form", "@tanstack", "zustand", "playwright", "@testing-library"]  # مرشحون ممنوع الاعتماد
    check("لا مرشح مثبت بweb (Zod · RHF · TanStack · Zustand · Playwright)", not any(t in package_json for t in no_new), "مرشح مثبت")  # §24
    check("اعتماديات web كما هي (next ^15.1 · react ^19 · ست حزم workspace)", '"next": "^15.1.0"' in package_json and '"react": "^19.0.0"' in package_json and "workspace:*" in package_json, "اعتماديات متغيرة")  # §24
    root_pkg = (ROOT / "package.json").read_text(encoding="utf-8")  # الجذر
    check("package.json الجذري كما هو (pnpm@9.15.9 · engines)", '"packageManager": "pnpm@9.15.9"' in root_pkg and '">=20.11.0"' in root_pkg, "جذر متغير")  # §24
    lock = (ROOT / "pnpm-lock.yaml").read_text(encoding="utf-8", errors="ignore")  # القفل
    check("pnpm-lock.yaml كما هو (2946 سطراً)", lock.count("\n") == 2946, f"الحالة: {lock.count(chr(10))} سطر")  # §24
    workflows = sorted(p.name for p in (ROOT / ".github/workflows").iterdir())  # CI
    check("github/workflows كما هي (ci.yml وحيداً — لا CI/CD جديد)", workflows == ["ci.yml"], f"الحالة: {workflows}")  # §24
    ci_src = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")  # الخط القائم
    check("ci.yml كما هو (المحفزات والمهام والتثبيت)", "main, develop" in ci_src and "pnpm install --frozen-lockfile" in ci_src and 'python-version: "3.12"' in ci_src and "node-version: 20" in ci_src, "خط متغير")  # §24
    env_example = (ROOT / ".env.example").read_text(encoding="utf-8")  # القالب
    check(".env.example كما هو ([مطلوب] و[اختياري] وبلا أسرار)", "[مطلوب]" in env_example and "[اختياري]" in env_example and "لا أسرار حقيقية هنا أبداً" in env_example, "قالب متغير")  # §24
    check("لا .env فعلي بالمستودع", not (ROOT / ".env").exists(), "ملف .env موجود")  # §24
    check("لا .vscode/ منشأة (§7.3 — التصميم بلا إنشاء)", not (ROOT / ".vscode").exists(), "دليل منشأ")  # §24
    frozen_absent = [".husky", "terraform", "k8s", "staging", "uv.lock", "poetry.lock", ".github/workflows/cd.yml"]  # غيابات مجمّدة
    absent_ok = not any((ROOT / p).exists() for p in frozen_absent) and not list(ROOT.rglob("*.tf"))  # صفر ملفات جديدة
    check("لا بنية أو تثبيت جديد (k8s · terraform · CD · staging · قفل بايثون)", absent_ok, "بنية جديدة")  # §24
    precommit_src = (ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8")  # الخطافات
    check("pre-commit كما هو (الإصدارات والاستثناء)", "v5.0.0" in precommit_src and "v0.8.4" in precommit_src and "v3.1.0" in precommit_src, "خطافات متغيرة")  # §24
    pyproject = read("apps/backend/pyproject.toml") or ""  # الاعتماديات الخلفية
    new_tools = ["uv", "poetry", "mypy", "playwright", "coverage", "bandit", "safety", "drf-spectacular"]  # أدوات ممنوعة الاعتماد
    check("pyproject كما هو (بلا أدوات جديدة)", not any(t in pyproject for t in new_tools), "أداة مثبتة")  # §24
    dev_block = pyproject.split("dev = [", 1)[1].split("]", 1)[0] if "dev = [" in pyproject else ""  # كتلة dev
    dev_packages = [l for l in dev_block.splitlines() if l.strip().startswith('"')]  # البنود
    check("أدوات التطوير الثلاث كما هي", all(t in dev_block for t in ["pytest>=8.3,<9", "pytest-django>=4.9,<5", "ruff>=0.8,<1"]) and len(dev_packages) == 3, "اعتمادية جديدة")  # §24
    modules_src_all = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "apps/backend/modules").rglob("*.py"))  # نصوص الوحدات
    prod_markers = ["postgresql://", "postgres://", "ALTER TABLE", "CREATE TABLE", "AKIA", "PRIVATE KEY"]  # ممنوعات
    check("صفر سلاسل قاعدة-إنتاج أو أسرار بالوحدات", not any(m in modules_src_all for m in prod_markers), "سلسلة ممنوعة")  # §17
    module_py_count = len(list((ROOT / "apps/backend/modules").rglob("*.py")))  # الوحدات
    check("صفر تعديل كود مصدر (45 ملفاً كما هي)", module_py_count == 45, f"الحالة: {module_py_count}")  # §24
    backend_py_count = len([p for p in (ROOT / "apps/backend").rglob("*.py") if "__pycache__" not in p.parts])  # الباك إند
    check("جرد الباك إند كما هو (84 ملفاً)", backend_py_count == 84, f"الحالة: {backend_py_count}")  # §24
    mig_files = [p.name for p in (ROOT / "apps/backend/modules/identity_access/infrastructure/persistence/migrations").glob("*.py") if p.name != "__init__.py"]  # الترحيلات
    check("ملف ترحيل واحد كما هو", mig_files == ["0001_initial.py"], f"الحالة: {mig_files}")  # §24
    settings_files = sorted(p.name for p in (ROOT / "apps/backend/config/settings").glob("*.py") if p.name != "__pycache__")  # الإعدادات
    check("الإعدادات كما هي (خمسة)", settings_files == ["__init__.py", "base.py", "development.py", "production.py", "testing.py"], f"الحالة: {settings_files}")  # §24
    test_files_present = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "apps/backend/tests").rglob("*.py") if p.name != "__init__.py" and "__pycache__" not in p.parts)  # الاختبارات
    check("ملفات الاختبار الخمسة كما هي", test_files_present == sorted(TEST_FILES), f"الحالة: {len(test_files_present)} ملف")  # §24
    test_count = sum((ROOT / rel).read_text(encoding="utf-8").count("def test_") for rel in TEST_FILES if (ROOT / rel).exists())  # الدوال
    check("22 اختباراً كما هي", test_count == 22, f"الحالة: {test_count}")  # §24
    script = ROOT / "scripts/validation/validate-backend-layers.py"  # الفاحص
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=ROOT)  # التشغيل
    check("فاحص طبقات الباك إند يمر (صفر مخالفات)", result.returncode == 0, result.stdout[-120:])  # الحدود
    pytest_run = subprocess.run([sys.executable, "-m", "pytest", "--tb=short", "-q"], capture_output=True, text=True, cwd=ROOT / "apps/backend")  # الحي
    check("حزمة الاختبار المجمدة تمر حياً (22 passed)", pytest_run.returncode == 0 and "22 passed" in pytest_run.stdout, pytest_run.stdout[-160:] or pytest_run.stderr[-160:])  # §24

    # ---------- [4] السجلات والتقارير ----------
    section("4) السجلات والتقارير")  # عنوان
    vreport = read("docs/validation/phase-11.1.3-validation-report.md")  # التحقق
    creport = read("docs/reports/phase-11.1.3-completion-report.md")  # الإكمال
    check("تقرير التحقق صادر (MVB-PH11.1.3-VR)", vreport is not None, "غائب")  # التحقق
    check("تقرير الإكمال صادر (MVB-PH11.1.3-CR)", creport is not None, "غائب")  # الإكمال
    check("التقارير تحمل حالة البوابة (PENDING APPROVAL + NOT AUTHORIZED)", vreport is not None and creport is not None and "PENDING APPROVAL" in vreport and "NOT AUTHORIZED" in vreport and "PENDING APPROVAL" in creport and "NOT AUTHORIZED" in creport, "حالة ناقصة")  # §25

    # ---------- خلاصة معايير القبول (§22 — 20 بنداً) ----------
    section("خلاصة معايير القبول (§22)")  # عنوان
    def doc(rel: str) -> str:  # مساعد
        return read(rel) or ""  # المحتوى
    ac = {  # خريطة البنود العشرين (§22)
        "AC-01 نطاق الواجهة معرف": "لا تهدف هذه المرحلة إلى بناء واجهات المستخدم أو تنفيذ خصائص المنصة، وإنما إلى تصميم البنية التقنية لبيئة تطوير Frontend" in doc("docs/engineering/development-environment/frontend/frontend-architecture-specification.md"),  # FE-001
        "AC-02 استراتيجية التشغيل موثقة": "PENDING TECHNICAL REVIEW" in doc("docs/engineering/development-environment/frontend/runtime-specification.md") and "Corepack" in doc("docs/engineering/development-environment/frontend/runtime-specification.md"),  # FE-002
        "AC-03 استراتيجية الحزم معرفة": "frozen-lockfile" in doc("docs/engineering/development-environment/frontend/package-management-specification.md") and "عدم استخدام حزم غير موثوقة في بيئة الإنتاج" in doc("docs/engineering/development-environment/frontend/package-management-specification.md"),  # FE-003
        "AC-04 معمارية Next.js موثقة": "لا يتم اعتماد استراتيجية واحدة لجميع صفحات المنصة" in doc("docs/engineering/development-environment/frontend/nextjs-environment-specification.md") and "transpilePackages" in doc("docs/engineering/development-environment/frontend/nextjs-environment-specification.md"),  # FE-004
        "AC-05 معايير TS معرفة": "يتم اعتماد الإعدادات بعد اختبار توافقها مع جميع التطبيقات والحزم" in doc("docs/engineering/development-environment/frontend/typescript-standards.md") and "noUncheckedIndexedAccess" in doc("docs/engineering/development-environment/frontend/typescript-standards.md"),  # FE-005
        "AC-06 استراتيجية التنسيق موثقة": "يجب ألا تتحول ملفات Tailwind إلى مصدر عشوائي لتعريف الألوان والمسافات" in doc("docs/engineering/development-environment/frontend/styling-architecture.md") and "Centralized Design Tokens" in doc("docs/engineering/development-environment/frontend/styling-architecture.md"),  # FE-006
        "AC-07 هيكل مساحة العمل مراجع": "هذا هيكل مستهدف، وليس أمراً بإنشاء كل المجلدات الآن" in doc("docs/engineering/development-environment/frontend/workspace-structure.md") and "26 ملفاً" in doc("docs/engineering/development-environment/frontend/workspace-structure.md"),  # FE-007
        "AC-08 مسؤوليات الحزم معرفة": "يجب منع نسخ API Types يدوياً في أكثر من مكان عندما تكون هناك آلية موثوقة لتوليدها" in doc("docs/engineering/development-environment/frontend/shared-packages-specification.md"),  # FE-008
        "AC-09 استراتيجية التكامل موثقة": "يجب ألا تعتمد واجهات المستخدم على تفاصيل Django الداخلية" in doc("docs/engineering/development-environment/frontend/api-client-specification.md") and "Retry Policy Assessment" in doc("docs/engineering/development-environment/frontend/api-client-specification.md"),  # FE-009
        "AC-10 استراتيجية i18n وRTL معرفة": "يجب اختبار أن RTL ليس مجرد تغيير اتجاه النص، بل يشمل تخطيط المكونات والأيقونات والجداول والتنقل" in doc("docs/engineering/development-environment/frontend/internationalization-specification.md") and "الافتراضي العربي" in doc("docs/engineering/development-environment/frontend/internationalization-specification.md"),  # FE-010
        "AC-11 سياسة المتغيرات معرفة": "مراجعة متغيرات NEXT_PUBLIC_ بعناية" in doc("docs/engineering/development-environment/frontend/environment-variables-policy.md") and "عدم إرسال Private Variables إلى Browser" in doc("docs/engineering/development-environment/frontend/environment-variables-policy.md"),  # FE-011
        "AC-12 استراتيجية الجودة معرفة": "يجب تحديد تكلفة تشغيل كل Gate حتى لا تصبح دورة التطوير بطيئة دون داعٍ" in doc("docs/engineering/development-environment/frontend/code-quality-specification.md") and "Build Validation" in doc("docs/engineering/development-environment/frontend/code-quality-specification.md"),  # FE-012
        "AC-13 استراتيجية الاختبار معرفة": "هذه سيناريوهات اختبار مستهدفة، وليست دليلاً على وجود هذه الوظائف حالياً" in doc("docs/engineering/development-environment/frontend/testing-environment-specification.md") and "Visual Regression" in doc("docs/engineering/development-environment/frontend/testing-environment-specification.md"),  # FE-013
        "AC-14 متطلبات الأمن موثقة": "Frontend Access Control لا يحل محل Backend Authorization" in doc("docs/engineering/development-environment/frontend/frontend-security-specification.md") and "Avoid Sensitive Data in Browser Storage" in doc("docs/engineering/development-environment/frontend/frontend-security-specification.md"),  # FE-014
        "AC-15 متطلبات الأداء معرفة": "لا يتم وضع أهداف رقمية نهائية للأداء قبل تحديد NFRs وقياس Baseline" in doc("docs/engineering/development-environment/frontend/performance-specification.md") and "Core Web Vitals" in doc("docs/engineering/development-environment/frontend/performance-specification.md"),  # FE-015
        "AC-16 القرارات المعمارية مسجلة": all(f"ADR-{n}" in register for n in list(range(1131, 1140)) + list(range(1340, 1351))),  # FE-017
        "AC-17 مخاطر التوافق معرفة": "Runtime Version Conflict" in doc("docs/engineering/development-environment/frontend/frontend-readiness-report.md") and "RTL Inconsistency" in doc("docs/engineering/development-environment/frontend/frontend-readiness-report.md"),  # §23 بFE-018
        "AC-18 نطاق التنفيذ محدود صراحة": "Installation: NOT AUTHORIZED" in doc("docs/engineering/development-environment/frontend/frontend-readiness-report.md") and "Configuration Changes: NOT AUTHORIZED" in doc("docs/engineering/development-environment/frontend/frontend-readiness-report.md"),  # FE-018/§24
        "AC-19 لا تغييرات نظام غير مصرح بها": len(web_src_files) == 26 and not any(t in package_json for t in no_new) and len(web_files) == 8,  # §24 آلياً
        "AC-20 المراجعة والاعتماد مسجلان": creport is not None and "PENDING APPROVAL" in creport,  # FE-018+CR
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
    print("✅ خرجات المرحلة الفرعية 11.1.3 مكتملة ومتسقة — الحالة: PROPOSED — PENDING APPROVAL (بوابة §25)")  # نجاح
    return 0  # النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
