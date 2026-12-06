/**
 * ============================================================================
 * Middleware اللغوي — تطبيق الويب GOVSTACK NEXUS (FE-003 §3)
 * كشف اللغة وتحويل المسارات البادئة-بلا-لغة إلى /{locale}/... مع استثناءات آمنة
 * ============================================================================
 */
import { NextResponse, type NextRequest } from "next/server"; // أدوات الوسيط من Next.js
import { DEFAULT_LOCALE, SUPPORTED_LOCALES } from "@nexus/i18n"; // تكوين اللغات من الحزمة الرسمية
import type { Locale } from "@nexus/shared-types"; // نوع اللغة الموحد

function detectLocale(request: NextRequest): Locale {
  // كشف اللغة: كوكي المستخدم ثم ترويسة المتصفح ثم الافتراضي العربي
  const cookieLocale = request.cookies.get("NEXT_LOCALE")?.value; // كوكي تفضيل اللغة إن وجد
  if (cookieLocale && isSupported(cookieLocale)) return cookieLocale; // كوكي صالح = الأولوية الأولى
  const header = request.headers.get("accept-language") ?? ""; // ترويسة لغة المتصفح
  const preferred = header.split(",")[0]?.split("-")[0]?.toLowerCase(); // اللغة الأولى قبل الفاصلة ودون الإقليم
  if (preferred && isSupported(preferred)) return preferred; // لغة المتصفح إن كانت مدعومة
  return DEFAULT_LOCALE; // الافتراضي: العربية
}

function isSupported(value: string): value is Locale {
  // حراسة نوعية: هل القيمة ضمن اللغات المدعومة؟
  return (SUPPORTED_LOCALES as readonly string[]).includes(value); // مقارنة صريحة بالقائمة الرسمية
}

export function middleware(request: NextRequest) {
  // نقطة دخول الوسيط: تحويل أو مرور
  const pathname = request.nextUrl.pathname; // المسار الحالي
  const hasLocale = SUPPORTED_LOCALES.some(
    // هل المسار مسبوق بلغة مدعومة؟
    (locale) => pathname === `/${locale}` || pathname.startsWith(`/${locale}/`), // /ar أو /ar/...
  ); // نهاية الفحص
  if (hasLocale) return NextResponse.next(); // مسار لغوي سليم = مرور مباشر
  const url = request.nextUrl.clone(); // نسخة قابلة للتعديل من الرابط
  url.pathname = `/${detectLocale(request)}${pathname === "/" ? "" : pathname}`; // إلحاق اللغة (الجذر بلا شرطة مزدوجة)
  return NextResponse.redirect(url); // تحويل آمن داخلي حصراً — لا توجيه لسلطة خارجية (FE-013)
}

export const config = {
  // تكوين المطابقة: كل المسارات عدا أصول Next والـ API والملفات ذات الامتدادات
  matcher: ["/((?!_next|api|.*\\..*).*)"], // استثناء _next وapi وfavicon وrobots وغيرها
};
