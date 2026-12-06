#!/usr/bin/env python3
"""
============================================================================
فاحص حدود الاعتماديات في Monorepo Workspace — GOVSTACK NEXUS
MVB-PH10.3 (WS-005 / AC-05 / WS-010) — بوابة جودة إلزامية في CI
الغرض: فحص فعلي لقواعد الحدود: اتجاه الاعتماد، منع الدوران،
       الـ Public API، ومنع الاستيراد العميق — لا مجرد توصيات نصية
الاستخدام: python scripts/validation/validate-workspace-boundaries.py   (من الجذر)
============================================================================
"""
import json  # قراءة ملفات package.json لأعضاء الـ Workspace
import re  # فحص أنماط الاستيراد العميق في المصادر
import sys  # ضبط رمز الخروج
from pathlib import Path  # المسارات الآمنة

ROOT = Path(__file__).resolve().parents[2]  # جذر المستودع (ثلاثة مستويات فوق السكربت)

# حزم الإعدادات والمحتوى المعفاة من قاعدة نقطة الدخول TS: تكشف JSON/JS إعدادات أو عقود YAML
# لا تُستهلك عبر import روتيني (استثناء موثق في WS-005 §3 وWS-003 §2)
NON_CODE_PACKAGES = {"@nexus/eslint-config", "@nexus/typescript-config", "@nexus/api-contracts"}

PASSED: list[str] = []  # الفحوصات الناجحة
FAILED: list[str] = []  # الفحوصات الفاشلة مع التفصيل

def check(name: str, ok: bool, detail: str = "") -> None:  # تسجيل نتيجة فحص
    """إضافة الفحص للقائمة المناسبة مع طباعة الرمز."""
    if ok:  # نجاح
        PASSED.append(name)  # للناجحة
        print(f"  ✓ {name}")  # علامة النجاح
    else:  # فشل
        FAILED.append(f"{name} — {detail}".strip())  # للفاشلة
        print(f"  ✗ {name} — {detail}")  # علامة الفشل والسبب

def load_members() -> dict[str, dict]:  # تحميل أعضاء الـ Workspace
    """قراءة كل عضو يطابق أنماط pnpm-workspace.yaml ويحمل package.json صالحاً."""
    ws_text = (ROOT / "pnpm-workspace.yaml").read_text(encoding="utf-8")  # محتوى التعريف
    in_packages = False  # مؤشر دخول قسم packages:
    globs: list[str] = []  # الأنماط الملتقطة
    for line in ws_text.splitlines():  # المرور على الأسطر
        stripped = line.strip()  # إزالة الفراغات
        if stripped.startswith("packages:"):  # بداية القسم
            in_packages = True  # تفعيل الالتقاط
            continue  # السطر التالي
        if in_packages and stripped.startswith("- "):  # عنصر نمط
            globs.append(stripped[2:].strip().strip('"').strip("'"))  # استخراج النمط
        elif in_packages and stripped and not stripped.startswith("#") and not stripped.startswith("- "):  # نهاية القسم
            in_packages = False  # إيقاف الالتقاط
    members: dict[str, dict] = {}  # خريطة الاسم -> بيانات العضو
    for glob in globs:  # المرور على كل نمط
        base = glob.split("/*")[0]  # المجلد الأب للنمط (apps أو packages)
        for member_dir in sorted((ROOT / base).glob("*")):  # كل مجلد فرعي
            pkg_file = member_dir / "package.json"  # ملف العضوية
            if not pkg_file.exists():  # بلا package.json = ليس عضواً (قاعدة العضوية WS-001 §3)
                continue  # تجاهل
            data = json.loads(pkg_file.read_text(encoding="utf-8"))  # بيانات العضو
            members[data["name"]] = {  # التسجيل بالاسم الفريد
                "dir": member_dir,  # المسار
                "data": data,  # البيانات الكاملة
                "kind": "app" if base == "apps" else "package",  # نوع العضو
            }  # نهاية التسجيل
    return members  # إرجاع الخريطة

def internal_deps(name: str, member: dict, members: dict) -> list[str]:  # الاعتماديات الداخلية
    """استخراج اعتماديات العضو التي تشير لأعضاء آخرين في نفس الـ Workspace."""
    deps = {**member["data"].get("dependencies", {}), **member["data"].get("devDependencies", {})}  # كل الاعتماديات
    return [d for d in deps if d in members and d != name]  # الداخلية فقط (دون الذات)

