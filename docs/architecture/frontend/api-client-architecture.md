# مواصفة معمارية تكامل الـ API (API Integration Architecture)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة معمارية تكامل الـ API في الواجهة — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.4-DOC-10 |
| **الخرج المرتبط** | FE-010 — API Client Architecture |
| **الإصدار / الحالة** | 1.0 — Proposed (أساس منفذ) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.4 — هندسة أساس الواجهة الأمامية |

## الغرض

فصل الاتصال بالخادم عن مكونات العرض: قناة واحدة عبر @nexus/api-client، تدفق تكامل موحد، والقواعد الثمانية الملزمة.

## النطاق

- **يشمل:** مؤسسة العميل في apps/web، التدفق، القواعد، سياسة الأسرار.
- **لا يشمل:** نقاط نهاية فعلية (Backend Foundation = 10.5).

## التفاصيل التقنية

### 1) تدفق التكامل (§12)

```
Next.js UI (widgets/features) → طبقة shared/api (مثيل مهيأ) → @nexus/api-client → Backend API → Django REST Framework
```

### 2) المؤسسة المنفذة

`apps/web/src/shared/api/api-client.ts`: ينشئ مثيلاً موحداً من @nexus/api-client بـ baseURL من `NEXT_PUBLIC_API_BASE_URL` (اختياري — افتراضي آمن نسبي) ويكشفه عبر barrel الطبقة المشتركة — **مكونات العرض لا تلمس fetch مباشرة**.

### 3) القواعد الثمانية (§12) وفرضها

1. OpenAPI مرجع العقود — @nexus/api-contracts هو المصدر (توليد الأنواع مستقبلاً من العقد لا نسخاً).
2. عدم تكرار API Types — الأنواع الرسمية من shared-types/العقود.
3. **لا Secrets في Client Bundle** — ما يبدأ بـ NEXT_PUBLIC_ يعتبر عاماً؛ فحص الأسرار المستودعي يغطي هذا (10.2 AC-12).
4. لا Server Credentials في المتصفح — قاعدة مطلقة.
5. التحقق من API Responses — المغلف ApiResponse يتحقق عند الحدود (FE-005 قاعدة 3).
6. معالجة HTTP Errors موحدة — ApiClientError + معالجات FE-015 (error handling).
7. Server/Client Fetching وفق الحالة — RSC للاستدعاءات الآمنة؛ العميل عند التفاعل.
8. بيانات حساسة في Browser Storage — ممنوعة دون تحليل أمني موثق (مرتبط بنموذج الجلسات المستقبلي — §16).

### 4) Request Cancellation وTimeout

دعم AbortSignal عبر العميل المشترك + مهلة افتراضية موثقة في @nexus/api-client — تفعيلها عند أول استدعاء فعلي (لا تكوين صامت).

## الاعتماديات

- [../../workspace/dependency-boundaries.md](../../workspace/dependency-boundaries.md) · [frontend-security.md](frontend-security.md).
- [../../api/api-standards.md](../../api/api-standards.md) — المغلف القياسي.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| AC-09 | التدفق الموحد + المؤسسة المنفذة + القواعد الثمانية |

## المراجع

1. خطة MVB-PH10.4 (§12).
2. [../../validation/phase-10.4-validation-report.md](../../validation/phase-10.4-validation-report.md).
