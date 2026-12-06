/**
 * ============================================================================
 * إعدادات الموقع الموحدة (Site Config) — الطبقة المشتركة Shared في FSD
 * تعريف بوابات المنصة الست بمعرفاتها ومساراتها فقط — نصوص العرض في القاموس
 * (انتقلت title/description إلى @nexus/i18n وفق خطة 10.4 §10: مصدر واحد للنصوص)
 * ============================================================================
 */
import type { PortalId } from "@nexus/shared-types"; // نوع معرّف البوابة من الأنواع المشتركة

export interface PortalDefinition {
  // واجهة تعريف البوابة الواحدة (بنيوية فقط)
  id: PortalId; // معرّف البوابة الرسمي
  href: string; // المسار الجذري للبوابة داخل التطبيق (يُسبق باللغة عند البناء)
}

export const PORTALS: readonly PortalDefinition[] = [
  // البوابات الست المعتمدة (القرار REP-002 + تسوية C-06)
  { id: "public", href: "/" }, // البوابة العامة — الجذر
  { id: "government", href: "/dashboard" }, // الجهات الحكومية
  { id: "provider", href: "/portal" }, // المزودون
  { id: "architect", href: "/workspace" }, // المعماريون
  { id: "admin", href: "/admin" }, // الإدارة التشغيلية
  { id: "governance", href: "/governance" }, // الحوكمة (C-06 — منفذة في 10.4)
] as const; // تثبيت القائمة
