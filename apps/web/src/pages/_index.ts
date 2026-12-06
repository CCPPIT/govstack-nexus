/**
 * طبقة الصفحات (Pages) في Feature-Sliced Design — نقطة التصدير الموحدة
 * هذا الملف بامتداد .ts ليستبعده نظام Pages Router (انظر next.config.mjs: pageExtensions)
 * وملاحظة: الملف مسبوق بـ "_" توثيقاً لنية "ليس مساراً" رغم أن pageExtensions تكفي
 */
export { HomePage } from "./home"; // تصدير صفحة الرئيسية عبر باريل الوحدة
