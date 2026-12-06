/**
 * ============================================================================
 * ودجت قالب البوابة الموحد (PortalPlaceholder) — طبقة Widgets (FE-003 قاعدة 4)
 * قالب واحد للبوابات غير المنفذة بعد — النصوص من القاموس لا مكتوبة بالكود
 * ============================================================================
 */
import { Card, Badge } from "@nexus/ui"; // مكونات الواجهة المشتركة عبر الـ Public API
import { colors, spacing, typography } from "@nexus/design-system"; // رموز التصميم الرسمية
import { getPortalTexts, getDictionary, type PortalTexts } from "@nexus/i18n"; // التعريب
import type { PortalId } from "@nexus/shared-types"; // نوع معرّف البوابة
import { PortalHeader } from "./portal-header"; // رأس المنصة من نفس الطبقة

export interface PortalPlaceholderProps {
  // خصائص القالب
  locale: "ar" | "en"; // اللغة النشطة ممررة من الصفحة
  portalId: PortalId; // معرّف البوابة المعروضة
}

export function PortalPlaceholder({ locale, portalId }: PortalPlaceholderProps) {
  // القالب الموحد للبوابة
  const texts: PortalTexts = getPortalTexts(locale, portalId); // نصوص البوابة من القاموس
  const dict = getDictionary(locale); // القاموس العام للشارة
  const headingStyle: React.CSSProperties = {
    // نمط عنوان البوابة من مقياس الطباعة
    fontSize: typography.h1.fontSize, // الحجم الرسمي للعنوان الرئيسي
    fontWeight: typography.h1.fontWeight, // الوزن الرسمي
    margin: `${spacing.md}px 0`, // هامش موحد
    color: colors.text, // لون النص الأساسي
  }; // نهاية النمط
  return (
    <>
      <PortalHeader locale={locale} /> {/* رأس المنصة باللغة النشطة */}
      <main style={{ padding: spacing.xl }}>
        {" "}
        {/* منطقة المحتوى بحشوة موحدة */}
        <Badge tone="neutral">{dict.status.underConstruction}</Badge> {/* شارة الحالة من القاموس */}
        <h1 style={headingStyle}>{texts.title}</h1> {/* عنوان البوابة من القاموس */}
        <Card>
          {" "}
          {/* بطاقة الغرض */}
          <p style={{ color: colors.textMuted, fontSize: typography.body.fontSize }}>{texts.description}</p>{" "}
          {/* وصف من القاموس */}
        </Card>{" "}
        {/* نهاية البطاقة */}
      </main>{" "}
      {/* نهاية المحتوى */}
    </> /* نهاية التركيبة */
  ); // نهاية الإرجاع
}
