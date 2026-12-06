/**
 * ============================================================================
 * ودجت شبكة البوابات (PortalGrid) — طبقة Widgets في Feature-Sliced Design
 * شبكة بطاقات البوابات الست باستخدام تعريفات الطبقة المشتركة والنصوص اللغوية
 * ============================================================================
 */
import { PortalCard } from "./portal-card"; // بطاقة البوابة من نفس الطبقة
import { PORTALS } from "@/shared"; // تعريفات البوابات الست
import type { Locale } from "@nexus/shared-types"; // نوع اللغة

export interface PortalGridProps {
  // خصائص الشبكة
  locale: Locale; // اللغة النشطة
}

export function PortalGrid({ locale }: PortalGridProps) {
  // شبكة البوابات
  const gridStyle: React.CSSProperties = {
    // نمط الشبكة
    display: "grid", // تخطيط شبكي
    gridTemplateColumns: "repeat(auto-fill, minmax(260px, 1fr))", // أعمدة متكيفة
    gap: 16, // مسافة موحدة
    width: "100%", // امتداد كامل
  }; // نهاية النمط
  return (
    <div style={gridStyle}>
      {" "}
      {/* حاوية الشبكة */}
      {PORTALS.map((portal) => (
        // بطاقة لكل بوابة من الست — اللغة تمرر لكل بطاقة
        <PortalCard key={portal.id} portal={portal} locale={locale} /> // البطاقة المعرّفة بالمفتاح
      ))}
    </div> /* نهاية الشبكة */
  ); // نهاية الإرجاع
}
