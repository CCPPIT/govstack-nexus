/**
 * الطبقة المشتركة (Shared) في Feature-Sliced Design — نقطة التصدير الموحدة
 * تُصدَّر من هنا كل أدوات الطبقة المشتركة (الإعدادات، الأدوات، عميل API)
 */
export { PORTALS, type PortalDefinition } from "./config/site-config"; // تعريفات البوابات الست
export { apiClient } from "./api/api-client"; // مؤسسة عميل الـ API الموحدة (FE-010)
