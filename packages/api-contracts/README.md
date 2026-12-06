# @nexus/api-contracts — عقود الـ API

> **المشروع:** GOVSTACK NEXUS — المرحلة 10

## الغرض
تطبيق القرار **REP-008 (API Contracts: OpenAPI)**: عقد OpenAPI واحد هو المصدر المرجعي، ويُشتق منه لاحقاً أنواع TypeScript في `@nexus/shared-types` واختبارات العقود في `apps/backend/tests/contract`.

## الحالة الحالية
`openapi/api-v1.yaml` يحتوي الهيكل الأساسي: نقطة فحص الصحة `/health` المتوافقة مع التنفيذ الفعلي في Backend.

## التوسعة
تُضاف نقاط النهاية الفعلية (مثل تسجيل المستخدم) هنا أول بأول مع تنفيذها في Backend، مع الاحتفاظ بإصدار العقد وتوثيق كل تغيير عاجل في CHANGELOG.md.
