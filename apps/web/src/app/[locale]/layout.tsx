/**
 * ============================================================================
 * التخطيط الجذري اللغوي [locale]/layout.tsx — GOVSTACK NEXUS (FE-002 §2)
 * يضبط lang وdir على مستوى المستند من اللغة الممررة — لا تثبيت صامت للاتجاه
 * ============================================================================
 */
import type { Metadata } from "next"; // نوع بيانات التوصيف
import { notFound } from "next/navigation"; // أداة إرجاع 404
import { getDictionary, getLocaleDirection, isLocale, SUPPORTED_LOCALES } from "@nexus/i18n"; // التعريب الرسمي
import "../../styles/globals.css"; // الأنماط العامة (Tailwind v4 + Theme Tokens)

export function generateStaticParams() {
  // حصر البناء الثابت في اللغات الرسمية حصراً
  return SUPPORTED_LOCALES.map((locale) => ({ locale })); // ar وen
}

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }): Promise<Metadata> {
  // بيانات التوصيف معربة حسب اللغة النشطة
  const { locale } = await params; // استخراج اللغة من الوعود (Next 15)
  const dict = getDictionary(isLocale(locale) ? locale : "ar"); // القاموس للغة الصالحة
  return { title: dict.appName, description: dict.tagline }; // العنوان والوصف من القاموس
}

export default async function LocaleLayout({
  children, // حمولة الصفحات
  params, // وعد معاملات القطعة اللغوية
}: {
  children: React.ReactNode; // نوع الأبناء
  params: Promise<{ locale: string }>; // معاملات Next 15 الواعدة
}) {
  // التخطيط الجذري: التحقق ثم ضبط الاتجاه
  const { locale } = await params; // انتظار المعاملات
  if (!isLocale(locale)) notFound(); // أي لغة غير ar/en = 404 (فحص آلي للقطعة — FE-003 §4)
  const direction = getLocaleDirection(locale); // اتجاه الكتابة المستنتج
  return (
    <html lang={locale} dir={direction}>
      {" "}
      {/* المستند بلغة واتجاه صريحين */}
      <body>{children}</body> {/* جسم المستند بالصفحات */}
    </html> /* نهاية html */
  ); // نهاية الإرجاع
}
