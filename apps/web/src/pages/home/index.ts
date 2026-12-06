/**
 * وحدة صفحة الرئيسية — طبقة Pages في Feature-Sliced Design
 * ملاحظة معمارية (تعارض Next.js × FSD):
 * Next.js يفحص src/pages/ كنظام Pages Router ويشترط default export لأي ملف برمجي فيه،
 * لذا تحتفظ هذه الطبقة بملفات .ts فقط (مستبعدة من الفحص عبر pageExtensions في next.config.mjs)
 * ويعيش مكون تركيب الصفحة (JSX) في طبقة widgets — والاتجاه pages → widgets مسموح في FSD.
 */
export { HomePage } from "@/widgets/home-page"; // تركيب الصفحة موجود في الودجت ويُصدَّر من هنا
