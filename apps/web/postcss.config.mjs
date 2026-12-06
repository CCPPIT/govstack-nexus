/**
 * ============================================================================
 * تكوين PostCSS — تطبيق الويب GOVSTACK NEXUS (FE-007 §2)
 * إدخال Tailwind v4 عبر إضافة PostCSS الرسمية (بدون config JS — CSS-first)
 * ============================================================================
 */
const config = {
  // كائن إعدادات PostCSS
  plugins: {
    "@tailwindcss/postcss": {}, // إضافة Tailwind الرسمية — تعالج globals.css (@import/@theme/@source)
  }, // نهاية الإضافات
}; // نهاية الكائن

export default config; // التصدير للاستهلاك
