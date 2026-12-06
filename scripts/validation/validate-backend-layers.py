#!/usr/bin/env python3
"""
============================================================================
فاحص حدود الطبقات المعمارية للـ Backend — GOVSTACK NEXUS
MVB-PH10.5 (BE-003 / BE-011) — بوابة جودة إلزامية في CI
يفحص AST لكل ملفات modules/: نقاء Domain وApplication ومنع العبور بين الوحدات
الاستخدام: python scripts/validation/validate-backend-layers.py   (من الجذر)
============================================================================
"""
import ast  # تحليل شجرة الصيغة المجردة لاستخراج الاستيرادات
import sys  # رمز الخروج
from pathlib import Path  # المسارات

ROOT = Path(__file__).resolve().parents[2]  # جذر المستودع
BACKEND = ROOT / "apps/backend"  # جذر الـ Backend الفعلي (تسوية C-01)
MODULES = BACKEND / "modules"  # جذر وحدات المجال

# الممنوعات لكل طبقة — المصدر الموحد للقواعد (مطابق حرفياً لاختبارات tests/architecture)
FORBIDDEN_DOMAIN = {"django", "rest_framework", "celery", "psycopg"}  # Domain نقية: لا إطار ولا ORM ولا مهام
FORBIDDEN_APPLICATION = {"django", "rest_framework", "celery"}  # Application تعتمد Domain وعقودها حصراً

VIOLATIONS: list[str] = []  # قائمة المخالفات المكتشفة

def top_imports(tree: ast.AST) -> set[str]:  # مستخرج الاستيرادات العليا
    """أسماء الوحدات العليا المستوردة في الملف (import x / from x import y)."""
    names: set[str] = set()  # المجموعة الناتجة
    for node in ast.walk(tree):  # المرور على كل العقد
        if isinstance(node, ast.Import):  # import django...
            names.update(alias.name.split(".")[0] for alias in node.names)  # الاسم الجذر
        elif isinstance(node, ast.ImportFrom):  # from django.db import ...
            if node.module and node.level == 0:  # استيراد مطلق فقط (النسبية داخلية مسموحة)
                names.add(node.module.split(".")[0])  # الاسم الجذر
    return names  # المجموعة

def check_layer(layer_dir: Path, forbidden: set[str], label: str) -> None:  # فاحص طبقة
    """مسح ملفات الطبقة ورفض أي استيراد ممنوع."""
    for py_file in layer_dir.rglob("*.py"):  # كل ملفات بايثون
        if "__pycache__" in py_file.parts:  # تجاهل المجمّع
            continue  # التالي
        tree = ast.parse(py_file.read_text(encoding="utf-8", errors="ignore"))  # التحليل
        imported = top_imports(tree)  # الاستيرادات
        hit = imported & forbidden  # التقاطع الممنوع
        if hit:  # مخالفة
            rel = py_file.relative_to(ROOT)  # المسار للتقرير
            VIOLATIONS.append(f"{rel}: {label} يستورد {sorted(hit)} (ممنوع)")  # تسجيل

def check_cross_module() -> None:  # فاحص العبور بين الوحدات
    """وحدة لا تستورد داخل وحدة أخرى — التعاون عبر shared أو العقود."""
    module_dirs = [d for d in MODULES.iterdir() if d.is_dir()] if MODULES.exists() else []  # الوحدات
    for module in module_dirs:  # لكل وحدة
        for py_file in module.rglob("*.py"):  # كل ملفاتها
            if "__pycache__" in py_file.parts:  # تجاهل المجمّع
                continue  # التالي
            tree = ast.parse(py_file.read_text(encoding="utf-8", errors="ignore"))  # التحليل
            for node in ast.walk(tree):  # كل العقد
                if isinstance(node, ast.ImportFrom) and node.module and node.level == 0:  # مطلق
                    parts = node.module.split(".")  # التقسيم
                    if len(parts) >= 2 and parts[0] == "modules" and parts[1] != module.name:  # وحدة أخرى
                        rel = py_file.relative_to(ROOT)  # المسار
                        VIOLATIONS.append(f"{rel}: استيراد داخل وحدة {parts[1]} (منع عبور الوحدات)")  # تسجيل
                elif isinstance(node, ast.Import):  # import modules.other...
                    for alias in node.names:  # كل أسماء الاستيراد
                        parts = alias.name.split(".")  # التقسيم
                        if len(parts) >= 2 and parts[0] == "modules" and parts[1] != module.name:  # وحدة أخرى
                            rel = py_file.relative_to(ROOT)  # المسار
                            VIOLATIONS.append(f"{rel}: استيراد داخل وحدة {parts[1]} (منع عبور الوحدات)")  # تسجيل
def collect_module_edges() -> dict[str, set[str]]:  # رسم استيراد الوحدات
    """بناء رسم الاعتماد بين وحدات المجال من الاستيرادات المطلقة modules.X."""
    edges: dict[str, set[str]] = {}  # خريطة الوحدة -> الوحدات المستهدفة
    module_dirs = [d for d in MODULES.iterdir() if d.is_dir()] if MODULES.exists() else []  # الوحدات
    for module in module_dirs:  # لكل وحدة
        targets: set[str] = set()  # أهداف استيرادها
        for py_file in module.rglob("*.py"):  # كل ملفاتها
            if "__pycache__" in py_file.parts:  # تجاهل المجمّع
                continue  # التالي
            tree = ast.parse(py_file.read_text(encoding="utf-8", errors="ignore"))  # التحليل
            for node in ast.walk(tree):  # كل العقد
                spec = None  # مواصفة الاستيراد المرشحة
                if isinstance(node, ast.ImportFrom) and node.module and node.level == 0:  # مطلق
                    spec = node.module  # المواصفة
                elif isinstance(node, ast.Import):  # import مطلق
                    for alias in node.names:  # كل الأسماء
                        parts = alias.name.split(".")  # التقسيم
                        if len(parts) >= 2 and parts[0] == "modules":  # استيراد داخل وحدات
                            targets.add(parts[1])  # تسجيل الهدف
                if spec:  # تحقق ImportFrom
                    parts = spec.split(".")  # التقسيم
                    if len(parts) >= 2 and parts[0] == "modules" and parts[1] != module.name:  # وحدة أخرى
                        targets.add(parts[1])  # تسجيل الهدف
        edges[module.name] = targets  # حواف الوحدة
    return edges  # الرسم

