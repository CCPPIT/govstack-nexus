"use client"; // حد الخطأ مكون عميل إلزامياً (يحتاج تفاعل إعادة المحاولة)
/**
 * ============================================================================
 * حد الخطأ [locale]/error.tsx — GOVSTACK NEXUS (FE-015 §2 / FE-013 Safe Rendering)
 * يلتقط أخطاء الشجرة دون كشف تفاصيل داخلية — رسالة معربة من القاموس
 * ============================================================================
 */
import { usePathname } from "next/navigation"; // قراءة المسار لاستنتاج اللغة النشطة
import { getDictionary, isLocale } from "@nexus/i18n"; // التعريب الرسمي
import type { Locale } from "@nexus/shared-types"; // نوع اللغة للإعلان الصريح

export default function LocaleError({
  // ملاحظة: كائن error ملتقط نوعياً في التوقيع ولا يُستبعد تفاصيله للمستخدم (FE-015)
  reset, // دالة إعادة المحاولة من Next.js
}: {
  error: Error & { digest?: string }; // نوع الخطأ مع بصمة اختيارية
  reset: () => void; // إعادة محاولة الشجرة
}) {
  // مكون حد الخطأ المحلي
  const segments = usePathname()?.split("/") ?? []; // تقسيم المسار
  const segment = segments[1] ?? ""; // المقطع الأول من المسار (نطاق آمن)
  const locale: Locale = isLocale(segment) ? segment : "ar"; // ضيق النوع عبر الحراسة ثم الافتراضي
  const dict = getDictionary(locale); // النصوص المعربة
  return (
    <main style={{ padding: 40, textAlign: "center", fontFamily: "inherit" }}>
      {" "}
      {/* منطقة رسالة الخطأ */}
      <h1 style={{ fontSize: 26, fontWeight: 700, marginBottom: 12 }}>{dict.errors.title}</h1> {/* العنوان المعرب */}
      <p style={{ color: "inherit", opacity: 0.8, maxWidth: 640, margin: "0 auto 20px" }}>
        {dict.errors.description}
      </p>{" "}
      {/* الوصف الآمن */}
      <button onClick={reset} style={{ padding: "8px 20px", cursor: "pointer", borderRadius: 8 }}>
        {" "}
        {/* زر إعادة المحاولة المتاح بلوحة المفاتيح أصلاً */}
        {dict.errors.backHome} {/* نص الزر المعرب */}
      </button>{" "}
      {/* نهاية الزر */}
    </main> /* نهاية المنطقة */
  ); // نهاية الإرجاع
}
