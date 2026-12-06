/**
 * ============================================================================
 * أدوات الاتجاه (Direction Utilities) — GOVSTACK NEXUS
 * استنتاج اتجاه الكتابة من اللغة — أساس RTL/LTR (FE-009)
 * ============================================================================
 */
import type { Locale } from "@nexus/shared-types"; // نوع اللغة
import { DEFAULT_LOCALE } from "../config/locales"; // اللغة الافتراضية

export function getLocaleDirection(locale: Locale = DEFAULT_LOCALE): "rtl" | "ltr" {
  // تحديد اتجاه الكتابة حسب اللغة
  return locale === "ar" ? "rtl" : "ltr"; // العربية RTL وغيرها LTR (المدعوم: en)
}

export function isRtlLocale(locale: Locale = DEFAULT_LOCALE): boolean {
  // مؤشر منطقي مبسط للاستهلاك الشرطي في المكونات
  return getLocaleDirection(locale) === "rtl"; // صحيح للعربية فقط
}
