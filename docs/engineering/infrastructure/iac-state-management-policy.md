# سياسة إدارة State للبنية ككود — IaC State Management Policy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سياسة State (D-111611 — §14.6) |
| **معرف الوثيقة** | MVB-PH11.1.16-D-111611 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## الغرض

توثيق إدارة State Files (§14.6) — "في أدوات مثل Terraform وOpenTofu، قد توجد State Files تحتوي على معلومات حساسة عن الموارد" — بالحرفية الحاكمة: **"لا يجوز حفظ State Files حساسة داخل Git Repository بصورة غير محمية"** — بجرد فعلي.

## النطاق

المحددات السبعة · الحرفية · الاتساق الأمني.

## التفاصيل التقنية

### 1) محددات إدارة State (§14.6 — السبعة)

State Storage Location · State Access Control · State Encryption · State Locking · Backup Strategy · Recovery Process · State Change Audit — **والجسد**: صفر State Files فعلي (صفر *.tf ولا *.tfstate بالمستودع — فحص آلي — §27) — والقاعدة السلفية الممتدة: "لا يجوز تخزين أسرار حقيقية داخل Git Repository أو ملفات الأمثلة" (سلاسل الأسرار — لا flip — State Files حساسة فرع من القاعدة المطلقة ذاتها).

### 2) الحرفية الحاكمة والاتساق الأمني

**"لا يجوز حفظ State Files حساسة داخل Git Repository بصورة غير محمية"** — متسقة حرفياً مع State Protection وSecret Protection بالحوكمة الثمانية السلفية (ADR-111519) وState File Exposure بالمخاطر (§26 — "Secure State Management") وسيناريو التهديد (§16.3 — "Leaked State File → Sensitive Data Exposure → Secure State Storage") — والقرار ADR-111613 (State Management بعد اختيار الأداة — التخزين البعيد والقفل والنسخ الاحتياطي قراراته).

## الاعتماديات

[deployment-security.md](../development-environment/cicd/deployment-security.md) — الأسرار سلفاً · [../devops/secrets-management-specification.md](../devops/secrets-management-specification.md) — سلف DevOps · قرار ADR-111613.

## معايير القبول

AC-11 (توثيق IaC State Management) — السبعة والحرفية بالاتساق.

## المراجع

- [../../../.gitignore](../../../.gitignore) — استبعادات الحي · [iac-architecture.md](iac-architecture.md) — D-111609 · قرار ADR-111613.
