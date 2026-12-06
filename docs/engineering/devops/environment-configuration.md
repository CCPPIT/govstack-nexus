# مواصفة تهيئة البيئات (Environment Configuration Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة هندسة تهيئة البيئات |
| **معرف الوثيقة** | MVB-PH11-DEV-005 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11 |

## الغرض

فصل إعدادات البيئات — **Development → Testing → Staging → Production** (حرفياً §6) — بمتطلبات كل بيئة وقواعدها الست.

## النطاق

**متطلبات كل بيئة الستة حرفياً §6:** استراتيجية التهيئة · متغيرات البيئة · تهيئة اتصال قاعدة البيانات · تهيئة السجلات · تهيئة الأمن · تهيئة الخدمات الخارجية.

## التفاصيل التقنية

**القواعد الست حرفياً §6:** لا Secrets داخل Git · **توفير .env.example بقيم توضيحية فقط** · تجاهل ملفات .env الفعلية · التحقق من الإعدادات عند بدء التطبيق · فصل إعدادات التطوير والاختبار والإنتاج · عدم استخدام بيانات إنتاج حقيقية في الاختبارات — **الأدلة الفعلية (فحص فعلي)**: [.env.example](../../../.env.example) قائم (ROOT-008) بتعليقات [مطلوب]/[اختياري] و"لا أسرار حقيقية هنا أبداً" حرفياً · .gitignore يغطي `.env` و`.env.local` و`.env.*.local` و`infrastructure/environments/*/.env` حرفياً · الإنتاج يرفض الإقلاع بغياب أي متغير [مطلوب] (production.py — "التحقق عند بدء التطبيق" منفذ حرفياً) · settings ×5 فاصلة (development/testing/production + staging تصميمية — [BIR-012](../../architecture/backend-integration/configuration-integration-specification.md)) · testing معزول كلياً (SQLite بالذاكرة — لا بيانات إنتاج).

## الاعتماديات

[BIR-012](../../architecture/backend-integration/configuration-integration-specification.md) — التكامل · [ISA-012](../../architecture/security-audit/secret-management-specification.md) · [ADR-1106](../../decisions/ADR-1106-environment-configuration.md) · D-43.

## معايير القبول

- AC-06: تهيئة البيئات موثقة (الأربع + الستة + القواعد الست بالأدلة الفعلية).
- الحالة: Proposed — Pending Approval (بوابة §26).

## المراجع

MVB-PH11 §6 · .env.example · .gitignore · production.py · D-43.
