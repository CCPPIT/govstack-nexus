/**
 * ============================================================================
 * صفحة الرئيسية (HomePage) — طبقة Pages في Feature-Sliced Design
 * تجمع الرأس والبطل وشبكة البوابات والتذييل — كل النصوص من قاموس اللغة النشطة
 * ============================================================================
 */
import { PortalGrid } from "./portal-grid"; // شبكة البوابات
import { PortalHeader } from "./portal-header"; // رأس المنصة
import { getDictionary } from "@nexus/i18n"; // التعريب
import type { Locale } from "@nexus/shared-types"; // نوع اللغة
import { colors, spacing, typography } from "@nexus/design-system"; // رموز التصميم

export interface HomePageProps {
  // خصائص الصفحة
  locale: Locale; // اللغة النشطة ممررة من app/[locale]
}

export function HomePage({ locale }: HomePageProps) {
  // تركيبة الصفحة الرئيسية (مكون خادم)
  const dict = getDictionary(locale); // القاموس للغة النشطة
  const heroStyle: React.CSSProperties = {
    // نمط قسم البطل
    padding: `${spacing.xl}px ${spacing.lg}px`, // حشوة كبيرة
    textAlign: "center", // توسيط
    backgroundColor: colors.surface, // خلفية السطح
    borderBottom: `1px solid ${colors.border}`, // حد فاصل
  }; // نهاية النمط
  const titleStyle: React.CSSProperties = {
    // نمط عنوان البطل من مقياس الطباعة
    fontSize: typography.display.fontSize, // الحجم الرسمي للعرض
    fontWeight: typography.display.fontWeight, // الوزن الرسمي
    color: colors.text, // النص الأساسي
    marginBottom: spacing.sm, // مسافة أسفل
  }; // نهاية النمط
  const subtitleStyle: React.CSSProperties = {
    // نمط الوصف
    fontSize: typography.body.fontSize, // حجم النص الأساسي
    color: colors.textMuted, // الثانوي
    maxWidth: 640, // عرض أقصى للقراءة
    margin: "0 auto", // توسيط أفقي
  }; // نهاية النمط
  const mainStyle: React.CSSProperties = {
    // نمط منطقة المحتوى
    padding: spacing.xl, // حشوة كبيرة
  }; // نهاية النمط
  const sectionTitleStyle: React.CSSProperties = {
    // نمط عنوان قسم البوابات
    fontSize: typography.h2.fontSize, // الحجم الرسمي للعنوان الثاني
    fontWeight: typography.h2.fontWeight, // الوزن الرسمي
    marginBottom: spacing.md, // مسافة أسفل
    color: colors.text, // النص الأساسي
  }; // نهاية النمط
  const footerStyle: React.CSSProperties = {
    // نمط التذييل
    padding: spacing.lg, // حشوة التذييل
    textAlign: "center", // توسيط
    fontSize: typography.caption.fontSize, // حجم التسمية
    color: colors.textMuted, // الثانوي
    borderTop: `1px solid ${colors.border}`, // حد علوي
  }; // نهاية النمط
  return (
    <>
      <PortalHeader locale={locale} /> {/* الرأس باللغة النشطة */}
      <section id="home" style={heroStyle}>
        {" "}
        {/* قسم البطل بمرساة التنقل */}
        <h1 style={titleStyle}>{dict.hero.title}</h1> {/* العنوان اللغوي */}
        <p style={subtitleStyle}>{dict.hero.subtitle}</p> {/* الوصف اللغوي */}
      </section>{" "}
      {/* نهاية البطل */}
      <main style={mainStyle}>
        {" "}
        {/* المحتوى الرئيسي */}
        <h2 style={sectionTitleStyle}>{dict.portals.title}</h2> {/* عنوان البوابات */}
        <PortalGrid locale={locale} /> {/* شبكة البوابات الست */}
      </main>{" "}
      {/* نهاية المحتوى */}
      <footer id="about" style={footerStyle}>
        {" "}
        {/* التذييل بمرساة */}© {new Date().getFullYear()} GOVSTACK NEXUS — {dict.footer.rights} ·{" "}
        {dict.footer.phaseNote} {/* سطر الحقوق */}
      </footer>{" "}
      {/* نهاية التذييل */}
    </> /* نهاية التركيبة */
  ); // نهاية الإرجاع
}
