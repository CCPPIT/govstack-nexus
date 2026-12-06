/**
 * ============================================================================
 * اختبارات حزمة التعريب — GOVSTACK NEXUS (FE-008 / FE-009)
 * القواميس المجزأة · اتساق ar/en · الاتجاهات · الروابط اللغوية
 * ============================================================================
 */
import { describe, expect, it } from "vitest"; // أدوات vitest
import {
  DEFAULT_LOCALE,
  SUPPORTED_LOCALES,
  isLocale,
  getDictionary,
  getMessages,
  getValidationMessages,
  getPortalTexts,
  getLocaleDirection,
  isRtlLocale,
  localeHref,
} from "../src/index"; // الـ Public API حصراً
import arCommon from "../locales/ar/common.json"; // مرجع مقارنة الاتساق
import enCommon from "../locales/en/common.json"; // الطرف الآخر للمقارنة

describe("التكوين والحراسة", () => {
  it("اللغة الافتراضية عربية والقائمة لغتين", () => {
    expect(DEFAULT_LOCALE).toBe("ar"); // العربية الافتراضية
    expect(SUPPORTED_LOCALES).toEqual(["ar", "en"]); // اللغات الرسمية
    expect(isLocale("ar") && isLocale("en")).toBe(true); // كلتاهما صالحة
    expect(isLocale("fr")).toBe(false); // لغة غير مدعومة تُرفض
  });
});

describe("القاموس المدمج (توافق المستهلكين)", () => {
  it("appName نص غير فارغ للغتين", () => {
    expect(getDictionary("ar").appName.length).toBeGreaterThan(0); // عربي
    expect(getDictionary("en").appName).toContain("GOVSTACK"); // إنجليزي بالاسم الرسمي
  });
  it("مفاتيح التنقل متوفرة في القاموس المدمج", () => {
    expect(getDictionary("ar").nav.home.length).toBeGreaterThan(0); // nav مدموجة
  });
});

describe("اتساق القواميس ar/en (parity)", () => {
  it("مفاتيح common متطابقة بنيوياً بين اللغتين", () => {
    expect(Object.keys(enCommon).sort()).toEqual(Object.keys(arCommon).sort()); // المستوى الأول
    expect(Object.keys(enCommon.portals).sort()).toEqual(Object.keys(arCommon.portals).sort()); // البوابات الست كاملة
  });
  it("رسائل التحقق متطابقة المفاتيح للغتين", () => {
    expect(Object.keys(getValidationMessages("en"))).toEqual(Object.keys(getValidationMessages("ar"))); // FE-012
  });
});

describe("الرسائل المجزأة", () => {
  it("المساحات الثلاث متوفرة لكل لغة", () => {
    for (const locale of ["ar", "en"] as const) {
      const m = getMessages(locale); // الجلب
      expect(Object.keys(m).sort()).toEqual(["common", "navigation", "validation"]); // البنية الرسمية
    }
  });
});

describe("نصوص البوابات الست (C-06)", () => {
  it("كل بوابة لها عنوان ووصف للغتين", () => {
    for (const id of ["public", "government", "provider", "architect", "admin", "governance"] as const) {
      const t = getPortalTexts("ar", id); // عربي
      expect(t.title.length).toBeGreaterThan(0); // عنوان
      expect(t.description.length).toBeGreaterThan(0); // وصف
      expect(getPortalTexts("en", id).title.length).toBeGreaterThan(0); // إنجليزي
    }
  });
});

describe("الاتجاهات والروابط", () => {
  it("العربية RTL والإنجليزية LTR", () => {
    expect(getLocaleDirection("ar")).toBe("rtl"); // عربي
    expect(getLocaleDirection("en")).toBe("ltr"); // إنجليزي
    expect(isRtlLocale("ar")).toBe(true); // المؤشر المنطقي
  });
  it("بناء الروابط اللغوية سليم", () => {
    expect(localeHref("ar", "/")).toBe("/ar"); // الجذر
    expect(localeHref("en", "/dashboard")).toBe("/en/dashboard"); // مسار بوابة
  });
});
