/**
 * ============================================================================
 * إعدادات Next.js — تطبيق الويب الموحد متعدد البوابات (GOVSTACK NEXUS)
 * القرار REP-002: تطبيق واحد متعدد البوابات · FE-013: رؤوس أمان أساسية منفذة
 * ============================================================================
 */

/** @type {import('next').NextConfig} */ // تلميح النوع لإكمال تلقائي آمن في VS Code
const securityHeaders = [
  // مصفوفة الرؤوس الأمنية الأساسية — تُطبق على كل المسارات
  { key: "X-Content-Type-Options", value: "nosniff" }, // منع تخمين MIME
  { key: "X-Frame-Options", value: "SAMEORIGIN" }, // منع التأطير خارج نفس الأصل
  { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" }, // سياسة إحالة محافظة
  { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=()" }, // تعطيل صلاحيات المتصفح غير المطلوبة
  {
    // CSP بصيغة Report-Only: أساس المراقبة دون كسر — الهدف Strict بـ nonce عند النشر (FE-013 §2)
    key: "Content-Security-Policy-Report-Only", // لا فرض بعد — قياس الانتهاكات أولاً
    value:
      "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'", // سياسة الأساس الموثقة
  },
]; // نهاية الرؤوس

const nextConfig = {
  // كائن الإعدادات الرئيسي
  reactStrictMode: true, // الوضع الصارم لـ React
  pageExtensions: ["tsx", "jsx"], // حصر امتدادات الصفحات: يستبعد باريلات .ts من توجيه Pages Router (تعايش FSD — موثق FE-004 §2)
  transpilePackages: [
    // حزم العمل المصدَّرة كمصدر TS وتحتاج ترجمة عبر Next
    "@nexus/ui", // مكونات الواجهة
    "@nexus/design-system", // رموز التصميم
    "@nexus/utilities", // الأدوات المساعدة
    "@nexus/shared-types", // الأنواع المشتركة
    "@nexus/i18n", // التعريب
    "@nexus/api-client", // عميل الـ API (مصدَّر كمصدر TS — FE-010)
  ], // نهاية القائمة
  async headers() {
    // رؤوس الاستجابة العامة
    return [{ source: "/:path*", headers: securityHeaders }]; // تطبيق على كل المسارات
  }, // نهاية headers
}; // نهاية الإعدادات

export default nextConfig; // التصدير للاستهلاك