def detect_module_cycles(edges: dict[str, set[str]]) -> list[list[str]]:  # كاشف الدوران بين الوحدات
    """DFS على رسم الوحدات لإيجاد دورات الاستيراد العابرة للحدود."""
    WHITE, GRAY, BLACK = 0, 1, 2  # حالات العقد
    color = {n: WHITE for n in edges}  # كل العقد بيضاء
    cycles: list[list[str]] = []  # الدورات المكتشفة
    def dfs(node: str, path: list[str]) -> None:  # المسح العميق
        color[node] = GRAY  # قيد المعالجة
        path.append(node)  # إضافة للمسار
        for nxt in sorted(edges.get(node, set())):  # الأهداف مرتبة للثبات
            if color.get(nxt) == GRAY:  # عودة لعقدة نشطة = دورة
                idx = path.index(nxt)  # بداية الدورة
                cycles.append(path[idx:] + [nxt])  # حفظ المسار الكامل
            elif color.get(nxt) == WHITE:  # عقدة جديدة
                dfs(nxt, path)  # مسحها
        path.pop()  # تراجع
        color[node] = BLACK  # إنهاء
    for node in sorted(edges):  # مسح كل الوحدات
        if color[node] == WHITE:  # غير مزارة
            dfs(node, [])  # ابدأ
    return cycles  # الدورات

def check_shared_direction() -> None:  # فاحص اتجاه النواة المشتركة
    """النواة المشتركة (shared/) لا تعتمد وحدات المجال إطلاقاً — الأساس لا يعتمد الأعلى."""
    shared_dir = BACKEND / "shared"  # جذر النواة
    if not shared_dir.exists():  # لا نواة
        return  # لا شيء
    for py_file in shared_dir.rglob("*.py"):  # كل ملفاتها
        if "__pycache__" in py_file.parts:  # تجاهل المجمّع
            continue  # التالي
        tree = ast.parse(py_file.read_text(encoding="utf-8", errors="ignore"))  # التحليل
        for node in ast.walk(tree):  # كل العقد
            spec = None  # المرشحة
            if isinstance(node, ast.ImportFrom) and node.module and node.level == 0:  # مطلق
                spec = node.module  # المواصفة
            elif isinstance(node, ast.Import):  # import مطلق
                for alias in node.names:  # كل الأسماء
                    if alias.name.split(".")[0] == "modules":  # استيراد وحدة
                        VIOLATIONS.append(f"{py_file.relative_to(ROOT)}: النواة المشتركة تستورد وحدة (اتجاه ممنوع)")  # تسجيل
            if spec and spec.split(".")[0] == "modules":  # استيراد وحدة عبر from
                VIOLATIONS.append(f"{py_file.relative_to(ROOT)}: النواة المشتركة تستورد وحدة {spec} (اتجاه ممنوع)")  # تسجيل

def main() -> int:  # الرئيسية
    """تنفيذ الفحص وخلاصة النتيجة."""
    print("=" * 64)  # فاصل
    print("فاحص حدود الطبقات المعمارية — Backend Layers (MVB-PH10.5)")  # العنوان
    print("=" * 64)  # فاصل
    if not MODULES.exists():  # لا وحدات
        print("لا مجلد modules — لا شيء يفحص")  # بلاغ
        return 1  # فشل هيكلي
    for module_dir in sorted(MODULES.iterdir()):  # لكل وحدة
        if not module_dir.is_dir():  # ملفات غير مجلدات
            continue  # التالي
        check_layer(module_dir / "domain", FORBIDDEN_DOMAIN, f"domain[{module_dir.name}]")  # نقاء Domain
        check_layer(module_dir / "application", FORBIDDEN_APPLICATION, f"application[{module_dir.name}]")  # نقاء Application
    check_cross_module()  # العبور بين الوحدات
    check_shared_direction()  # اتجاه النواة المشتركة (MVB-PH10.6)
    cycles_between_modules = detect_module_cycles(collect_module_edges())  # دوران الوحدات (MVB-PH10.6)
    for cycle in cycles_between_modules:  # تسجيل كل دورة
        VIOLATIONS.append(f"دورة استيراد بين الوحدات: {' -> '.join(cycle)}")  # التفصيل
    print(f"\nالنتيجة: المخالفات = {len(VIOLATIONS)}")  # الخلاصة
    if VIOLATIONS:  # تفاصيل المخالفات
        for v in VIOLATIONS:  # سطر لكل مخالفة
            print(f"  ✗ {v}")  # التفصيل
        return 1  # فشل
    print("✅ حدود الطبقات سليمة: Domain نقية · Application نظيفة · لا عبور بين الوحدات")  # نجاح
    return 0  # رمز النجاح

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
