/**
 * ============================================================================
 * اختبارات رموز التصميم — GOVSTACK NEXUS (FE-006 §4 / FE-014 §1)
 * التباين WCAG يفحص رياضياً — أي لون يكسر الوصولية يكسر الاختبار
 * ============================================================================
 */
import { describe, expect, it } from "vitest"; // أدوات vitest
import { colors, spacing, radii, typography, shadows, breakpoints, lightTheme, darkTheme } from "../src/index"; // الرموز عبر الـ Public API

function luminance(hex: string): number {
  // حساب الإضاءة النسبية WCAG من لون hex
  const raw = hex.replace("#", ""); // إزالة علامة #
  const channels = [0, 2, 4].map((i) => parseInt(raw.slice(i, i + 2), 16) / 255); // قنوات RGB مقياس 0-1
  const linear = channels.map((c) => (c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4)); // الخطية اللونية
  return 0.2126 * linear[0]! + 0.7152 * linear[1]! + 0.0722 * linear[2]!; // الإضاءة النسبية (L)
}

function contrast(a: string, b: string): number {
  // نسبة التباين WCAG بين لونين
  const [l1, l2] = [luminance(a), luminance(b)].sort((x, y) => y - x); // الأفتح ثم الأغمق
  return (l1! + 0.05) / (l2! + 0.05); // المعادلة الرسمية
}

describe("بنية الرموز", () => {
  it("كل الألوان بصيغة hex سليمة", () => {
    for (const value of Object.values(colors)) expect(value).toMatch(/^#[0-9A-F]{6}$/i); // نمط #RRGGBB
  });
  it("مقياس المسافات متدرج تصاعدياً", () => {
    const values = Object.values(spacing); // قيم المقياس
    expect([...values].sort((a, b) => a - b)).toEqual(values); // مرتبة أصلاً
  });
  it("نقاط التوقف متدرجة ومطابقة لافتراضيات Tailwind", () => {
    expect(breakpoints).toEqual({ sm: 640, md: 768, lg: 1024, xl: 1280 }); // المطابقة الموثقة FE-007
  });
  it("مقياس الطباعة وظلال الارتفاع مكتملة", () => {
    expect(Object.keys(typography)).toEqual(["display", "h1", "h2", "h3", "body", "small", "caption"]); // المستويات السبعة
    expect(Object.keys(shadows)).toEqual(["sm", "md", "lg"]); // المستويات الثلاثة
  });
});

describe("تباين الألوان (WCAG AA — 4.5:1 للنصوص)", () => {
  it("النص الأساسي على السطح والخلفية والثانوي على السطح", () => {
    expect(contrast(colors.text, colors.surface)).toBeGreaterThanOrEqual(4.5); // النص على البطاقات
    expect(contrast(colors.text, colors.background)).toBeGreaterThanOrEqual(4.5); // النص على الخلفية
    expect(contrast(colors.textMuted, colors.surface)).toBeGreaterThanOrEqual(4.5); // الثانوي على البطاقات
  });
  it("الثيم الداكن المسودّ يلتزم الحد الأدنى للنصوص", () => {
    expect(contrast(darkTheme.text, darkTheme.surface)).toBeGreaterThanOrEqual(4.5); // نص فاتح على سطح داكن
    expect(contrast(darkTheme.text, darkTheme.background)).toBeGreaterThanOrEqual(4.5); // على الخلفية الداكنة
  });
  it("الثيم الفاتح يطابق لوحة الألوان الرسمية", () => {
    expect(lightTheme.primary).toBe(colors.primary); // الاتساق بين الخريطة واللوحة
  });
});
