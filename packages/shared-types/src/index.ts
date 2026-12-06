/**
 * ============================================================================
 * الأنواع المشتركة (Shared Types) — GOVSTACK NEXUS
 * عقود الأنواع الموحدة المستهلكة من الواجهة الأمامية وعميل الـ API
 * ============================================================================
 */
export type PortalId = "public" | "government" | "provider" | "architect" | "admin" | "governance"; // معرّفات البوابات الست المعتمدة (governance أضيفت وفق تسوية C-06 — MVB-PH10.4)

export type Locale = "ar" | "en"; // اللغات المدعومة رسمياً في المنصة (عربي + إنجليزي مع دعم RTL)

export interface ApiError {
  // واجهة الخطأ القياسي داخل مغلف الاستجابة
  code: string; // رمز الخطأ الموحد (مثل USER_NOT_FOUND) المتوافق مع معايير الـ API الموثقة
  message: string; // رسالة الخطأ القابلة للعرض للمستخدم (عربي افتراضياً)
  details?: unknown; // تفاصيل اختيارية إضافية (مثل قائمة أخطاء التحقق)
}

export interface ApiResponse<T> {
  // مغلف الاستجابة القياسي الموحد لكل نقاط النهاية
  success: boolean; // مؤشر نجاح/فشل الطلب على مستوى الحزمة المنطقية
  data: T | null; // حمولة البيانات عند النجاح أو null عند الفشل
  message: string | null; // رسالة موجّهة للمستخدم (عربية) أو null
  error?: ApiError; // كائن الخطأ عند الفشل فقط
}

export interface Paginated<T> {
  // نتيجة صفحات موحدة لأي قائمة بيانات
  items: T[]; // عناصر الصفحة الحالية
  page: number; // رقم الصفحة الحالية (يبدأ من 1)
  pageSize: number; // عدد العناصر في الصفحة الواحدة
  totalItems: number; // إجمالي العناصر المطابقة
  totalPages: number; // إجمالي عدد الصفحات
}

export interface HealthStatus {
  // شكل استجابة نقطة فحص الصحة المعتمدة
  status: "ok" | "degraded" | "down"; // حالة الخدمة العامة
  service: string; // اسم الخدمة المُبلِّغ عن صحتها
  version: string; // إصدار الخدمة الحالي
}
