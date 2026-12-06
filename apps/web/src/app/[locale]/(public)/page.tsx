/**
 * ============================================================================
 * صفحة /{locale} — البوابة العامة (الصفحة الرئيسية للمنصة)
 * باريل app/ يتحقق من اللغة ويفوض التركيب لطبقة Pages (FSD) — لا منطق هنا
 * ============================================================================
 */
import { notFound } from "next/navigation"; // أداة 404
import { isLocale } from "@nexus/i18n"; // حراسة اللغة الرسمية
import { HomePage } from "@/pages/_index"; // صفحة الرئيسية من طبقة Pages

export default async function PublicPortalPage({ params }: { params: Promise<{ locale: string }> }) {
  // صفحة الجذر اللغوية — معاملات Next 15 الواعدة
  const { locale } = await params; // انتظار اللغة
  if (!isLocale(locale)) notFound(); // لغة غير رسمية = 404
  return <HomePage locale={locale} />; // التركيب في طبقة Pages/Widgets باللغة النشطة
}
