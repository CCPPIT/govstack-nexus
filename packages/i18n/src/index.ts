/**
 * ============================================================================
 * حزمة التعريب والتوطين (i18n) — GOVSTACK NEXUS
 * نقطة التصدير الوحيدة: التكوين · الرسائل المجزأة · أدوات الاتجاه والروابط
 * ============================================================================
 */
export { DEFAULT_LOCALE, SUPPORTED_LOCALES, isLocale } from "./config/locales"; // التكوين والحراسة
export {
  getMessages, // الرسائل المجزأة (common/navigation/validation)
  getDictionary, // الواجهة المدمجة المتوافقة مع المستهلكين القائمين
  getValidationMessages, // رسائل التحقق للنماذج
  getPortalTexts, // نصوص البوابات المعربة
  type PortalTexts, // نوع نصوص البوابة
} from "./messages/dictionaries"; // وحدة القواميس
export { getLocaleDirection, isRtlLocale } from "./utilities/direction"; // أدوات الاتجاه
export { localeHref } from "./utilities/locale-path"; // أداة الروابط اللغوية
