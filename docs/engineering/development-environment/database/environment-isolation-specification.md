# مواصفة عزل بيئات قاعدة البيانات — Environment Isolation Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة العزل (DBE-005 — §7) |
| **معرف الوثيقة** | MVB-PH11.1.5-DBE-005 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## الغرض

توثيق فصل قواعد البيانات حسب الغرض (§7) — **"لا يجوز استخدام Production Database للاختبارات المحلية"** (§7.2 حرفياً) — دون إنشاء قواعد (§25).

## النطاق

البيئات الأربع §7.1 + الفصل §7.2 + متطلبات العزل §7.3 السبعة — بجرد فعلي.

## التفاصيل التقنية

### 1) البيئات الأربع (§7.1) — السياسة والحالة الفعلية

| Environment | الغرض | Data Policy | الجسد الفعلي |
|---|---|---|---|
| Development | Daily Development | Synthetic Data | **قائمة** — govstack_nexus بcompose (POSTGRES_DB) + nexus_dev |
| Testing | Automated Tests | Disposable Test Data | **قائمة منفصلة حصراً** — SQLite :memory: بtesting.py (تُنشأ وتُحذف بكل جلسة) |
| Staging | Pre-Production Validation | Controlled Non-Production Data | **معلنة** — infrastructure/environments/staging (.env.example + README) بلا قاعدة |
| Production | Real Operations | Protected Real Data | **معلنة** — environments/production + production.py إلزامي البيئة — بلا قاعدة |

### 2) الفصل (§7.2) — الرسم مقابل التنفيذ

Development Environment → Development Database (compose postgres) · Testing Environment → Test Database (**:memory:** — لا خادم أصلاً: عزل أقصى متاح) → Separate Staging → Production Database — الفجوة الوحيدة: Staging/Production بلا instances (نطاق نشر لاحق).

### 3) متطلبات العزل السبعة (§7.3) — حالة كل متطلب

1. فصل Database Credentials → بيانات كل بيئة بقالبها (.env.example الجذر ×9 مجموعات + قوالب البيئات الثلاثة) **منفذ** · 2. فصل Connection Strings → POSTGRES_* لكل بيئة + testing بلا اتصال خارجي **منفذ** · 3. فصل Data Storage → nexus_pgdata منفصل + :memory: عابر **منفذ** · 4. منع مشاركة بيانات الإنتاج مع التطوير → production إلزامي من البيئة ولا قاعدة إنتاج موجودة أصلاً **منفذ** · 5. بيانات اصطناعية للاختبارات → كائنات الاختبارات البرمجية + ADR-1396 **منفذ** · 6. سياسات حذف بيانات الاختبار → :memory: تُحذف تلقائياً بكل جلسة ("تُنشأ وتُحذف مع كل جلسة اختبار" — تعليق testing.py) **منفذ** · 7. حماية القواعد من وصول غير مصرح → IsAuthenticated الافتراضي بالطبقة + صلاحيات بقرار ADR-1386 **مكمل بقرار**.

### 4) الحدود

لا إنشاء قواعد Staging/Production (§25) · لا تعديل testing.py أو compose (§25) — العزل القائم يوثق كما هو.

## الاعتماديات

[naming-convention.md](naming-convention.md) · [configuration-specification.md](configuration-specification.md) · قراري ADR-1387/1388 · [../environment-isolation-model.md](../environment-isolation-model.md) — النموذج الأم.

## معايير القبول

AC-06 (عزل التطوير والاختبار معرف) — الأربع والسبع بجرد فعلي — تخفيف Production Data in Development (**Critical**).

## المراجع

- [testing-specification.md](testing-specification.md) — DBE-014 · [security-specification.md](security-specification.md) — DBE-015.
