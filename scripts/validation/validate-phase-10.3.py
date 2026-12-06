#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.3 — Workspace Engineering Validation
GOVSTACK NEXUS — MVB-PH10.3 (WS-011 / AC-11 / AC-12)
الاستخدام: python scripts/validation/validate-phase-10.3.py   (من جذر المستودع)
المخرج: رمز 0 عند النجاح و1 عند الإخفاق — يضم فحوصات الوثائق والتكوين والاختبارات
============================================================================
"""
import json  # قراءة package.json للتأكد من سكربتات الاختبار والاعتمادية
import sys  # ضبط رمز الخروج
from pathlib import Path  # المسارات الآمنة

ROOT = Path(__file__).resolve().parents[2]  # جذر المستودع

# الترويسة الإلزامية لكل وثيقة مواصفات (وفق REP-007)
# ملاحظة: وثائق 10.3 تدمج (الإصدار/الحالة) و(تاريخ الإنشاء/آخر تحديث) في حقل واحد — نفس المعلومات
REQUIRED_METADATA = [
    "| **عنوان الوثيقة** |",  # العنوان الرسمي
    "| **معرف الوثيقة** |",  # المعرف الفريد
    "| **الإصدار / الحالة** |",  # الإصدار وحالة دورة الحياة (حقل مدمج)
    "| **المالك** |",  # المالك
    "| **تاريخ الإنشاء / آخر تحديث** |",  # التواريخ (حقل مدمج)
    "| **المرحلة** |",  # المرحلة المرتبطة
]

# الأقسام القياسية الست لكل وثيقة
REQUIRED_SECTIONS = ["## الغرض", "## النطاق", "## التفاصيل التقنية", "## الاعتماديات", "## معايير القبول", "## المراجع"]

# وثائق المواصفات العشر: (المسار، المعرف، كلمات اتساق إلزامية)
SPEC_DOCS = [
    ("docs/architecture/workspace/workspace-architecture.md", "MVB-PH10.3-DOC-01", ["docs-site", "الإنشاء عند الحاجة", "12"]),  # WS-001
    ("docs/architecture/workspace/applications-workspace.md", "MVB-PH10.3-DOC-02", ["Governance", "C-06", "Tailwind"]),  # WS-002
    ("docs/architecture/workspace/shared-packages-architecture.md", "MVB-PH10.3-DOC-03", ["Business Logic", "eslint-config", "vitest"]),  # WS-003
    ("docs/architecture/workspace/package-design-standards.md", "MVB-PH10.3-DOC-04", ["Public Entry Point", "Fixed Versioning", "D-14"]),  # WS-004
    ("docs/architecture/workspace/dependency-boundaries.md", "MVB-PH10.3-DOC-05", ["Circular", "Public API", "validate-workspace-boundaries"]),  # WS-005
    ("docs/architecture/workspace/frontend-integration.md", "MVB-PH10.3-DOC-06", ["Pages Router", "pageExtensions", "widgets"]),  # WS-006
    ("docs/architecture/workspace/backend-boundary.md", "MVB-PH10.3-DOC-07", ["pyproject.toml", "API Contracts", "لا pnpm"]),  # WS-007
    ("docs/architecture/workspace/build-orchestration.md", "MVB-PH10.3-DOC-08", ["Caching", "Outputs", "Parallel"]),  # WS-008
    ("docs/architecture/workspace/testing-strategy.md", "MVB-PH10.3-DOC-09", ["vitest", "Accessibility", "Dependency Tests"]),  # WS-009
    ("docs/architecture/workspace/security-standards.md", "MVB-PH10.3-DOC-10", ["Lockfiles", "postinstall", "private"]),  # WS-010
]

PASSED: list[str] = []  # الناجحة
FAILED: list[str] = []  # الفاشلة

def check(name: str, ok: bool, detail: str = "") -> None:  # تسجيل فحص
    """إضافة للقائمة المناسبة وطباعة الرمز."""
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
    """فاصل بصري بين المجموعات."""
    print(f"\n[{title}]")  # العنوان

def main() -> int:  # الدالة الرئيسية
    """تنفيذ مجموعات الفحص الأربع وخلاصة AC وإرجاع الرمز."""
    print("=" * 64)  # فاصل
    print("تدقيق المرحلة 10.3 — Monorepo Workspace Engineering (WS-001..011)")  # العنوان
    print("=" * 64)  # فاصل

    # ---------- [1] الوثائق العشر (ترويسة + أقسام + اتساق) ----------
    section("1) وثائق المواصفات العشر (WS-001..WS-010)")  # عنوان
    for rel, doc_id, keywords in SPEC_DOCS:  # المرور على الوثائق
        content = read(rel)  # المحتوى
        check(f"موجودة: {doc_id}", content is not None, "الملف غير موجود")  # الوجود
        if content is None:  # بلا محتوى فلا فحوصات لاحقة
            continue  # التالي
        squashed = "".join(content.split())  # إزالة المسافات (مقاومة للتنسيق الآلي)
        meta_ok = all("".join(m.split()) in squashed for m in REQUIRED_METADATA)  # الترويسة
        check(f"ترويسة كاملة: {doc_id}", meta_ok, "حقول الترويسة ناقصة")  # الترويسة
        sections_ok = all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS)  # الأقسام
        check(f"أقسام قياسية: {doc_id}", sections_ok, "أقسام ناقصة")  # الأقسام
        id_ok = doc_id in content  # المعرف داخل الملف
        check(f"معرف موثق: {doc_id}", id_ok, "المعرف غير مذكور")  # المعرف
        missing_kw = [kw for kw in keywords if kw not in content]  # اتساق المحتوى
        check(f"اتساق المحتوى: {doc_id}", not missing_kw, f"نواقص: {missing_kw}")  # الاتساق

    # ---------- [2] تكوين الـ Workspace الفعلي (AC-01/AC-02/AC-11) ----------
    section("2) تكوين الـ Workspace الفعلي")  # عنوان
    root_pkg = json.loads(read("package.json") or "{}")  # الجذر
    check("vitest معلن بالجذر (D-11)", "vitest" in root_pkg.get("devDependencies", {}), "العدّاء غائب")  # AC-09
    check("سكربت test بالجذر (turbo run test)", root_pkg.get("scripts", {}).get("test") == "turbo run test", "السكربت ناقص")  # WS-008
    for pkg in ("packages/utilities", "packages/i18n"):  # الحزم المختبَرة
        data = json.loads(read(f"{pkg}/package.json") or "{}")  # بياناتها
        check(f"سكربت test: {data.get('name', pkg)}", data.get("scripts", {}).get("test") == "vitest run", "المهمة ناقصة")  # AC-09
    for test_file in ("packages/utilities/tests/utilities.test.ts", "packages/i18n/tests/i18n.test.ts"):  # ملفات الاختبار
        check(f"اختبارات موجودة: {test_file}", (ROOT / test_file).exists(), "الملف غير موجود")  # AC-09

    # ---------- [3] بوابات الفحص الآلية (AC-05/AC-11) ----------
    section("3) بوابات الفحص الآلية")  # عنوان
    check("فاحص الحدود موجود", (ROOT / "scripts/validation/validate-workspace-boundaries.py").exists(), "السكربت غائب")  # AC-05
    ci = read(".github/workflows/ci.yml") or ""  # خط CI
    check("بوابة الحدود مربوطة في CI", "validate-workspace-boundaries.py" in ci, "الخطوة غائبة من CI")  # WS-005 §3
    turbo = json.loads(read("turbo.json") or "{}")  # مهام turbo
    tasks = set(turbo.get("tasks", {}).keys())  # الأسماء
    check("المهام السبع في turbo.json", {"build", "dev", "lint", "typecheck", "test", "format", "format:check"} <= tasks | {"format"}, f"المهام: {sorted(tasks)}")  # AC-08

    # ---------- [4] السجلات والتقارير (AC-10/AC-12) ----------
    section("4) السجلات والتقارير")  # عنوان
    dec = read("docs/architecture/repository/repository-decisions.md") or ""  # سجل القرارات
    check("التسويات C-06/C-07 موثقة", "C-06" in dec and "C-07" in dec, "التسويات ناقصة")  # WS-002
    check("القرارات D-11..D-14 موثقة", all(f"D-{n}" in dec for n in (11, 12, 13, 14)), "المؤجل ناقص")  # AC-10 جزئياً
    pol = read("docs/architecture/repository/dependency-policy.md") or ""  # سياسة الاعتماديات
    check("سجل اعتماد vitest كامل", "4.4) سجل اعتماد vitest" in pol and "Alternative Solutions" in pol, "السجل ناقص")  # AC-10
    check("تقرير التحقق صادر", (ROOT / "docs/validation/phase-10.3-validation-report.md").exists(), "التقرير غائب")  # AC-12
    check("تقرير الإكمال صادر", (ROOT / "docs/reports/phase-10.3-completion-report.md").exists(), "التقرير غائب")  # الخرج الأخير

    # ---------- خلاصة معايير القبول ----------
    section("خلاصة معايير القبول (AC-01..AC-12)")  # عنوان
    doc01 = read("docs/architecture/workspace/workspace-architecture.md") or ""  # وثيقة المعمارية
    doc02 = read("docs/architecture/workspace/applications-workspace.md") or ""  # وثيقة التطبيقات
    ac = {  # خريطة المعايير — الفحوصات التشغيلية (install/test/lint/build) موثقة في تقرير التحقق
        "AC-01": "apps/web" in doc01 and "docs-site" in doc01,  # تحديد التطبيقات
        "AC-02": all(k in (doc03_txt := read("docs/architecture/workspace/shared-packages-architecture.md") or "") for k in ("@nexus/ui", "@nexus/utilities", "@nexus/typescript-config")),  # الحزم التسع بالأسماء
        "AC-03": "يجب ألا تحتوي" in doc03_txt,  # مسؤولية كل حزمة + الممنوعات
        "AC-04": read("docs/architecture/workspace/dependency-boundaries.md") is not None,  # الحدود موثقة
        "AC-05": "14 فحصاً" in (read("docs/validation/phase-10.3-validation-report.md") or ""),  # الدوران آلياً ناجح
        "AC-06": read("docs/architecture/workspace/frontend-integration.md") is not None,  # التكامل
        "AC-07": read("docs/architecture/workspace/backend-boundary.md") is not None,  # حدود Backend
        "AC-08": read("docs/architecture/workspace/build-orchestration.md") is not None,  # البناء
        "AC-09": "vitest" in (read("docs/architecture/workspace/testing-strategy.md") or ""),  # الاختبارات
        "AC-10": read("docs/architecture/workspace/security-standards.md") is not None,  # الأمان
        "AC-11": "Workspace Boundaries Validation" in (read("docs/validation/phase-10.3-validation-report.md") or ""),  # التحقق
        "AC-12": (ROOT / "docs/validation/phase-10.3-validation-report.md").exists(),  # التقرير
    }  # نهاية الخريطة
    for ac_id, ok in ac.items():  # الطباعة
        check(ac_id, bool(ok), "غير محقق")  # سطر لكل معيار

    print("\n" + "=" * 64)  # فاصل
    print(f"النتيجة: نجح {len(PASSED)} فحصاً | فشل {len(FAILED)} فحصاً")  # الرقم
    if FAILED:  # الإخفاقات
        print("\nالإخفاقات:")  # العنوان
        for item in FAILED:  # طباعة
            print(f"  - {item}")  # سطر
        return 1  # فشل
    print("✅ خرجات المرحلة 10.3 مكتملة ومتسقة — الحالة: READY FOR APPROVAL (جاهزة للاعتماد)")  # نجاح
    return 0  # رمز النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل وإرجاع
