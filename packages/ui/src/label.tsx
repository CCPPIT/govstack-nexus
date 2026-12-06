/**
 * ============================================================================
 * مكون التسمية (Label Primitive) — GOVSTACK NEXUS
 * تسمية حقل متاحة (Accessible) مرتبطة إلزامياً بالحقل عبر htmlFor
 * ============================================================================
 */
import type { LabelHTMLAttributes } from "react"; // استيراد نوع خصائص التسمية

export type LabelProps = LabelHTMLAttributes<HTMLLabelElement>; // شفافية كاملة لخصائص label الأصلية

export function Label({ className, ...props }: LabelProps) {
  // مكون التسمية الأساسي
  const classes = [
    // أصناف Tailwind الموحدة
    "block", // كتلة مستقلة فوق الحقل
    "text-sm", // حجم نص صغير مقروء
    "font-medium", // وزن متوسط للتمييز
    "text-text", // لون النص الأساسي من الرموز
    "mb-1", // هامش سفلي منطقي قبل الحقل
    className ?? "", // أصناف إضافية من المستهلك
  ]
    .filter(Boolean) // إزالة الفارغة
    .join(" "); // دمج الأصناف
  return <label className={classes} {...props} />; // عنصر label أصلي — الربط للحقول عبر htmlFor من المستهلك
}