def detect_cycles(members: dict) -> list[list[str]]:  # كاشف الدوران (AC-05)
    """DFS كلاسيكي على رسم الاعتماديات الداخلية لإيجاد الدورات."""
    graph = {name: internal_deps(name, m, members) for name, m in members.items()}  # بناء الرسم
    WHITE, GRAY, BLACK = 0, 1, 2  # حالات العقد أثناء المسح
    color = {n: WHITE for n in graph}  # كل العقد بيضاء ابتداءً
    cycles: list[list[str]] = []  # الدورات المكتشفة

    def dfs(node: str, path: list[str]) -> None:  # المسح العميق
        """زيارة عقدة وتتبع المسار لكشف العودة لعقدة قيد المعالجة."""
        color[node] = GRAY  # تمييز العقدة قيد المعالجة
        path.append(node)  # إضافتها للمسار الحالي
        for dep in graph.get(node, []):  # المرور على اعتمادياتها
            if color[dep] == GRAY:  # عقدة رمادية = دورة مكتشفة
                idx = path.index(dep)  # بداية الدورة في المسار
                cycles.append(path[idx:] + [dep])  # حفظ الدورة كاملة
            elif color[dep] == WHITE:  # عقدة جديدة
                dfs(dep, path)  # مسحها
        path.pop()  # إزالة العقدة من المسار عند الرجوع
        color[node] = BLACK  # إنهاء معالجتها نهائياً

    for node in graph:  # مسح كل العقد
        if color[node] == WHITE:  # غير مزارة بعد
            dfs(node, [])  # ابدأ المسح منها
    return cycles  # قائمة الدورات (فارغة = سليم)

def scan_deep_imports(members: dict) -> list[str]:  # فاحص الاستيراد العميق
    """مسح مصادر الأعضاء: استيراد src داخلي من حزمة أخرى، أو هروب نسبي خارج جذر العضو."""
    violations: list[str] = []  # قائمة المخالفات (عضو: ملف: نمط)
    deep_pkg = re.compile(r"""from\s+["']@nexus/[A-Za-z0-9-]+/src/""")  # نمط الاستيراد الداخلي للمصدر
    escape_rel = re.compile(r"""from\s+["'](\.\./){3,}""")  # هروب نسبي يتجاوز جذر العضو (3 مستويات فأكثر)
    import_export = re.compile(r"""(?:from|import)\s+["']""")  # أي عبارة استيراد/تصدير للفحص النسبي
    for name, member in members.items():  # المرور على الأعضاء
        src_root = member["dir"] / "src"  # جذر المصدر
        if member["kind"] == "app":  # التطبيق: مصادره في src أيضاً
            src_root = member["dir"] / "src"  # نفس البنية
        if not src_root.exists():  # بلا مصدر (حزمة إعدادات مثل typescript-config)
            continue  # تجاهل
        for src_file in src_root.rglob("*"):  # كل ملفات المصدر بعمق
            if src_file.suffix not in {".ts", ".tsx", ".js", ".mjs"}:  # امتدادات المصدر فقط
                continue  # التالي
            content = src_file.read_text(encoding="utf-8", errors="ignore")  # المحتوى
            rel = src_file.relative_to(ROOT)  # المسار النسبي للتقرير
            if deep_pkg.search(content):  # استيراد داخلي عبر src حزمة أخرى
                violations.append(f"{rel}: استيراد عميق عبر /src/ (يمنع — الـ Public API فقط)")  # تسجيل
            for m in import_export.finditer(content):  # فحص الهروب النسبي عند كل عبارة استيراد
                tail = content[m.end():m.end() + 60]  # المقطع الذي يلي عبارة الاستيراد
                if escape_rel.match(tail):  # هروب يتجاوز الجذر
                    violations.append(f"{rel}: هروب نسبي خارج جذر العضو (يمنع)")  # تسجيل
    return violations  # قائمة المخالفات (فارغة = سليم)

