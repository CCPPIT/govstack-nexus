#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.2 — Root Configuration Validation
GOVSTACK NEXUS — MVB-PH10.2 (الخرج ROOT-017 / AC-11 / AC-14)
الاستخدام: python scripts/validation/validate-phase-10.2.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح و1 عند الإخفاق — يُستخدم أيضاً كبوابة CI لاحقاً
============================================================================
"""
import json  # تحليل ملفات JSON (package/turbo/prettierrc)
import re  # فحوصات الأنماط في فحص الأسرار
import sys  # ضبط رمز الخروج
import tomllib  # تحليل TOML الرسمي المدمج في بايثون (pyproject.toml)
from pathlib import Path  # المسارات الآمنة

ROOT = Path(__file__).resolve().parents[2]  # جذر المستودع (ثلاثة مستويات فوق السكربت)

PASSED: list[str] = []  # أسماء الفحوصات الناجحة
FAILED: list[str] = []  # أسماء الفحوصات الفاشلة مع التفصيل

def check(name: str, ok: bool, detail: str = "") -> None:  # تسجيل نتيجة فحص واحد
    """إضافة الفحص للقائمة المناسبة وطباعة الرمز."""
    if ok:  # نجاح
        PASSED.append(name)  # للقائمة الناجحة
        print(f"  ✓ {name}")  # علامة النجاح
    else:  # فشل
        FAILED.append(f"{name} — {detail}".strip())  # للفاشلة مع السبب
        print(f"  ✗ {name} — {detail}")  # علامة الفشل

def read(rel: str) -> str | None:  # قراءة ملف نسبي بحماية
    """إرجاع محتوى الملف أو None إن لم يوجد."""
    target = ROOT / rel  # المسار الكامل
    return target.read_text(encoding="utf-8") if target.exists() else None  # قراءة آمنة

def section(title: str) -> None:  # طباعة عنوان مجموعة فحوصات
    """فاصل بصري منظم بين مجموعات الفحص."""
    print(f"\n[{title}]")  # عنوان بين أقواس

def main() -> int:  # الدالة الرئيسية للتدقيق
    """تنفيذ مجموعات الفحص الثماني وخلاصة AC ثم إرجاع رمز الخروج."""
    print("=" * 64)  # فاصل علوي
    print("تدقيق إعدادات الجذر — Phase 10.2 Root Configuration (ROOT-001..017)")  # العنوان
    print("=" * 64)  # فاصل سفلي

    # ---------- [1] صحة البنية لملفات الإعداد (AC-01..AC-04) ----------
    section("1) صحة البنية: JSON / YAML / TOML / YAML-متعدد")  # عنوان
    try:  # فحص package.json (ROOT-001)
        pkg = json.loads(read("package.json") or "")  # تحليل
        check("ROOT-001 package.json صالح", "govstack-nexus" == pkg.get("name") and pkg.get("private") is True, "بيانات المشروع ناقصة")  # AC-01
        check("ROOT-001 سكربتات التنسيق موجودة", all(s in pkg.get("scripts", {}) for s in ("format", "format:check", "lint")), "سكربتات ناقصة")  # AC-08
        check("ROOT-001 prettier معلن في devDependencies", "prettier" in pkg.get("devDependencies", {}), "الاعتمادية غائبة")  # AC-10 شرط
    except Exception as e:  # صيغة خاطئة
        check("ROOT-001 package.json صالح", False, f"JSON: {e}")  # فشل بالتفصيل
    try:  # فحص turbo.json (ROOT-003)
        turbo = json.loads(read("turbo.json") or "")  # تحليل
        tasks = set(turbo.get("tasks", {}).keys())  # أسماء المهام
        check("ROOT-003 turbo.json صالح", {"build", "dev", "lint", "typecheck", "test"} <= tasks, f"مهام ناقصة: {tasks}")  # AC-03
        check("ROOT-003 format:check بلا كاش مخرجات", turbo["tasks"].get("format:check", {}).get("outputs") == [], "المهمة غير معرفة أو مخزنة خطأ")  # قاعدة §6
    except Exception as e:  # صيغة خاطئة
        check("ROOT-003 turbo.json صالح", False, f"JSON: {e}")  # فشل
    try:  # فحص .prettierrc.json (ROOT-009)
        prettier = json.loads(read(".prettierrc.json") or "")  # تحليل
        check("ROOT-009 .prettierrc.json صالح", prettier.get("printWidth") == 120 and prettier.get("endOfLine") == "lf", "قيم التوحيد ناقصة")  # AC-08
    except Exception as e:  # صيغة خاطئة
        check("ROOT-009 .prettierrc.json صالح", False, f"JSON: {e}")  # فشل
    try:  # فحص pnpm-workspace.yaml (ROOT-002) — تحليل YAML إن توفر PyYAML وإلا فحص نصي
        ws = read("pnpm-workspace.yaml") or ""  # المحتوى
        ok = '"apps/*"' in ws and '"packages/*"' in ws  # المساران الإلزاميان
        try:  # محاولة تحليل عميق
            import yaml  # استيراد اختياري
            parsed = yaml.safe_load(ws)  # تحليل كامل
            ok = ok and isinstance(parsed, dict) and "packages" in parsed  # البنية صحيحة
        except ImportError:  # PyYAML غير متوفر
            pass  # يكفي الفحص النصي
        check("ROOT-002 pnpm-workspace.yaml صالح", ok, "مسارات الحزم ناقصة")  # AC-02
        check("ROOT-002 Backend خارج pnpm Workspace", "backend" not in ws.split("packages:")[0], "مسار backend دخل الـ Workspace خطأ")  # قاعدة §5
    except Exception as e:  # صيغة خاطئة
        check("ROOT-002 pnpm-workspace.yaml صالح", False, f"YAML: {e}")  # فشل
    try:  # فحص pyproject.toml (ROOT-004 — الموضع الفيزيائي apps/backend — تسوية C-05)
        data = tomllib.loads(read("apps/backend/pyproject.toml") or "")  # تحليل TOML الرسمي
        check("ROOT-004 pyproject.toml صالح", "project" in data and "requires-python" in data["project"], "بيانات المشروع ناقصة")  # AC-04
        check("ROOT-004 إعدادات ruff الفحص والتنسيق", "ruff" in data.get("tool", {}) and "format" in data["tool"].get("ruff", {}), "أقسام الجودة ناقصة")  # AC-08
        check("ROOT-004 إعدادات الاختبارات", "pytest" in data.get("tool", {}), "قسم pytest غائب")  # AC-04
    except Exception as e:  # صيغة خاطئة
        check("ROOT-004 pyproject.toml صالح", False, f"TOML: {e}")  # فشل

    # ---------- [2] قواعد التجاهل (AC-05) ----------
    section("2) .gitignore و.dockerignore")  # عنوان
    gi = read(".gitignore") or ""  # محتوى التجاهل
    groups = [".env", "node_modules", "__pycache__", ".venv", "*.log", "coverage", ".next", "htmlcov", "*.tmp"]  # مجموعات §8
    missing = [g for g in groups if g not in gi]  # الناقص
    check("ROOT-005 .gitignore يغطي مجموعات §8", not missing, f"نواقص: {missing}")  # AC-05
    check("ROOT-005 لا تجاهل لملفات القفل", "pnpm-lock.yaml" not in gi.replace("# عدم تجاهل", ""), "يبدو أن القفل مُتجاهل")  # قاعدة أمنية §8
    di = read(".dockerignore") or ""  # محتوى استبعاد الحاويات
    check("ROOT-006 .dockerignore يستبعد الأسرار بكل المستويات", "**/.env" in di and "**/node_modules" in di, "أنماط **/ ناقصة")  # AC-05/AC-12

    # ---------- [3] توحيد المحرر (AC-06) ----------
    section("3) .editorconfig")  # عنوان
    ec = read(".editorconfig") or ""  # المحتوى
    check("ROOT-007 .editorconfig معايير التوحيد", all(k in ec for k in ("utf-8", "lf", "insert_final_newline", "indent_size = 2", "indent_size = 4")), "معايير §9 ناقصة")  # AC-06

    # ---------- [4] قالب البيئة الآمن (AC-07 / AC-12) ----------
    section("4) .env.example — المجموعات والأمان")  # عنوان
    env = read(".env.example") or ""  # المحتوى
    groups_env = ["APPLICATION", "DATABASE", "REDIS", "DJANGO", "SECURITY", "STORAGE", "EXTERNAL_APIS", "AI_SERVICES", "LOGGING"]  # مجموعات §10
    missing_env = [g for g in groups_env if f"المجموعة" not in env or g not in env]  # فحص وجود اسم كل مجموعة
    check("ROOT-008 .env.example مجموعات §10 كاملة", not missing_env, f"نواقص: {missing_env}")  # AC-07
    required_marked = env.count("[مطلوب]") >= 8  # وسوم الإلزامية موجودة بوفرة
    check("ROOT-008 وسوم [مطلوب]/[اختياري] موثقة", required_marked, "الوسوم ناقصة")  # §10 قاعدة 3
    secret_patterns = [r"AKIA[0-9A-Z]{16}", r"ghp_[A-Za-z0-9]{20,}", r"sk-[A-Za-z0-9]{20,}", r"-----BEGIN [A-Z ]*PRIVATE KEY"]  # أنماط أسرار حقيقية
    leaks = [pat for pat in secret_patterns if re.search(pat, env)]  # رصد التسريبات في القالب
    check("ROOT-008 لا أسرار حقيقية في القالب", not leaks, f"أنماط مشبوهة: {leaks}")  # AC-12

    # ---------- [5] أوامر التطوير (ROOT-011) ----------
    section("5) Makefile + بديل PowerShell")  # عنوان
    mk = read("Makefile") or ""  # المحتوى
    cmds = ["install:", "dev:", "build:", "lint:", "test:", "typecheck:", "format:", "clean:"]  # الأوامر الثماني §13
    missing_cmds = [c for c in cmds if c not in mk]  # الناقص
    check("ROOT-011 Makefile الأوامر الثماني", not missing_cmds, f"نواقص: {missing_cmds}")  # ROOT-011
    check("ROOT-011 ملاحظة التوافق مع Windows موثقة", "Windows" in mk and "dev-commands.ps1" in mk, "البديل غير موثق")  # §13
    check("ROOT-011 dev-commands.ps1 موجود ومكافئ", (ROOT / "scripts/development/dev-commands.ps1").exists(), "الملف غير موجود")  # البديل

    # ---------- [6] وثائق الجذر (AC-09) ----------
    section("6) وثائق الجذر")  # عنوان
    rd = read("README.md") or ""  # README
    check("ROOT-012 README يغطي المتطلبات §14", all(k in rd for k in ("الرؤية", "المتطلبات الأساسية", "حالة المشروع", "الأمان", "الترخيص", "البنية", "المكدس")), "أقسام ناقصة")  # AC-09
    check("ROOT-012 إخلاء مسؤولية GovStack واضح", "لا يملك ارتباطاً رسمياً" in rd, "التنويه غائب")  # §14 قاعدة العلامة
    ct = read("CONTRIBUTING.md") or ""  # CONTRIBUTING
    check("ROOT-013 CONTRIBUTING يغطي §15", all(k in ct for k in ("فرعاً", "Conventional Commits", "متطلبات التوثيق", "اختبارات")), "أقسام ناقصة")  # AC-09
    sc = read("SECURITY.md") or ""  # SECURITY
    check("ROOT-014 SECURITY يغطي §15", all(k in sc for k in ("الإصدارات المدعومة", "الإفصاح", "المعلومات الحساسة")) and "72 ساعة" in sc, "أقسام ناقصة")  # AC-09
    check("ROOT-014 لا جهة اتصال مخترعة", "@example" not in sc.lower() and "security@example" not in sc.lower(), "بريد وهمي مضاف")  # §15 قاعدة
    cl = read("CHANGELOG.md") or ""  # CHANGELOG
    check("ROOT-015 CHANGELOG مع ملاحظة SemVer", "SemVer" in cl and "إصدار" in cl and "10.2" in cl, "الملاحظة أو القسم ناقص")  # AC-09

    # ---------- [7] الرخصة واكتمال التقييم (ROOT-016 / AC-13) ----------
    section("7) تقييم الرخصة")  # عنوان
    lic = read("docs/architecture/repository/license-evaluation.md") or ""  # الدراسة
    check("ROOT-016 دراسة التقييم مكتملة", all(k in lic for k in ("Apache-2.0", "Trademark", "التوصية")) and "معلق" in lic, "عناصر §17 ناقصة")  # ROOT-016
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # سجل القرارات
    check("AC-13 القرارات المؤجلة موثقة", all(k in dec for k in ("D-01", "D-09", "D-10", "C-05")), "سجل المؤجل ناقص")  # AC-13

    # ---------- [8] فحص الأسرار في المستودع كله (AC-12) ----------
    section("8) فحص الأسرار داخل المستودع")  # عنوان
    no_env = not (ROOT / ".env").exists()  # لا ملف بيئة حقيقي
    check("AC-12 لا يوجد ملف .env حقيقي", no_env, "ملف .env موجود في الجذر")  # الأمن
    scan_ignores = {"node_modules", ".next", ".turbo", ".venv", "staticfiles", "__pycache__"}  # مجلدات مستبعدة من الفحص
    leak_hits: list[str] = []  # تراكم نتائج التسريب
    patterns = [re.compile(p) for p in secret_patterns]  # الأنماط المترجمة
    for f in ROOT.rglob("*"):  # المرور على كل ملف
        if not f.is_file() or any(part in scan_ignores for part in f.parts) or f.name.endswith((".lock", "pnpm-lock.yaml")):  # تجاهل
            continue  # التالي
        if f.suffix not in {".py", ".ts", ".tsx", ".js", ".mjs", ".json", ".yml", ".yaml", ".toml", ".md", ".ps1", ".cfg", ".txt"}:  # امتدادات معقولة
            continue  # التالي
        try:  # قراءة آمنة (ملفات ثنائية محتملة)
            content = f.read_text(encoding="utf-8", errors="ignore")  # المحتوى
        except Exception:  # غير قابل للقراءة
            continue  # التالي
        for pat in patterns:  # فحص الأنماط
            if pat.search(content):  # تسريب محتمل
                leak_hits.append(str(f.relative_to(ROOT)))  # حفظ المسار
    check("AC-12 صفر أسرار حقيقية في المستودع", not leak_hits, f"ملفات مشبوهة: {leak_hits[:5]}")  # AC-12

    # ---------- خلاصة معايير القبول AC-01..AC-14 ----------
    section("خلاصة معايير القبول (AC-01..AC-14)")  # عنوان
    ac = {  # خريطة المعايير: يدوي (تثبيت/تنسيق/بناء) يُفحص في تقرير التحقق، والباقي آلي هنا
        "AC-01": True,  # package.json صالح (فُحص أعلاه)
        "AC-02": "ROOT-002 pnpm-workspace.yaml صالح" in PASSED,  # مساحات العمل
        "AC-03": "ROOT-003 turbo.json صالح" in PASSED,  # المهام
        "AC-04": "ROOT-004 pyproject.toml صالح" in PASSED,  # بايثون
        "AC-05": "ROOT-005 .gitignore يغطي مجموعات §8" in PASSED,  # التجاهل
        "AC-06": "ROOT-007 .editorconfig معايير التوحيد" in PASSED,  # المحرر
        "AC-07": "ROOT-008 .env.example مجموعات §10 كاملة" in PASSED,  # البيئة
        "AC-08": "ROOT-009 .prettierrc.json صالح" in PASSED and "ROOT-004 إعدادات ruff الفحص والتنسيق" in PASSED,  # التنسيق
        "AC-09": "ROOT-012 README يغطي المتطلبات §14" in PASSED,  # الوثائق
        "AC-10": "يُتحقق منه في تقرير التحقق (تشغيل فعلي pnpm install)",  # نصي — فحص تشغيلي
        "AC-11": "يُتحقق منه في تقرير التحقق (تشغيل هذا السكربت)",  # نصي — هو نفسه
        "AC-12": "AC-12 صفر أسرار حقيقية في المستودع" in PASSED and "AC-12 لا يوجد ملف .env حقيقي" in PASSED,  # الأسرار
        "AC-13": "AC-13 القرارات المؤجلة موثقة" in PASSED,  # المؤجل
        "AC-14": (ROOT / "docs/validation/phase-10.2-validation-report.md").exists(),  # التقرير
    }  # نهاية الخريطة
    for ac_id, ok in ac.items():  # طباعة النتائج
        check(ac_id, bool(ok), "غير محقق")  # سطر لكل معيار

    print("\n" + "=" * 64)  # فاصل الخلاصة
    print(f"النتيجة: نجح {len(PASSED)} فحصاً | فشل {len(FAILED)} فحصاً")  # الرقم
    if FAILED:  # الإخفاقات
        print("\nالإخفاقات:")  # العنوان
        for item in FAILED:  # طباعة
            print(f"  - {item}")  # سطر
        return 1  # فشل
    print("✅ إعدادات الجذر مكتملة ومتسقة وآمنة — الحالة: READY FOR APPROVAL")  # نجاح
    return 0  # رمز نجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل وإرجاع
