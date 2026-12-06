#!/usr/bin/env python3
"""
============================================================================
سكربت التحقق من هيكل المستودع وملفات الإعداد — GOVSTACK NEXUS
بوابة جودة المرحلة 10.8 (Repository Validation & Audit)
الاستخدام: python scripts/validation/validate-structure.py   (من جذر المستودع)
الخروج: رمز 0 عند النجاح، و1 عند وجود إخفاقات
============================================================================
"""
import json  # تحليل ملفات JSON للتحقق من صيغتها
import sys  # قراءة رمز الخروج والتحكم به
from pathlib import Path  # التعامل مع المسارات بأمان

ROOT = Path(__file__).resolve().parents[2]  # جذر المستودع: مجلدان فوق موضع السكربت

# قائمة المسارات الإلزامية التي يجب أن توجد في المرحلة 10
REQUIRED_PATHS = [
    "package.json",                    # جذر Monorepo
    "pnpm-workspace.yaml",             # تعريف مساحات العمل
    "turbo.json",                      # تنسيق البناء Turborepo
    ".gitignore",                      # تجاهل Git (حماية الأسرار)
    ".editorconfig",                   # توحيد المحرر
    ".dockerignore",                   # استبعاد سياق Docker
    ".env.example",                    # قالب البيئة (بدون أسرار حقيقية)
    ".pre-commit-config.yaml",         # خطافات ما قبل الالتزام
    "Makefile",                        # أوامر سريعة
    "README.md", "CONTRIBUTING.md", "SECURITY.md", "CHANGELOG.md", "LICENSE",  # وثائق الحوكمة
    "apps/web/package.json",           # تطبيق الويب
    "apps/web/next.config.mjs",        # إعدادات Next.js
    "apps/web/src/app/[locale]/layout.tsx",  # التخطيط الجذري اللغوي (MVB-PH10.4: انتقل من app/layout.tsx)
    "apps/backend/manage.py",          # نقطة دخول Django
    "apps/backend/pyproject.toml",     # اعتماديات بايثون
    "apps/backend/config/settings/base.py",            # الإعدادات الأساسية
    "apps/backend/config/settings/development.py",     # بيئة التطوير
    "apps/backend/config/settings/testing.py",         # بيئة الاختبار
    "apps/backend/config/settings/production.py",      # بيئة الإنتاج
    "apps/backend/config/celery.py",                   # تطبيق Celery
    "apps/backend/config/urls.py",                     # التوجيه الجذري
    "apps/backend/shared/domain/base.py",              # أساسات DDD المشتركة
    "apps/backend/modules/identity_access/domain/entities/user.py",  # الكيان المرجعي
    "apps/backend/modules/identity_access/infrastructure/persistence/models.py",  # نموذج ORM
    "apps/backend/modules/identity_access/infrastructure/persistence/migrations/0001_initial.py",  # ترحيل أولي
    "packages/ui/package.json",                        # مكتبة الواجهة
    "packages/shared-types/src/index.ts",              # الأنواع المشتركة
    "packages/i18n/src/index.ts",                      # التعريب
    "packages/api-contracts/openapi/api-v1.yaml",      # عقد الـ API
    "integrations/govstack/README.md",                 # بنية تكامل GovStack
    "integrations/ai/README.md",                       # موارد الذكاء الاصطناعي
    "infrastructure/docker/docker-compose.yml",        # بيئة التطوير بالحاويات
    "infrastructure/docker/backend.Dockerfile",        # صورة الـ Backend
    "infrastructure/docker/web.Dockerfile",            # صورة الويب
    ".github/workflows/ci.yml",                        # خط CI
    ".github/PULL_REQUEST_TEMPLATE.md",                # قالب طلب الدمج
    "scripts/validation/validate-structure.py",        # هذا السكربت
]

# ملفات JSON المطلوب التحقق من صحة صيغتها
JSON_FILES = [
    "package.json",                    # جذر
    "turbo.json",                      # تنسيق البناء
    "apps/web/package.json",           # الويب
    "apps/web/tsconfig.json",          # إعدادات TS للويب
    "packages/typescript-config/base.json",       # إعدادات TS الأساسية
    "packages/typescript-config/nextjs.json",     # إعدادات TS لـ Next
    "packages/ui/package.json",        # مكتبة الواجهة
    "packages/shared-types/package.json",  # الأنواع
    "packages/i18n/package.json",      # التعريب
    "packages/api-client/package.json",    # عميل API
]

# ملفات YAML المطلوب التحقق من صيغتها (تحقق نصي بسيط إن لم يتوفر PyYAML)
YAML_FILES = [
    "pnpm-workspace.yaml",             # مساحات العمل
    "infrastructure/docker/docker-compose.yml",  # الحاويات
    ".github/workflows/ci.yml",        # خط CI
    "packages/api-contracts/openapi/api-v1.yaml",  # عقد API
]

PASSED: list[str] = []  # قائمة الفحوصات الناجحة
FAILED: list[str] = []  # قائمة الفحوصات الفاشلة

