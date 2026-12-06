# اصطلاحات قاعدة البيانات — GOVSTACK NEXUS

## القواعد المفعّلة في المرحلة 10

1. **تسمية الجداول:** `<المجال>_<الكيان>` بصيغة snake_case — مثال: `identity_access_users` (معرَّف في Meta.db_table لكل نموذج).
2. **المفاتيح الأساسية:** UUID (BigAutoField افتراضي Django لكن كيانات المجال تولّد UUID).
3. **الطوابع الزمنية:** كل جدول يحمل `created_at` و`updated_at` بتوقيت UTC (USE_TZ=True) عبر دالة الزمن الموحدة `shared.domain.base.utc_now`.
4. **موضع الترحيلات:** داخل طبقة البنية التحتية لكل مجال — `infrastructure/persistence/migrations/` (لا في جذر الوحدة) — عبر إعداد `MIGRATION_MODULES` في base.py.
5. **الفهارس:** البريد الإلكتروني مفهرس وفريد (unique + db_index) — نموذج يُعمم على حقول البحث الحرجة.
6. **عزل ORM عن المجال:** نماذج ORM كائنات تخزين بحتة؛ التحويل من/إلى كيانات المجال مسؤولية المستودعات (`to_entity` / `to_record`).

## بيئات قاعدة البيانات

| البيئة      | المحرك          | ملاحظة                              |
| ----------- | --------------- | ----------------------------------- |
| Development | PostgreSQL 16   | من متغيرات البيئة (Docker Compose)  |
| Testing     | SQLite :memory: | سرعة وعزل تام                       |
| Production  | PostgreSQL مُدار | إلزامية من البيئة + CONN_MAX_AGE=60 |
