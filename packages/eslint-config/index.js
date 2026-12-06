/**
 * ============================================================================
 * الإعدادات الموحدة لـ ESLint — GOVSTACK NEXUS (Flat Config)
 * تُستهلك من كل حزمة/تطبيق عبر: eslint.config.mjs يستدعي هذا الملف
 * ============================================================================
 */
import tseslint from "typescript-eslint"; // استيراد حزمة القواعد الرسمية لـ TypeScript

export default [
  // تصدير مصفوفة الإعدادات النهائية
  ...tseslint.configs.recommended, // تفعيل مجموعة القواعد الموصى بها لـ TypeScript
  {
    // كائن إعدادات إضافية لقواعد عامة خاصة بالمستودع
    ignores: ["**/node_modules/**", "**/.next/**", "**/dist/**", "**/coverage/**"], // المجلدات المستبعدة من الفحص
    rules: {
      // قواعد مخصصة معتمدة في GOVSTACK NEXUS
      "@typescript-eslint/no-unused-vars": ["warn", { argsIgnorePattern: "^_" }], // المتغيرات غير المستخدمة: تحذير (مع تجاهل التي تبدأ بـ _)
      "@typescript-eslint/consistent-type-imports": "warn", // تفضيل صيغة type imports لتحسين الأداء والوضوح
      "no-console": ["warn", { allow: ["warn", "error"] }], // منع console.log العادي؛ السماح بـ warn/error فقط
    },
  },
];
