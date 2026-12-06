/**
 * ============================================================================
 * ودجت بطاقة البوابة (PortalCard) — طبقة Widgets في Feature-Sliced Design
 * بطاقة البوابة الواحدة — العنوان والوصف والرابط كلها لغوية من القاموس
 * ============================================================================
 */
import { Card, Badge } from "@nexus/ui"; // مكونات الواجهة عبر الـ Public API
import { colors, spacing } from "@nexus/design-system"; // رموز التصميم
import { getPortalTexts, getDictionary, getLocaleDirection, localeHref } from "@nexus/i18n"; // التعريب والاتجاه والروابط
import type { Locale } from "@nexus/shared-types"; // نوع اللغة
import type { PortalDefinition } from "@/shared"; // تعريف البوابة من الطبقة المشتركة

export interface PortalCardProps {
  // خصائص البطاقة
  portal: PortalDefinition; // بيانات البوابة (المعرّف والرابط)
  locale: Locale; // اللغة النشطة
}

export function PortalCard({ portal, locale }: PortalCardProps) {
  // بطاقة البوابة
  const texts = getPortalTexts(locale, portal.id); // نصوص البوابة من القاموس
  const dict = getDictionary(locale); // القاموس العام
  const isRtl = getLocaleDirection(locale) === "rtl"; // اتجاه الكتابة لانتقاء السهم
  const titleStyle: React.CSSProperties = {
    // نمط العنوان
    fontSize: 18, // حجم عنوان البطاقة
    fontWeight: 700, // وزن عريض
    color: colors.text, // لون النص الأساسي
    marginBottom: spacing.sm, // مسافة أسفل العنوان
  }; // نهاية النمط
  const descStyle: React.CSSProperties = {
    // نمط الوصف
    fontSize: 14, // حجم الوصف
    color: colors.textMuted, // اللون الثانوي
    marginBottom: spacing.md, // مسافة قبل الرابط
  }; // نهاية النمط
  return (
    <Card>
      {" "}
      {/* بطاقة السطح الموحدة */}
      <Badge tone="neutral">{portal.id}</Badge> {/* شارة المعرّف */}
      <h3 style={titleStyle}>{texts.title}</h3> {/* العنوان اللغوي */}
      <p style={descStyle}>{texts.description}</p> {/* الوصف اللغوي */}
      <a
        // رابط الدخول واعياً باللغة وباتجاه السهم
        href={localeHref(locale, portal.href)} // رابط مسبوق باللغة
        style={{ fontSize: 14, fontWeight: 600, textDecoration: "none" }} // نمط الرابط
      >
        {dict.portals.enter} {isRtl ? "←" : "→"} {/* نص الدخول مع سهم متجهم */}
      </a>{" "}
      {/* نهاية الرابط */}
    </Card> /* نهاية البطاقة */
  ); // نهاية الإرجاع
}
