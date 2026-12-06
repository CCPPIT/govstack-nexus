/**
 * ============================================================================
 * صفحة 404 [locale]/not-found.tsx — GOVSTACK NEXUS
 * ملاحظة موثقة: not-found لا يستقبل معاملات القطعة — النصوص بالافتراضي
 * العربي مع سطر إنجليزي مكمّل (حد مؤقت موثق في تقرير التحقق)
 * ============================================================================
 */
import { getDictionary } from "@nexus/i18n"; // التعريب الرسمي
import Link from "next/link"; // رابط Next الداخلي

export default function LocaleNotFound() {
  // مكون 404
  const dict = getDictionary("ar"); // الافتراضي العربي (قيد not-found موثق)
  const dictEn = getDictionary("en"); // سطر إنجليزي مكمّل
  return (
    <main style={{ padding: 40, textAlign: "center" }}>
      {" "}
      {/* منطقة 404 */}
      <h1 style={{ fontSize: 26, fontWeight: 700, marginBottom: 12 }}>{dict.notFound.title}</h1> {/* العنوان العربي */}
      <p style={{ opacity: 0.8, maxWidth: 640, margin: "0 auto 6px" }}>{dict.notFound.description}</p>{" "}
      {/* الوصف العربي */}
      <p style={{ opacity: 0.6, maxWidth: 640, margin: "0 auto 20px" }}>
        {dictEn.notFound.title} — {dictEn.notFound.description}
      </p>{" "}
      {/* الإنجليزي المكمّل */}
      <Link href="/ar" style={{ fontWeight: 600 }}>
        {dict.notFound.backHome}
      </Link>{" "}
      {/* رابط العودة للجذر العربي */}
    </main> /* نهاية المنطقة */
  ); // نهاية الإرجاع
}
