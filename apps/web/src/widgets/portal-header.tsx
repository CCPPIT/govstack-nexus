/**
 * ============================================================================
 * ودجت رأس البوابة (PortalHeader) — طبقة Widgets في Feature-Sliced Design
 * شعار المنصة والتنقل وتبديل اللغة — كل النصوص من القاموس حسب اللغة الممررة
 * ============================================================================
 */
import { getDictionary, localeHref } from "@nexus/i18n"; // التعريب وأداة الروابط اللغوية
import type { Locale } from "@nexus/shared-types"; // نوع اللغة
import { colors } from "@nexus/design-system"; // رموز التصميم

export interface PortalHeaderProps {
  // خصائص الرأس
  locale: Locale; // اللغة النشطة
}

export function PortalHeader({ locale }: PortalHeaderProps) {
  // ودجت الرأس (مكون خادم)
  const dict = getDictionary(locale); // القاموس للغة النشطة
  const otherLocale: Locale = locale === "ar" ? "en" : "ar"; // اللغة البديلة لمبدّل اللغة
  const headerStyle: React.CSSProperties = {
    // نمط شريط الرأس
    backgroundColor: colors.surface, // خلفية بيضاء
    borderBottom: `1px solid ${colors.border}`, // حد سفلي فاصل
    padding: "12px 24px", // حشوة داخلية
    display: "flex", // تخطيط مرن
    alignItems: "center", // توسيط رأسي
    gap: 24, // مسافة بين العناصر
  }; // نهاية النمط
  const logoStyle: React.CSSProperties = {
    // نمط الشعار
    fontWeight: 800, // وزن ثقيل
    fontSize: 18, // حجم الشعار
    color: colors.primary, // اللون الأساسي
  }; // نهاية النمط
  const navStyle: React.CSSProperties = {
    // نمط قائمة التنقل
    display: "flex", // تخطيط أفقي
    gap: 16, // مسافة بين الروابط
    fontSize: 14, // حجم القائمة
  }; // نهاية النمط
  return (
    <header style={headerStyle}>
      {" "}
      {/* رأس دلالي */}
      <span style={logoStyle}>{dict.appName}</span> {/* الشعار من القاموس */}
      <nav style={navStyle}>
        {" "}
        {/* التنقل الرئيسي — مراسي أقسام الصفحة */}
        <a href="#home">{dict.nav.home}</a> {/* الرئيسية */}
        <a href="#services">{dict.nav.services}</a> {/* الخدمات */}
        <a href="#about">{dict.nav.about}</a> {/* عن المنصة */}
      </nav>{" "}
      {/* نهاية التنقل */}
      <a
        // مبدّل اللغة: أسماء اللغات أسماء علم لا تُترجم
        href={localeHref(otherLocale, "/")} // رابط جذر اللغة البديلة
        style={{ marginInlineStart: "auto", fontSize: 14, fontWeight: 600 }} // دفع للطرف بحشوة منطقية (RTL-safe)
      >
        {otherLocale === "en" ? "English" : "العربية"} {/* اسم اللغة البديلة */}
      </a>{" "}
      {/* نهاية المبدّل */}
    </header> /* نهاية الرأس */
  ); // نهاية الإرجاع
}
