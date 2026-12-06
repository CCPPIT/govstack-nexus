# سياسة النسخ الاحتياطي — Backup Policy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سياسة النسخ الاحتياطي (DBE-012 — §15.1..15.3) |
| **معرف الوثيقة** | MVB-PH11.1.5-DBE-012 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## الغرض

توثيق متطلبات حماية البيانات واستعادتها (§15) — **"لا يتم اعتماد أرقام RPO وRTO قبل تحديد المتطلبات التشغيلية"** (حرفياً) — دون إعداد Backup Jobs (§25 حصراً).

## النطاق

الأهداف الخمسة §15.1 + الخيارات الأربعة §15.2 + متطلبات السياسة الثمانية §15.3 — بجرد فعلي.

## التفاصيل التقنية

### 1) الأهداف الخمسة (§15.1)

Data Recovery · Development Environment Recovery · Schema Recovery · Controlled Data Export · Disaster Recovery Planning — كلها أهداف تصميمية؛ لا واحدة منفذة آلياً الآن.

### 2) الخيارات الأربعة (§15.2) — التقييم

| Tool | Purpose | الوضع |
|---|---|---|
| pg_dump | Logical Database Backup | المرشح الأساسي (منطقي، محمول، متوافق ترقياً) — متاح ضمن صورة postgres:16-alpine |
| pg_restore | Restore Custom / Directory Archives | المرشح المكلف لصيغة custom |
| psql | Restore SQL Dump | المرشح للمخارج النصية |
| Physical Backup Tools | Physical Recovery Strategy | مستقبلي ببيئات النشر (خارج 11.1) |

### 3) متطلبات السياسة الثمانية (§15.3) — الحالة

Backup Frequency · Retention Period · Backup Encryption · Backup Storage Location · Backup Access Control · Restore Testing · RPO · RTO — **كلها معلقة بالتصميم التشغيلي** — والحرفية الحاكمة: لا أرقام RPO/RTO قبل المتطلبات التشغيلية — والجرد الفعلي: **صفر ملفات نسخ احتياطي بالمستودع** (.dump/.backup/.sql.gz = 0) و**لا خدمة نسخ بcompose** — النسخ اليدوي المستقبلي (pg_dump عبر الحاوية) بقرار ADR-1392 (Pending) — وحجم nexus_pgdata الدائم هو الحماية الحالية الوحيدة (استمرارية بين إعادة التشغيل — ليست نسخاً احتياطية).

## الاعتماديات

[restore-policy.md](restore-policy.md) · [hosting-strategy.md](hosting-strategy.md) · قرار ADR-1392 · [../local-services-architecture.md](../local-services-architecture.md).

## معايير القبول

AC-14 (متطلبات النسخ الاحتياطي معرفة) — الخمسة والأربعة والثمانية بالحرفية — تخفيف Database Corruption (High) وUnverified Backups (High).

## المراجع

- [../backend/backend-readiness-report.md](../backend/backend-readiness-report.md) · [database-readiness-report.md](database-readiness-report.md) — DBE-020.
