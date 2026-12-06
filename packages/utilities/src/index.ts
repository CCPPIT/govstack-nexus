/**
 * ============================================================================
 * الأدوات المساعدة العامة (Utilities) — GOVSTACK NEXUS
 * دوال نقية (Pure Functions) قابلة للاستخدام في أي طبقة من الواجهة الأمامية
 * ============================================================================
 */
import type { Locale } from "@nexus/shared-types"; // استيراد نوع اللغة من حزمة الأنواع المشتركة

export function cn(...classes: Array<string | false | null | undefined>): string {
  // دالة دمج أسماء الأصناف (Class Names) مع تجاهل القيم الفارغة
  return classes.filter(Boolean).join(" "); // إزالة القيم الخاطئة ثم ضم المتبقي بمسافة واحدة
}

export function isRtlLocale(locale: Locale): boolean {
  // دالة كشف ما إذا كانت اللغة مكتوبة من اليمين لليسار
  return locale === "ar"; // اللغة العربية هي لغة RTL المعتمدة حالياً في المنصة
}

export function formatDate(value: string | number | Date, locale: Locale = "ar"): string {
  // دالة تنسيق التواريخ وفق اللغة المختارة
  const date = value instanceof Date ? value : new Date(value); // تحويل المدخل إلى كائن Date سواء كان نصاً أو رقماً
  return new Intl.DateTimeFormat(locale === "ar" ? "ar" : "en-GB", {
    year: "numeric",
    month: "long",
    day: "numeric",
  }).format(date); // التنسيق عبر Intl الرسمي لضمان صحة الأرقام العربية
}

export function slugify(input: string): string {
  // دالة تحويل نص عربي أو إنجليزي إلى معرّف URL آمن
  return input
    .trim()
    .toLowerCase()
    .replace(/\s+/g, "-")
    .replace(/[^\p{L}\p{N}-]/gu, ""); // إزالة الفراغات وتحويلها لشرطات ثم حذف الرموز غير الحرفية والرقمية
}
