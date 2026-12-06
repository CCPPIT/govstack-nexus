# مواصفة إدارة الأسرار (Secrets Management Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة أمن الأسرار والتهيئة |
| **معرف الوثيقة** | MVB-PH11-DEV-014 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11 |

## الغرض

السياسة الأمنية التسعية — **"يمنع تخزين كلمات المرور ومفاتيح API وبيانات الاتصال الحساسة داخل المستودع"** (حرفياً §15).

## النطاق

**السياسات التسع حرفياً §15:** Secrets Management · Environment Isolation · Credential Rotation · Least Privilege · CI Secrets Protection · Secret Scanning · Access Control · Secure Configuration · Audit Logging.

## التفاصيل التقنية

**الأدلة الفعلية (فحص فعلي):** صفر أسرار حقيقية بالمستودع (فحص الأنماط: لا AKIA ولا مفاتيح خاصة ولا رموز — القيم الوحيدة `change-me-local-only` و`change-me-in-local-env-only` افتراضات-تطوير موثقة) · .env.example قالب توضيحي حصراً · .env وenv-files المحلية مجهولة بgitignore حرفياً · الإنتاج يرفض الإقلاع بغياب [مطلوب] (production.py) · compose يحمّل env_file المحلي لا قيماً سرية · CI لا يطبع أسراراً (قاعدة §21 سابقة — "الأسرار لا تظهر بسجلات CI") — **الاتساق**: ISA-012 (لا حل منتخب — متغيرات البيئة)، ISA-017 (تنقيح)، [PV-020](../../architecture/persistence-testing/test-data-management-plan.md) (لا اعتماديات حقيقية بملفات الاختبار) — Rotation وCI-Secrets-Protection وAudit Logging تصميمياً رهن بيئة CI/سحابة معتمدة (D-43).

## الاعتماديات

[ISA-012](../../architecture/security-audit/secret-management-specification.md) — الجذر · [.env.example](../../../.env.example) · [ADR-1116](../../decisions/ADR-1116-secrets-management.md) · D-43.

## معايير القبول

- AC-14: إدارة الأسرار مراجعة (التسع + الحرفية + أدلة الصفر-أسرار).
- الحالة: Proposed — Pending Approval (بوابة §26).

## المراجع

MVB-PH11 §15 · ISA-012 · D-43.