def check(name: str, condition: bool, detail: str = "") -> None:  # دالة تسجيل نتيجة فحص واحد
    """تسجيل نتيجة فحص في القائمتين مع طباعة الرمز المناسب."""
    if condition:  # نجاح الفحص
        PASSED.append(name)  # إضافة للناجحة
        print(f"  ✓ {name}")  # طباعة علامة النجاح
    else:  # فشل الفحص
        FAILED.append(f"{name} {detail}".strip())  # إضافة للفاشلة مع التفصيل
        print(f"  ✗ {name} — {detail}")  # طباعة علامة الفشل والسبب

def main() -> int:  # الدالة الرئيسية للتحقق الشامل
    """تنفيذ كل مجموعات الفحص وإرجاع رمز الخروج المناسب."""
    print("=" * 60)  # فاصل بصري
    print("تقرير التحقق من هيكل المستودع — GOVSTACK NEXUS (المرحلة 10)")  # العنوان
    print("=" * 60)  # فاصل بصري

    print("\n[1] المسارات الإلزامية:")  # عنوان القسم الأول
    for path in REQUIRED_PATHS:  # المرور على كل مسار إلزامي
        exists = (ROOT / path).exists()  # التحقق من وجود الملف/المجلد
        check(path, exists, "المسار غير موجود")  # تسجيل النتيجة

    print("\n[2] صحة ملفات JSON:")  # عنوان القسم الثاني
    for path in JSON_FILES:  # المرور على ملفات JSON
        target = ROOT / path  # المسار الكامل
        if not target.exists():  # الملف غير موجود أصلاً
            check(path, False, "الملف غير موجود")  # تسجيل فشل
            continue  # الانتقال للملف التالي
        try:  # محاولة التحليل
            json.loads(target.read_text(encoding="utf-8"))  # تحليل JSON
            check(path, True)  # تسجيل نجاح
        except json.JSONDecodeError as error:  # صيغة غير صالحة
            check(path, False, f"خطأ JSON: {error}")  # تسجيل فشل بالتفصيل

    print("\n[3] صحة ملفات YAML:")  # عنوان القسم الثالث
    try:  # محاولة استخدام PyYAML إن توفر
        import yaml  # استيراد PyYAML
        for path in YAML_FILES:  # المرور على ملفات YAML
            target = ROOT / path  # المسار الكامل
            if not target.exists():  # غير موجود
                check(path, False, "الملف غير موجود")  # فشل
                continue  # التالي
            try:  # محاولة التحليل
                list(yaml.safe_load_all(target.read_text(encoding="utf-8")))  # تحليل كل المستندات
                check(path, True)  # نجاح
            except yaml.YAMLError as error:  # صيغة غير صالحة
                check(path, False, f"خطأ YAML: {error}")  # فشل بالتفصيل
    except ImportError:  # PyYAML غير متوفر في هذه البيئة
        print("  (تنبيه: PyYAML غير مثبت — تم تخطي التحليل العميق لملفات YAML)")  # تنبيه شفاف

    print("\n[4] قواعد الأمان:")  # عنوان القسم الرابع
    env_exists = (ROOT / ".env").exists()  # فحص وجود ملف بيئة حقيقي (يجب ألا يُرفع)
    check("لا يوجد ملف .env حقيقي في المستودع (يُدار محلياً فقط)", not env_exists, "ملف .env موجود — احذفه أو انقله خارج Git")  # التحقق
    env_example_safe = "change-me" in (ROOT / ".env.example").read_text(encoding="utf-8").lower()  # التأكد أن القالب يحمل قيماً تجريبية
    check("قالب .env.example لا يحوي قيماً حقيقية", env_example_safe, "القالب يجب أن يحمل قيماً تجريبية فقط")  # التحقق

    print("\n[5] قرارات البنية (REP-001..REP-012 موثقة):")  # عنوان القسم الخامس
    adr_dir = ROOT / "docs/decisions"  # مجلد قرارات البنية
    adr_count = len(list(adr_dir.glob("adr-*.md"))) if adr_dir.exists() else 0  # عدد قرارات ADR الموثقة
    check(f"قرارات ADR الموثقة ≥ 12 (الموجود: {adr_count})", adr_count >= 12, "وثق القرارات الناقصة في docs/decisions")  # التحقق

    print("\n" + "=" * 60)  # فاصل بصري
    print(f"النتيجة: نجح {len(PASSED)} فحصاً | فشل {len(FAILED)} فحصاً")  # الملخص
    if FAILED:  # وجود إخفاقات
        print("\nالإخفاقات:")  # عنوان القائمة
        for item in FAILED:  # طباعة كل إخفاق
            print(f"  - {item}")  # سطر واحد لكل إخفاق
        return 1  # رمز خروج فشل
    print("✅ هيكل المستودع مكتمل ومتسق — بوابة المرحلة 10 محققة")  # رسالة نجاح
    return 0  # رمز خروج نجاح

if __name__ == "__main__":  # نقطة التنفيذ المباشر
    sys.exit(main())  # تشغيل التحقق وإرجاع الرمز
