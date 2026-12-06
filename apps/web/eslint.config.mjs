/**
 * ============================================================================
 * إعدادات ESLint لتطبيق الويب — GOVSTACK NEXUS (تفعيل مهمة lint في turbo.json)
 * تستهلك الإعدادات الموحدة من حزمة @nexus/eslint-config (قرار REP-005)
 * ============================================================================
 */
import sharedConfig from "@nexus/eslint-config"; // استيراد مصفوفة الإعدادات الموحدة (Flat Config) من الحزمة المشتركة
import { FlatCompat } from "@eslint/eslintrc"; // تكييف إعدادات Next.js التقليدية مع ESLint Flat Config

const compat = new FlatCompat({ baseDirectory: import.meta.dirname }); // تحديد جذر إعدادات التطبيق لتسوية الامتدادات

export default [
  ...compat.extends("next/core-web-vitals", "next/typescript"), // تفعيل قواعد Next.js الأساسية وإمكانية الوصول وTypeScript
  ...sharedConfig, // إضافة قواعد GOVSTACK NEXUS المشتركة والاستبعادات العامة
]; // تصدير الإعدادات الكاملة لتطبيق الويب
