# نماذج شجرة الهجوم — Attack Tree Models

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | شجرة الهجوم (D-111806 — §9) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111806 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق تحليل الأهداف الهجومية بمساراتها الفرعية (§9) — والحرفية الحاكمة: **"يجب أن يربط كل مسار تهديداً بضابط أمني واختبار يثبت فعاليته"** — بجرد فعلي.

## النطاق

المثال التعليمي · القاعدة الحاكمة · الربط الثلاثي.

## التفاصيل التقنية

### 1) المثال المعلن (§9 — حرفياً — تعليمي)

```
Goal: Unauthorized Access to Evidence
                 |
                OR
       +---------+---------+
       |         |         |
       v         v         v
   Identity   Authorization  Storage
   Abuse       Bypass        Exposure
       |         |         |
       v         v         v
   Weak Auth   Missing      Public
   Controls    Object Check Storage
```

— **"مثال تعليمي لتحليل هدف غير مصرح به: الوصول إلى معلومات Compliance Evidence"** — والهدف AST-005 (High) بالموديل (D-111802).

### 2) القاعدة الحاكمة والربط الثلاثي

**"يجب أن يربط كل مسار تهديداً بضابط أمني واختبار يثبت فعاليته"** — والمسارات الثلاثة بمربطاتها الموثقة: Identity Abuse → Weak Auth Controls → ضابط MFA والقفل (D-111703 — §6.2) → اختبار Account Lockout (D-111812) · Authorization Bypass → Missing Object Check → ضابط Object-Level Authorization (D-111704) → اختبار ST-002 (ST-001..009) · Storage Exposure → Public Storage → ضابط Private by Default (D-111605 سلفاً) → اختبار ST-007 (Public access to private evidence file → Denied).

### 3) الجسد

الأشجار تحليلية لا نتيجة (المثال "تعليمي" حرفياً) — والأولوية للأصول Critical (AST-006..008..010 — D-111802) — والشجرة تبنى للتهديدات ذات الأولوية (AC-07 حرفياً "للتهديدات ذات الأولوية") — والجسد الحي: صفر اختبارات أمنية منفذة فعلياً (السيناريوهات "مقترحة، وليست نتائج فعلية" — §31 — فحص آلي بلا أدوات أمنية — §36).

## الاعتماديات

[threat-risk-register.md](threat-risk-register.md) — D-111807 · [stride-analysis.md](stride-analysis.md) — D-111803 · قرار ADR-111801.

## معايير القبول

AC-07 (إعداد Attack Trees للتهديدات ذات الأولوية) — المثال والربط الثلاثي بالحرفية.

## المراجع

- [../security/incident-response-plan.md](../security/incident-response-plan.md) — الاستجابة سلفاً · [iam-security-test-specification.md](iam-security-test-specification.md) — D-111812 · قرار ADR-111801.
