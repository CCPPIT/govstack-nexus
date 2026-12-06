# تقييم أمن إعدادات السحابة — CSPM Assessment

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تقييم CSPM (D-111714 — §14) |
| **معرف الوثيقة** | MVB-PH11.1.17-D-111714 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## الغرض

توثيق اكتشاف أخطاء إعداد الخدمات والموارد السحابية (§14) — والحرفية الحاكمة: **"اختيار الأداة يعتمد على مزود السحابة والبنية المعتمدة"** — بجرد فعلي.

## النطاق

المخاطر السبعة · المرشحون الخمسة · الحالة.

## التفاصيل التقنية

### 1) مخاطر الإعداد (§14 — السبعة)

Publicly Exposed Storage · Overprivileged IAM Roles · Unencrypted Databases · Insecure Network Rules · Public Administrative Interfaces · Missing Audit Logging · Unprotected Backups — **والجسد**: صفر موارد سحابية أصلاً (لا Cloud — سلف 11.1.16 المجمد — فحص آلي) — والمخاطر إطار قبول أي Cloud مستقبلي — والتقاطعات الموثقة: Public Storage Bucket (§16.3 — D-111612) وOverprivileged (Least Privilege) وUnprotected Backups (D-111614).

### 2) الأدوات المرشحة (§14 — الخمسة) والحرفية

Checkov · Trivy · Prowler · ScoutSuite · Cloud-native Security Posture Tools — **"اختيار الأداة يعتمد على مزود السحابة والبنية المعتمدة"** — متسقة حرفياً مع أدوات السلاسل السلفية (Trivy بالأمان السلفي — D-111513 — لا flip — التقاطع موثق) ونمط "لا أداة لمجرد شهرة" — والقرار ADR-111716 بعد Hosting Strategy (Cloud Provider PENDING — بوابة سلف 11.1.16).

## الاعتماديات

[../engineering/infrastructure/infrastructure-security.md](../engineering/infrastructure/infrastructure-security.md) — D-111612 سلفاً · [../engineering/infrastructure/cloud-provider-evaluation.md](../engineering/infrastructure/cloud-provider-evaluation.md) — D-111607 · قرار ADR-111716.

## معايير القبول

AC-16 (تحديد CSPM Assessment Strategy) — السبعة والخمسة بالحرفية والحالة.

## المراجع

- [../engineering/infrastructure/infrastructure-monitoring-strategy.md](../engineering/infrastructure/infrastructure-monitoring-strategy.md) — D-111613 · [risk-register.md](risk-register.md) — D-111722 · قرار ADR-111716.
