/**
 * ============================================================================
 * مكون الحقل (Input Primitive) — GOVSTACK NEXUS
 * حقل إدخال أصلي متوافق مع RTL/LTR عبر خصائص منطقية، مع حالات وصولية مدمجة
 * ملاحظة: بلا "use client" — قابل للعرض في RSC؛ المستهلك يضيف التفاعل في عميله
 * ============================================================================
 */
import type { InputHTMLAttributes } from "react"; // استيراد نوع خصائص الحقل من React

export type InputProps = InputHTMLAttributes<HTMLInputElement>; // خصائص الحقل = خصائص input الأصلي (شفافية كاملة)

export function Input({ className, ...props }: InputProps) {
  // مكون الحقل الأساسي — يمرر كل الخصائص الأصلية
  const classes = [
    // أصناف Tailwind الموحدة من Theme Tokens (المعرفة في تطبيق المستهلك)
    "w-full", // امتداد كامل داخل الحاوية
    "rounded-md", // استدارة قياسية من الرموز
    "border border-border", // حد بلون الحدود الرسمي
    "bg-surface", // خلفية السطح الموحدة
    "px-3 py-2", // حشوات منطقية متماثلة (آمنة RTL/LTR)
    "text-sm text-text", // حجم نص النموذج بلون النص الأساسي
    "placeholder:text-muted", // لون النص الإرشادي الثانوي
    "focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-primary", // مؤشر تركيز واضح (a11y)
    "disabled:opacity-50", // تخفيف الحقل المعطل
    className ?? "", // أصناف إضافية من المستهلك عند الحاجة
  ]
    .filter(Boolean) // إزالة الفارغة
    .join(" "); // دمج الأصناف بمسافة واحدة
  return <input className={classes} {...props} />; // عنصر input أصلي بالأصناف الموحدة
}
