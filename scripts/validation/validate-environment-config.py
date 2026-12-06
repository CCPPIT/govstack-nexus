"""فحص قالب البيئة وسجل متغيرات التكوين في GOVSTACK NEXUS."""  # توثيق غرض الفاحص باللغة العربية

from __future__ import annotations  # تفعيل تقييم الأنواع الحديث

import re  # استيراد التعبيرات النمطية لفحص أسماء المتغيرات
import sys  # استيراد واجهة الخروج برمز فشل مناسب
from pathlib import Path  # استيراد أدوات المسارات المستقلة عن نظام التشغيل

ROOT = Path(__file__).resolve().parents[2]  # تحديد جذر المستودع انطلاقاً من موقع هذا الفاحص
TEMPLATE = ROOT / ".env.example"  # تحديد قالب البيئة المحلي
CATALOG = ROOT / "docs/reports/phase-11.2-configuration-baseline.md"  # تحديد سجل التكوين الحالي
ASSIGNMENT = re.compile(r"^([A-Z][A-Z0-9_]*)\s*=\s*(.*)$")  # تعريف صيغة أسماء المتغيرات المسموحة
DOCUMENTED_NAME = re.compile(r"`([A-Z][A-Z0-9_]*)`", re.ASCII)  # تعريف صيغة استخراج أسماء المتغيرات الموثقة
SAFE_SECRET_VALUES = {"", "change-me-in-local-env-only", "change-me-local-only"}  # حصر بدائل الأسرار المعروفة في القالب


def read_template() -> tuple[dict[str, str], list[str]]:  # قراءة المتغيرات مع جمع مخالفات القالب
    """إرجاع قيم القالب وأخطاء التنسيق أو التكرار."""  # توثيق وظيفة القراءة
    values: dict[str, str] = {}  # إنشاء سجل القيم المقروءة
    errors: list[str] = []  # إنشاء قائمة رسائل الإخفاق
    for number, raw_line in enumerate(TEMPLATE.read_text(encoding="utf-8").splitlines(), start=1):  # فحص القالب سطراً تلو الآخر
        line = raw_line.split("#", maxsplit=1)[0].strip()  # استبعاد التعليق العربي المرافق للقيمة
        if not line:  # تجاوز السطور الفارغة والتعليقات المنفصلة
            continue  # الانتقال إلى السطر التالي
        match = ASSIGNMENT.fullmatch(line)  # مطابقة صيغة إسناد متغير بيئة
        if match is None:  # اكتشاف السطر غير المتوافق مع الصيغة
            errors.append(f"السطر {number}: صيغة متغير البيئة غير صحيحة")  # تسجيل الخطأ باللغة العربية
            continue  # متابعة فحص بقية القالب
        name, value = match.groups()  # استخراج الاسم والقيمة بعد المطابقة
        if name in values:  # اكتشاف تكرار اسم سابق
            errors.append(f"السطر {number}: المتغير {name} مكرر")  # تسجيل التكرار
            continue  # عدم استبدال القيمة الأولى
        values[name] = value.strip().strip("\"'")  # حفظ القيمة بعد إزالة الاقتباس الخارجي
    return values, errors  # إعادة القيم والأخطاء إلى نقطة الفحص


def main() -> int:  # تشغيل قواعد التحقق وإرجاع رمز النتيجة
    """التحقق من القالب والتوثيق وحدود المتغيرات العامة الحساسة."""  # توثيق قواعد الفحص
    errors: list[str] = []  # إنشاء سجل موحد للأخطاء
    if not TEMPLATE.is_file():  # التأكد من وجود قالب البيئة
        print("فشل: قالب .env.example غير موجود")  # توضيح الملف المفقود بالعربية
        return 1  # إنهاء الفاحص برمز فشل
    if not CATALOG.is_file():  # التأكد من وجود سجل المرحلة
        print("فشل: سجل تكوين المرحلة 11.2 غير موجود")  # توضيح السجل المفقود بالعربية
        return 1  # إنهاء الفاحص برمز فشل
    values, errors = read_template()  # قراءة أسماء المتغيرات وقيمها التجريبية
    catalog_text = CATALOG.read_text(encoding="utf-8")  # تحميل سجل التكوين للتحقق من التوثيق
    documented = set(DOCUMENTED_NAME.findall(catalog_text))  # استخراج كل أسماء المتغيرات الموثقة
    missing_docs = sorted(set(values) - documented)  # اكتشاف المتغيرات التي لم توثق
    if missing_docs:  # التحقق من وجود فجوات في السجل
        errors.append("متغيرات غير موثقة: " + ", ".join(missing_docs))  # إظهار الأسماء الناقصة
    public_names = {name for name in values if name.startswith("NEXT_PUBLIC_")}  # حصر المتغيرات المكشوفة للمتصفح
    if public_names != {"NEXT_PUBLIC_API_BASE_URL"}:  # تطبيق القائمة العامة المعتمدة حالياً
        errors.append("قائمة متغيرات NEXT_PUBLIC لا تطابق المتغير العام المعتمد")  # منع توسيع التعرض العام بلا توثيق
    sensitive_names = {name for name in values if re.search(r"(SECRET|PASSWORD|TOKEN|API_KEY)$", name)}  # تحديد أسماء المتغيرات الحساسة
    unsafe_values = sorted(name for name in sensitive_names if values[name] not in SAFE_SECRET_VALUES)  # كشف قيمة حساسة ليست بديلاً آمناً
    if unsafe_values:  # التحقق من أن القالب لا يحتوي أسراراً حقيقية
        errors.append("قيم حساسة غير آمنة في القالب: " + ", ".join(unsafe_values))  # إظهار المتغيرات دون طباعة قيمها
    if errors:  # إنهاء الفحص عند وجود مخالفة واحدة أو أكثر
        for error in errors:  # المرور على جميع أسباب الفشل
            print(f"فشل: {error}")  # طباعة سبب الفشل باللغة العربية
        return 1  # إعادة رمز فشل إلى CI
    print(f"نجح فحص التكوين: {len(values)} متغيراً موثقاً، والمتغير العام الوحيد آمن.")  # إعلان نتيجة الفحص بالعربية
    return 0  # إعادة رمز نجاح إلى CI


if __name__ == "__main__":  # تشغيل الفاحص عند استدعائه مباشرة
    raise SystemExit(main())  # إعادة النتيجة إلى نظام التشغيل
