# سياسة Database Seeding — Database Seeding Policy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سياسة Seed (D-111304 — §6) |
| **معرف الوثيقة** | MVB-PH11.1.13-D-111304 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## الغرض

توثيق معمارية تجهيز قواعد البيانات بالبيانات الأولية (§6) — **"Database Seeding هو تجهيز قاعدة البيانات بمجموعة بيانات أولية"** — بجرد فعلي.

## النطاق

الأنواع الخمسة · الاستراتيجية الثمانية · Idempotency · سير العمل.

## التفاصيل التقنية

### 1) أنواع البيانات (§6.1 — الخمسة)

Reference Data (مرجعية لتشغيل النظام) · Development Seed (مساعدة المطور) · Test Seed (خاصة بالاختبارات) · Demo Seed (عرض المنتج) · Production Initial Data (تأسيسية معتمدة للإنتاج) — والحرفية الحاكمة: **"لا يجوز استخدام ملف Seed واحد لكل البيئات دون تحديد سياسة واضحة"** — متسقة مع سلاسل الفصل السلفية (بيئات CFG — فصل dev/testing حاسم).

### 2) استراتيجية الـSeeding (§6.2 — الثمانية)

Environment-Specific Seeding · Idempotent Seeding · Deterministic Identifiers where appropriate · Dependency Ordering · Safe Cleanup · Transaction Management · Versioned Reference Data · Reproducible Scenarios — وIdempotency الحرفية: **"إعادة تشغيل Seed لا ينبغي أن تنشئ سجلات مكررة أو تفسد حالة قاعدة البيانات"** (§6.3).

### 3) سير العمل والقيد الحاكم (§6.4)

Test Environment Initialized → Validate Environment → Apply Approved Migrations → Load Reference Data → Generate Synthetic Data → Create Test Scenarios → Validate Data Integrity → Run Tests — والحرفية الحاكمة: **"لا يتم تنفيذ أي Seed قبل التأكد من أن قاعدة البيانات مخصصة للاختبار"** — متسقة مع المطلقة السلفية ("عدم تنفيذ Cleanup على غير قاعدة الاختبار" — D-111208).

### 4) الجسد الحي

:memory: الحي (تُنشأ وتُحذف مع كل جلسة اختبار — testing.py) **بلا أي Seed خارجي** — والاختبارات تُنشئ ما تحتاجه ذاتياً (نمط Idempotent الجذري) — وصفر ملفات Seed (فحص آلي — §27: تشغيل Database Seeding وإنشاء Test Databases محظور) — وmigration الوحيد 0001 (مجمد).

## الاعتماديات

[database-testing-specification.md](../database-testing-specification.md) — D-111205 · [../database/testing-specification.md](../../database/testing-specification.md) — سلف قواعد الاختبار · قرار ADR-111304.

## معايير القبول

AC-05 (تحديد Database Seeding Policy) — الخمسة والاستراتيجية الثمانية والحرفيتان الحاكرتان.

## المراجع

- [../../../../../apps/backend/config/settings/testing.py](../../../../../apps/backend/config/settings/testing.py) — الجسد الحي · [factory-fixture-architecture.md](factory-fixture-architecture.md) — D-111303 · قرار ADR-111304.
