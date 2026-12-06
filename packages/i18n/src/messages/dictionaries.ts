/**
 * ============================================================================
 * القواميس المجزأة (Namespaced Dictionaries) — GOVSTACK NEXUS
 * بنية locales/{ar,en}/{common,navigation,validation}.json وفق خطة 10.4 §10
 * getDictionary يحافظ على الواجهة المدمجة المتوافقة مع المستهلكين القائمين
 * ============================================================================
 */
import arCommon from "../../locales/ar/common.json"; // القاموس العربي العام
import arNavigation from "../../locales/ar/navigation.json"; // القاموس العربي للتنقل
import arValidation from "../../locales/ar/validation.json"; // القاموس العربي للتحقق
import enCommon from "../../locales/en/common.json"; // القاموس الإنجليزي العام
import enNavigation from "../../locales/en/navigation.json"; // القاموس الإنجليزي للتنقل
import enValidation from "../../locales/en/validation.json"; // القاموس الإنجليزي للتحقق
import type { Locale, PortalId } from "@nexus/shared-types"; // أنواع اللغة والبوابة من الأنواع المشتركة
import { DEFAULT_LOCALE } from "../config/locales"; // اللغة الافتراضية من التكوين

export interface PortalTexts {
  // نصوص البوابة الواحدة المعربة (عنوان ووصف)
  title: string; // العنوان المعروض
  description: string; // الوصف المعروض
}

export interface MessageNamespaces {
  // هيئة الرسائل المجزأة (مستقبلياً مصدر next-intl عند اعتماده — D-15)
  common: typeof arCommon; // مساحة النصوص العامة
  navigation: typeof arNavigation; // مساحة التنقل
  validation: typeof arValidation; // مساحة رسائل التحقق
}

type FlatDictionary = typeof arCommon & { nav: typeof arNavigation.nav }; // القاموس المدمج: العام + nav من التنقل

function flatten(common: typeof arCommon, navigation: typeof arNavigation): FlatDictionary {
  // دمج مساحتي common وnavigation في القاموس المدمج المتوافق مع المستهلكين القائمين
  return { ...common, nav: navigation.nav }; // النشر المدمج
}

const arFlat: FlatDictionary = flatten(arCommon, arNavigation); // القاموس العربي المدمج
const enFlat: FlatDictionary = flatten(enCommon, enNavigation); // القاموس الإنجليزي المدمج

export function getMessages(locale: Locale = DEFAULT_LOCALE): MessageNamespaces {
  // جلب الرسائل المجزأة كاملة للغة المطلوبة
  return locale === "en"
    ? { common: enCommon, navigation: enNavigation, validation: enValidation } // الإنجليزية
    : { common: arCommon, navigation: arNavigation, validation: arValidation }; // العربية (الافتراضي)
}

export function getDictionary(locale: Locale = DEFAULT_LOCALE): FlatDictionary {
  // الواجهة المدمجة المتوافقة (appName · nav · hero · portals · footer ...) — alias توافقي موثق
  return locale === "en" ? enFlat : arFlat; // القاموس المدمج للغة المطلوبة
}

export function getValidationMessages(locale: Locale = DEFAULT_LOCALE): typeof arValidation {
  // رسائل التحقق المعربة للنماذج (FE-012) — لا رسائل ثابتة بالكود
  return locale === "en" ? enValidation : arValidation; // مساحة validation للغة المطلوبة
}

export function getPortalTexts(locale: Locale = DEFAULT_LOCALE, id: PortalId): PortalTexts {
  // نصوص البوابة الواحدة من القاموس — المصدر الوحيد للعناوين والأوصاف (انتقلت من site-config)
  const texts = (getDictionary(locale).portals as Record<PortalId, PortalTexts | undefined>)[id]; // وصول مفهرس تحت noUncheckedIndexedAccess
  return texts ?? { title: id, description: "" }; // سقوط آمن نظري (لا يحدث: كل PortalId له نصوص)
}
