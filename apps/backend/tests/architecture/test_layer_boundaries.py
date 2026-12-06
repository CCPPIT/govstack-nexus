"""
============================================================================
اختبارات حدود الطبقات المعمارية — GOVSTACK NEXUS (BE-003 / BE-011)
متطلب §15 الصريح: منع اعتماد Domain على Django أو Infrastructure بصورة غير مقصودة
المصفوفات مطابقة حرفياً لفاحص CI: scripts/validation/validate-backend-layers.py
============================================================================
"""

import ast  # تحليل AST لاستخراج الاستيرادات
from pathlib import Path  # المسارات

BACKEND_DIR = Path(__file__).resolve().parents[2]  # جذر apps/backend (اختبار مستوى المشروع)
MODULES_DIR = BACKEND_DIR / "modules"  # جذر وحدات المجال

FORBIDDEN_DOMAIN = {"django", "rest_framework", "celery", "psycopg"}  # ممنوعات Domain (نقية من الإطار والبنية)
FORBIDDEN_APPLICATION = {"django", "rest_framework", "celery"}  # ممنوعات Application (تعتمد Domain حصراً)


def module_layer_files(module: str, layer: str) -> list[Path]:
    """كل ملفات بايثون في طبقة وحدة معينة."""
    layer_dir = MODULES_DIR / module / layer  # مجلد الطبقة
    return list(layer_dir.rglob("*.py")) if layer_dir.exists() else []  # الملفات أو فارغ


def imported_roots(path: Path) -> set[str]:
    """الأسماء الجذرية المستوردة في الملف (مطلقة فقط — النسبية داخلية)."""
    tree = ast.parse(path.read_text(encoding="utf-8", errors="ignore"))  # التحليل
    roots: set[str] = set()  # الناتج
    for node in ast.walk(tree):  # المرور على العقد
        if isinstance(node, ast.Import):  # import x.y
            roots.update(alias.name.split(".")[0] for alias in node.names)  # الجذر
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:  # from x.y import z
            roots.add(node.module.split(".")[0])  # الجذر
    return roots  # المجموعة


def modules_list() -> list[str]:
    """قائمة أسماء وحدات المجال الموجودة فعلياً."""
    return [d.name for d in MODULES_DIR.iterdir() if d.is_dir()]  # المجلدات فقط


def test_domain_layer_does_not_import_framework() -> None:
    """القاعدة 1: Domain لا يعتمد Django/DRF/Celery/psycopg إطلاقاً."""
    for module in modules_list():  # لكل وحدة
        for py_file in module_layer_files(module, "domain"):  # ملفات طبقتها الدنية
            hit = imported_roots(py_file) & FORBIDDEN_DOMAIN  # التقاطع
            assert not hit, f"{py_file}: Domain يستورد {sorted(hit)} — مخالفة معمارية"  # الرسالة


def test_application_layer_does_not_import_framework() -> None:
    """القاعدة 2: Application تعتمد Domain وعقودها — لا Django/DRF/Celery."""
    for module in modules_list():  # لكل وحدة
        for py_file in module_layer_files(module, "application"):  # ملفات طبقة التنسيق
            hit = imported_roots(py_file) & FORBIDDEN_APPLICATION  # التقاطع
            assert not hit, f"{py_file}: Application يستورد {sorted(hit)} — مخالفة معمارية"  # الرسالة


def test_no_cross_module_imports() -> None:
    """القاعدة 6-مكمّلة: وحدة لا تستورد داخل وحدة أخرى (التعاون عبر shared/العقود)."""
    for module in modules_list():  # لكل وحدة مصدر
        for py_file in MODULES_DIR.joinpath(module).rglob("*.py"):  # كل ملفاتها
            tree = ast.parse(py_file.read_text(encoding="utf-8", errors="ignore"))  # التحليل
            for node in ast.walk(tree):  # كل العقد
                spec = None  # المواصفة المرشحة
                if isinstance(node, ast.ImportFrom) and node.module and node.level == 0:  # مطلق
                    spec = node.module  # المواصفة
                elif isinstance(node, ast.Import):  # import مطلق
                    for alias in node.names:  # كل الاسماء
                        parts = alias.name.split(".")  # تقسيم
                        if len(parts) >= 2 and parts[0] == "modules" and parts[1] != module:  # وحدة أخرى
                            assert False, f"{py_file}: استيراد داخل وحدة {parts[1]} — منع عبور الوحدات"  # فشل
                if spec:  # تحقق ImportFrom
                    parts = spec.split(".")  # تقسيم
                    if len(parts) >= 2 and parts[0] == "modules" and parts[1] != module:  # وحدة أخرى
                        assert False, f"{py_file}: استيراد داخل وحدة {parts[1]} — منع عبور الوحدات"  # فشل


def test_shared_domain_is_pure() -> None:
    """النواة المشتركة للـ Domain نقية أيضاً (أساس تشترك فيه كل الوحدات)."""
    shared_domain = BACKEND_DIR / "shared" / "domain"  # مجلد النواة
    for py_file in shared_domain.rglob("*.py"):  # ملفاتها
        hit = imported_roots(py_file) & FORBIDDEN_DOMAIN  # التقاطع
        assert not hit, f"{py_file}: shared/domain يستورد {sorted(hit)} — مخالفة معمارية"  # الرسالة


def test_identity_access_reference_module_complete() -> None:
    """الوحدة المرجعية تحمل الطبقات الأربع كاملة (قالب الوحدة الرسمي DOC-04)."""
    for layer in ("domain", "application", "infrastructure", "presentation"):  # الطبقات الأربع
        assert (MODULES_DIR / "identity_access" / layer).is_dir(), f"طبقة {layer} مفقودة من الوحدة المرجعية"  # الوجود
