/**
 * ============================================================================
 * عميل الـ API الموحد (API Client) — GOVSTACK NEXUS
 * طبقة الاتصال الوحيدة بين تطبيق الويب والـ Backend، تحترم مغلف الاستجابة القياسي
 * ============================================================================
 */
import type { ApiResponse } from "@nexus/shared-types"; // استيراد مغلف الاستجابة القياسي من الأنواع المشتركة

export class ApiClientError extends Error {
  // استثناء مصنّف يمثل كل أخطاء الاتصال بالـ API
  readonly status: number; // رمز حالة HTTP المرجع للخطأ (0 عند فشل الشبكة نفسها)
  readonly code: string; // رمز الخطأ المنطقي القادم من الخادم (مثل USER_NOT_FOUND)
  readonly details: unknown; // تفاصيل إضافية اختيارية قادمة من الخادم

  constructor(message: string, status: number, code: string, details?: unknown) {
    // باني الاستثناء
    super(message); // تمرير رسالة الخطأ القابلة للعرض إلى الصنف الأب
    this.name = "ApiClientError"; // تسمية الاستثناء لسهولة التتبع في السجلات
    this.status = status; // تخزين حالة HTTP
    this.code = code; // تخزين رمز الخطأ المنطقي
    this.details = details; // تخزين التفاصيل الإضافية
  }
}

export class ApiClient {
  // الصنف الرئيسي للاتصال بـ Backend API
  private readonly baseUrl: string; // العنوان الأساسي لكل استدعاءات الـ API

  constructor(baseUrl: string = "/api/v1") {
    // الباني يقبل العنوان الأساسي مع قيمة افتراضية للنشر داخل نفس الأصل
    this.baseUrl = baseUrl.replace(/\/$/, ""); // توحيد العن بإزالة الشرطة النهائية إن وُجدت
  }

  async request<T>(path: string, init?: RequestInit): Promise<T> {
    // دالة الطلب العامة: تنفّذ الاستدعاء وتفك المغلف وتعيد البيانات فقط
    let response: Response; // متغير للاحتفاظ بنتيجة الاتصال الأولية
    try {
      // محاولة الاتصال مع التقاط أخطاء الشبكة
      response = await fetch(`${this.baseUrl}${path}`, init); // تنفيذ الطلب عبر fetch الأصلية
    } catch {
      // فشل مستوى الشبكة (انقطاع، DNS، CORS)
      throw new ApiClientError("تعذر الاتصال بالخادم", 0, "NETWORK_ERROR"); // رفع استثناء شبكة مصنّف برمز NETWORK_ERROR
    }

    const payload = (await response.json().catch(() => null)) as ApiResponse<T> | null; // محاولة تحليل الاستجابة كـ JSON مع تجاهل الاستجابات غير القابلة للتحليل

    if (!payload) {
      // الاستجابة ليست JSON صالحاً أصلاً
      throw new ApiClientError("استجابة غير صالحة من الخادم", response.status, "INVALID_RESPONSE"); // رفع استثناء استجابة غير صالحة
    }

    if (!payload.success) {
      // المغلف يشير إلى فشل منطقي من الخادم
      throw new ApiClientError(
        // رفع استثناء خطأ خادم مصنّف
        payload.error?.message ?? "فشل الطلب", // رسالة الخطأ القادمة من الخادم أو رسالة افتراضية
        response.status, // حالة HTTP الفعلية
        payload.error?.code ?? "UNKNOWN_ERROR", // رمز الخطأ أو رمز مجهول
        payload.error?.details, // تمرير أي تفاصيل إضافية
      ); // نهاية بناء الاستثناء
    }

    return payload.data as T; // النجاح: إرجاع حمولة البيانات فقط لمستهلك الطبقة العليا
  }

  async get<T>(path: string): Promise<T> {
    // اختصار لطلبات GET
    return this.request<T>(path, { method: "GET" }); // تنفيذ الطلب بطريقة GET
  }

  async post<T>(path: string, body: unknown): Promise<T> {
    // اختصار لطلبات POST مع جسم JSON
    return this.request<T>(path, {
      // تنفيذ الطلب بطريقة POST
      method: "POST", // تحديد الطريقة
      headers: { "Content-Type": "application/json" }, // تعريف نوع المحتوى كـ JSON
      body: JSON.stringify(body), // تسلسل الجسم إلى نص JSON
    }); // نهاية الاستدعاء
  }
}

export function createApiClient(baseUrl?: string): ApiClient {
  // دالة مصنع لإنشاء مثيل جاهز من العميل
  return new ApiClient(baseUrl); // إنشاء وإرجاع العميل بالعنوان المعطى (أو الافتراضي)
}
