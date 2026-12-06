/**
 * ============================================================================
 * مكون البطاقة الموحد (Card) — GOVSTACK NEXUS UI
 * سطح عرض موحد للبطاقات في كل البوابات مشتق من Design Tokens
 * ============================================================================
 */
import { colors, radii, spacing } from "@nexus/design-system"; // استيراد رموز التصميم المطلوبة للبطاقة
import { cn } from "@nexus/utilities"; // استيراد دالة دمج أسماء الأصناف

export interface CardProps {
  // واجهة خصائص البطاقة
  className?: string; // أصناف CSS إضافية من المستهلك
  children: React.ReactNode; // محتوى البطاقة (أي عناصر)
}

export function Card({ className, children }: CardProps) {
  // تعريف مكون البطاقة
  const style: React.CSSProperties = {
    // النمط الثابت للبطاقة مشتق من الـ Tokens
    backgroundColor: colors.surface, // خلفية بيضاء من الـ Tokens
    border: `1px solid ${colors.border}`, // حد فاتح موحد حول البطاقة
    borderRadius: radii.lg, // استدارة كبيرة مناسبة للبطاقات
    padding: spacing.lg, // حشوة داخلية متساوية من الـ Tokens
    boxShadow: "0 1px 3px rgba(15, 23, 42, 0.08)", // ظل خفيف يعطي عمقاً بصرياً
  }; // نهاية النمط

  return (
    <div style={style} className={cn(className)}>
      {children}
    </div>
  ); // إرجاع عنصر div بحمولة البطاقة
}
