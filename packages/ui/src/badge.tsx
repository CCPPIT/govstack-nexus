/**
 * ============================================================================
 * مكون الشارة الموحد (Badge) — GOVSTACK NEXUS UI
 * شارة حالة صغيرة لعرض الوسوم والحالات (مثل "قيد التنفيذ")
 * ============================================================================
 */
import { colors, radii, spacing } from "@nexus/design-system"; // استيراد رموز التصميم المطلوبة للشارة
import { cn } from "@nexus/utilities"; // استيراد دالة دمج أسماء الأصناف

export interface BadgeProps {
  // واجهة خصائص الشارة
  tone?: "neutral" | "success" | "danger"; // درجة لون الشارة (افتراضياً محايدة)
  className?: string; // أصناف CSS إضافية من المستهلك
  children: React.ReactNode; // محتوى الشارة (نص عادة)
}

export function Badge({ tone = "neutral", className, children }: BadgeProps) {
  // تعريف مكون الشارة بقيمة افتراضية
  const toneColors = {
    // خريطة ألوان كل درجة مشتقة من الـ Tokens
    neutral: { backgroundColor: colors.background, color: colors.textMuted }, // الدرجة المحايدة: خلفية رمادية فاتحة
    success: { backgroundColor: colors.accent, color: colors.surface }, // درجة النجاح: خلفية خضراء
    danger: { backgroundColor: colors.danger, color: colors.surface }, // درجة الخطر: خلفية حمراء
  } as const; // تثبيت خريطة الألوان

  const style: React.CSSProperties = {
    // النمط الثابت للشارة
    display: "inline-block", // عرض ضمن السطر مع إمكانية الحشوة
    borderRadius: radii.full, // استدارة كاملة (شكل كبسولة)
    padding: `${spacing.xs}px ${spacing.sm + 2}px`, // حشوة صغيرة متناسقة
    fontSize: 12, // خط صغير مناسب للشارات
    fontWeight: 600, // وزن نصف عريض للوضوح
    ...toneColors[tone], // تطبيق ألوان الدرجة المختارة
  }; // نهاية النمط

  return (
    <span style={style} className={cn(className)}>
      {children}
    </span>
  ); // إرجاع عنصر span بحمولة الشارة
}
