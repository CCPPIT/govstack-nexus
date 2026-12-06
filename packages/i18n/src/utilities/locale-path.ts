/**
 * ============================================================================
 * أدوات روابط اللغة (Locale Path Utilities) — GOVSTACK NEXUS
 * بناء روابط واعية باللغة — منع تكرار منطق البناء في كل مكون (FE-003 قاعدة 4)
 * ============================================================================
 */
import type { Locale } from "@nexus/shared-types"; // نوع اللغة

export function localeHref(locale: Locale, path: string): string {
  // بناء رابط مسبوق باللغة: "/" تصبح /ar بينما "/dashboard" تصبح /ar/dashboard
  const normalized = path === "/" ? "" : path; // الجذر بلا شرطة مزدوجة
  return `/${locale}${normalized}`; // الرابط النهائي
}
