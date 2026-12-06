/**
 * ============================================================================
 * تكوين اللغات (Locales Config) — GOVSTACK NEXUS
 * المصدر الوحيد للغات المدعومة والحراسة النوعية لها (isLocale)
 * ============================================================================
 */
import type { Locale } from "@nexus/shared-types"; // استيراد نوع اللغة من الأنواع المشتركة

export const DEFAULT_LOCALE: Locale = "ar"; // اللغة الافتراضية للمنصة: العربية (RTL)

export const SUPPORTED_LOCALES: readonly Locale[] = ["ar", "en"]; // اللغات المدعومة رسمياً

export function isLocale(value: string): value is Locale {
  // حراسة نوعية: هل القيمة لغة مدعومة؟ (تستخدم في layout وmiddleware)
  return (SUPPORTED_LOCALES as readonly string[]).includes(value); // مقارنة صريحة ضد القائمة الرسمية
}
