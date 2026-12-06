/**
 * ============================================================================
 * مكون الزر الموحد (Button) — GOVSTACK NEXUS UI
 * يستهلك رموز التصميم من @nexus/design-system ويُستخدم في كل بوابات المنصة
 * ============================================================================
 */
"use client"; // تعريف المكون كمكون عميل لتمكين معالجات الأحداث عند استخدامه تفاعلياً

import { colors, radii, spacing } from "@nexus/design-system"; // استيراد رموز التصميم (الألوان والمسافات والاستدارات)
import { cn } from "@nexus/utilities"; // استيراد دالة دمج أسماء الأصناف

export type ButtonVariant = "primary" | "secondary" | "outline" | "ghost"; // أنماط الزر الأربعة المعتمدة في النظام

export type ButtonSize = "sm" | "md" | "lg"; // أحجام الزر الثلاثة المعتمدة

export interface ButtonProps {
  // واجهة خصائص الزر
  variant?: ButtonVariant; // نمط الزر (افتراضياً primary)
  size?: ButtonSize; // حجم الزر (افتراضياً md)
  href?: string; // عند تمرير رابط يتحول الزر إلى عنصر <a> قابل للتنقل
  disabled?: boolean; // حالة التعطيل (تنطبق على الزر فقط وليس الرابط)
  className?: string; // أصناف CSS إضافية من المستهلك
  children: React.ReactNode; // محتوى الزر (نص أو عناصر)
  onClick?: () => void; // معالج النقر الاختياري
}

const variantStyles: Record<ButtonVariant, React.CSSProperties> = {
  // خريطة أنماط كل نوع من الزر مشتقة من الـ Tokens
  primary: { backgroundColor: colors.primary, color: colors.surface, border: "none" }, // النمط الأساسي: خلفية زرقاء ونص أبيض بلا حدود
  secondary: { backgroundColor: colors.accent, color: colors.surface, border: "none" }, // النمط الثانوي: خلفية خضراء ونص أبيض
  outline: { backgroundColor: "transparent", color: colors.primary, border: `1px solid ${colors.primary}` }, // النمط المفرغ: شفاف بنص وحدود زرقاء
  ghost: { backgroundColor: "transparent", color: colors.text, border: "none" }, // النمط الشبح: شفاف بنص داكن بلا حدود
};

const sizeStyles: Record<ButtonSize, React.CSSProperties> = {
  // خريطة أنماط كل حجم من الزر
  sm: { padding: `${spacing.xs}px ${spacing.sm + 2}px`, fontSize: 13 }, // الحجم الصغير: حشوة أقل وخط أصغر
  md: { padding: `${spacing.sm + 2}px ${spacing.md}px`, fontSize: 15 }, // الحجم المتوسط: الحشوة الافتراضية
  lg: { padding: `${spacing.sm + 4}px ${spacing.lg}px`, fontSize: 17 }, // الحجم الكبير: حشوة وخط أكبر للأزرار الرئيسية
};

export function Button({
  variant = "primary",
  size = "md",
  href,
  disabled,
  className,
  children,
  onClick,
}: ButtonProps) {
  // تعريف مكون الزر بقيم افتراضية
  const style: React.CSSProperties = {
    // حساب النمط النهائي بدمج الأنماط الأساسية مع أنماط النوع والحجم
    display: "inline-flex", // تخطيط مرن أفقي لتوسيط المحتوى
    alignItems: "center", // توسيط رأسي للمحتوى
    justifyContent: "center", // توسيط أفقي للمحتوى
    borderRadius: radii.md, // استدارة متوسطة من الـ Tokens
    fontWeight: 600, // وزن خط نصف عريض للوضوح
    cursor: disabled ? "not-allowed" : "pointer", // مؤشر مناسب حسب حالة التعطيل
    opacity: disabled ? 0.55 : 1, // تخفيت المظهر عند التعطيل
    textDecoration: "none", // إزالة تسطير الروابط عند التحول لـ <a>
    transition: "background-color 0.15s ease, opacity 0.15s ease", // انتقال ناعم للألوان عند التفاعل
    ...variantStyles[variant], // تطبيق نمط النوع المختار
    ...sizeStyles[size], // تطبيق نمط الحجم المختار
  }; // نهاية حساب النمط

  if (href) {
    // إذا مُرر رابط، يصير الزر رابطاً للتنقل
    return (
      <a href={href} style={style} className={cn(className)} onClick={onClick}>
        {" "}
        {/* عنصر رابط بنفس مظهر الزر */}
        {children} {/* عرض محتوى الزر/الرابط */}
      </a> // نهاية الرابط
    ); // نهاية الإرجاع للرابط
  }

  return (
    <button type="button" style={style} disabled={disabled} className={cn(className)} onClick={onClick}>
      {" "}
      {/* عنصر زر حقيقي */}
      {children} {/* عرض محتوى الزر */}
    </button> // نهاية الزر
  ); // نهاية الإرجاع للزر
}
