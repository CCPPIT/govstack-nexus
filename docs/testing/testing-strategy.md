# استراتيجية الاختبارات — GOVSTACK NEXUS

> بوابة القبول الرسمية: "Testing: نجاح اختبارات القبول" — هذا الملف يوثق كيف تتحقق.

## هرم الاختبارات المعتمد

| المستوى                | الموضع                                 | المعزول عن             | الأدوات              |
| ---------------------- | -------------------------------------- | ---------------------- | -------------------- |
| **Unit — Domain**      | `apps/backend/tests/unit/domain/`      | كل شيء (لا ORM ولا DB) | pytest               |
| **Unit — Application** | `apps/backend/tests/unit/application/` | DB (مستودعات ذاكرة)    | pytest               |
| **Integration**        | `apps/backend/tests/integration/`      | — (قاعدة معزولة)       | pytest + PostgreSQL  |
| **Contract**           | `apps/backend/tests/contract/`         | — (عقد OpenAPI)        | schemathesis (لاحقاً) |
| **Functional**         | `apps/backend/tests/functional/`       | — (سيناريو كامل)       | pytest + DRF client  |
| **E2E**                | `tests/e2e/`                           | — (متصفح حقيقي)        | Playwright (لاحقاً)   |
| **Performance**        | `tests/performance/`                   | —                      | k6/Locust (لاحقاً)    |

## الحالة الفعلية للمرحلة 10

- ✅ 11 اختبار وحدة ناجح (الكيان، كائنات القيمة، السياسة، حالة الاستخدام بمستودع ذاكرة).
- ✅ `python manage.py check` نظيف + الترحيلات تُطبَّق بنجاح على قاعدة اختبار معزولة.
- ✅ `ruff check .` نظيف (صفر مخالفات).
- ✅ بناء Next.js إنتاجي ناجح مع فحص أنواع TypeScript.

## قواعد الاختبار الصارمة

1. اختبارات المجال **نقية إجبارياً**: تبنى كيانات وكائنات قيمة مباشرة بلا Django — سرعة < 1 ثانية لكل الحزمة.
2. حالات الاستخدام تُختبر بمستودعات ذاكرة (In-Memory Repositories) تنفذ عقد المجال — يثبت صحة Dependency Inversion فعلياً.
3. بيئة الاختبار (`testing.py`) تستخدم SQLite في الذاكرة + Celery eager + أسرع hasher — العزل والسرعة.
4. كل ميزة جديدة تدخل مع اختباراتها — PR بلا اختبارات يُرفض (قائمة التحقق في قالب PR).
