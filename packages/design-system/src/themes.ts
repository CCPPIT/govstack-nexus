/**
 * ============================================================================
 * خرائط الثيمات الدلالية (Semantic Themes) — GOVSTACK NEXUS
 * خريطة Light/Dark الدلالية المستهلكة من متغيرات CSS في التطبيقات
 * ملاحظة: Dark scaffolded — التفعيل الفعلي مع أول واجهة إعدادات (موثق FE-006 §2)
 * ============================================================================
 */
import { colors } from "./colors"; // استيراد لوحة الألوان من الوحدة المستقلة (بلا دائرة)

export interface SemanticTheme {
  // واجهة الخريطة الدلالية (أسماء أدلالية لا ألوان خام)
  background: string; // خلفية الصفحات
  surface: string; // سطح البطاقات
  text: string; // النص الأساسي
  textMuted: string; // النص الثانوي
  border: string; // الحدود
  primary: string; // اللون الأساسي التفاعلي
  accent: string; // لون التمييز الإيجابي
  danger: string; // لون الخطأ
}

export const lightTheme: SemanticTheme = {
  // الثيم الفاتح الافتراضي — مشتق مباشرة من لوحة الألوان الرسمية
  background: colors.background, // خلفية رمادية فاتحة جداً
  surface: colors.surface, // أبيض للبطاقات
  text: colors.text, // نص داكن شبه أسود
  textMuted: colors.textMuted, // نص ثانوي رمادي
  border: colors.border, // حدود فاتحة
  primary: colors.primary, // أزرق مؤسسي
  accent: colors.accent, // أخضر التمييز
  danger: colors.danger, // أحمر الخطأ
};

export const darkTheme: SemanticTheme = {
  // الثيم الداكن (مسودة أساس — يراجع مع فحص التباين قبل التفعيل)
  background: "#0B1220", // خلفية كحلية داكنة جداً
  surface: "#111A2C", // سطح داكن للبطاقات
  text: "#E8EDF5", // نص فاتح عالي التباين
  textMuted: "#9AA7BD", // نص ثانوي فاتح معتدل
  border: "#25324A", // حدود داكنة
  primary: "#4D8DFF", // أزرق أفتح للتباين على الداكن
  accent: "#22C88A", // أخضر أفتح
  danger: "#F56A88", // أحمر أفتح للقراءة
};
