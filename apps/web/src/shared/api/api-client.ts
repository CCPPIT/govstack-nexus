/**
 * ============================================================================
 * مؤسسة عميل الـ API (API Client Foundation) — shared/api (FE-010 §2)
 * المثيل الموحد الوحيد للاتصال بالخادم — مكونات العرض لا تلمس fetch مباشرة
 * ============================================================================
 */
import { ApiClient } from "@nexus/api-client"; // العميل الموحد عبر الـ Public API

const baseURL = process.env["NEXT_PUBLIC_API_BASE_URL"] ?? "/api/v1"; // العنوان من البيئة (وصول بأقواس وفق noPropertyAccessFromIndexSignature) أو الافتراضي داخل نفس الأصل

export const apiClient = new ApiClient(baseURL); // المثيل الموحد المهيأ للتطبيق كله
