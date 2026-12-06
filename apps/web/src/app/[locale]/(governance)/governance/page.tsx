/**
 * ============================================================================
 * صفحة /{locale}governance — بوابة governance (حاوية مرحلة التأسيس)
 * القالب الموحد يعرض نصوص البوابة من القاموس — لا نصوص ثابتة بالكود (خطة 10.4 §10)
 * ============================================================================
 */
import { notFound } from "next/navigation"; // أداة 404
import { isLocale } from "@nexus/i18n"; // حراسة اللغة
import { PortalPlaceholder } from "@/widgets/portal-placeholder"; // القالب الموحد من طبقة Widgets

export default async function GovernancePortalPage({ params }: { params: Promise<{ locale: string }> }) {
  // صفحة البوابة — معاملات Next 15 الواعدة
  const { locale } = await params; // انتظار اللغة
  if (!isLocale(locale)) notFound(); // لغة غير رسمية = 404
  return <PortalPlaceholder locale={locale} portalId="governance" />; // القالب الموحد باللغة النشطة
}
