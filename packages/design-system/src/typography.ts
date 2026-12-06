/**
 * ============================================================================
 * مقياس الطباعة (Typography Scale) — GOVSTACK NEXUS
 * المصدر الوحيد لأحجام ووزنات وارتفاعات الخط المعتمدة عبر كل البوابات
 * ============================================================================
 */
export const typography = {
  // مقياس الطباعة الموحد (قيم بكسل مستقرة تتوسع ولا تتغير retroactively)
  display: { fontSize: 34, fontWeight: 800, lineHeight: 1.2 }, // العناوين الكبرى (البطل)
  h1: { fontSize: 26, fontWeight: 700, lineHeight: 1.3 }, // عنوان الصفحة الرئيسي
  h2: { fontSize: 22, fontWeight: 700, lineHeight: 1.35 }, // عنوان القسم
  h3: { fontSize: 18, fontWeight: 700, lineHeight: 1.4 }, // عنوان البطاقة
  body: { fontSize: 15, fontWeight: 400, lineHeight: 1.6 }, // النص الأساسي
  small: { fontSize: 14, fontWeight: 400, lineHeight: 1.6 }, // النص الثانوي
  caption: { fontSize: 13, fontWeight: 400, lineHeight: 1.5 }, // التسميات والتذييل
} as const; // as const لتثبيت القيم واستنتاج الأنواع الحرفية