def main() -> int:  # الدالة الرئيسية للفحص
    """تنفيذ مجموعات الفحص الخمس وإرجاع رمز الخروج."""
    print("=" * 64)  # فاصل علوي
    print("فاحص حدود الاعتماديات — Workspace Boundaries (MVB-PH10.3)")  # العنوان
    print("=" * 64)  # فاصل سفلي

    members = load_members()  # تحميل الأعضاء فعلياً
    print(f"\nأعضاء الـ Workspace المكتشفون: {len(members)}")  # ملخص العضوية

    # ---------- [1] سلامة العضوية والأسماء ----------
    print("\n[1] سلامة العضوية والأسماء الفريدة:")  # عنوان
    names = list(members.keys())  # الأسماء
    check("كل عضو يحمل اسم @nexus/* فريداً", len(names) == len(set(names)) and all(n.startswith("@nexus/") for n in names), f"الأسماء: {names}")  # WS-004 متطلب 1
    check("عدد الأعضاء متسق (10 أعضاء JS/TS)", len(members) == 10, f"المكتشف: {len(members)}")  # web + 9 حزم

    # ---------- [2] اتجاه الاعتماد (القاعدة 2) ----------
    print("\n[2] اتجاه الاعتماد — الحزم لا تعتمد التطبيقات:")  # عنوان
    direction_violations = [  # حصر المخالفات
        f"{pkg_name} → {dep}"  # نص المخالفة
        for pkg_name, m in members.items()  # المرور على الأعضاء
        if m["kind"] == "package"  # الحزم فقط
        for dep in internal_deps(pkg_name, m, members)  # اعتمادياتها الداخلية
        if members[dep]["kind"] == "app"  # الاعتماد على تطبيق ممنوع
    ]  # نهاية الحصر
    check("لا حزمة تعتمد تطبيقاً", not direction_violations, f"مخالفات: {direction_violations}")  # القاعدة 2

    # ---------- [3] منع الدوران (القاعدة 3 — AC-05) ----------
    print("\n[3] منع الاعتماديات الدائرية (DFS):")  # عنوان
    cycles = detect_cycles(members)  # الكشف الفعلي
    check("لا دورات في رسم الاعتماديات الداخلية", not cycles, f"دورات: {cycles}")  # القاعدة 3

    # ---------- [4] الـ Public API (القاعدة 5 / WS-004 متطلب 4-5) ----------
    print("\n[4] الـ Public API لكل حزمة:")  # عنوان
    for pkg_name, m in sorted(members.items()):  # المرور على الحزم
        if m["kind"] != "package":  # التطبيقات خارج هذا الفحص
            continue  # التالي
        data = m["data"]  # البيانات
        has_entry = bool(data.get("main") or data.get("types"))  # نقطة دخول معلنة
        is_non_code = pkg_name in NON_CODE_PACKAGES  # حزمة إعدادات/محتوى معفاة
        has_index = (m["dir"] / "src" / "index.ts").exists()  # باريل المصدر
        ok = (has_entry and has_index) or is_non_code  # شرط الاكتمال (كود: دخول+باريل / غير كود: معفى)
        check(f"Public API: {pkg_name}", ok, "نقطة الدخول أو الباريل ناقصة (غير معفاة)")  # تسجيل لكل حزمة

    # ---------- [5] الاستيراد العميق والهروب النسبي (القاعدة 5) ----------
    print("\n[5] منع الاستيراد العميق والهروب خارج الجذر:")  # عنوان
    deep_violations = scan_deep_imports(members)  # المسح الفعلي
    check("لا استيراد عميق عبر /src/ ولا هروب نسبي", not deep_violations, f"مخالفات: {deep_violations[:4]}")  # القاعدة 5

    # ---------- الخلاصة ----------
    print("\n" + "=" * 64)  # فاصل
    print(f"النتيجة: نجح {len(PASSED)} فحصاً | فشل {len(FAILED)} فحصاً")  # الرقم
    if FAILED:  # الإخفاقات
        print("\nالإخفاقات:")  # العنوان
        for item in FAILED:  # طباعة
            print(f"  - {item}")  # سطر
        return 1  # فشل
    print("✅ حدود الاعتماديات سليمة — الاتجاه والاتجاه المعاكس والدوران والـ API كلها متوافقة")  # نجاح
    return 0  # رمز نجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل وإرجاع
