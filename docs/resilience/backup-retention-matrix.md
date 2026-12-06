# مصفوفة احتفاظ النسخ الاحتياطي — Backup Retention Matrix

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مصفوفة الاحتفاظ (D-112012 — §9.1 و§24) |
| **معرف الوثيقة** | MVB-PH11.1.20-D-112012 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.20 — ضمن 11.1 |

## الغرض

توثيق سياسات الاحتفاظ بالنسخ حسب المكون والحكومة — والحرفية الحاكمة — بجرد فعلي.

## النطاق

أبعاد الاحتفاظ · الحرفية · الجسد.

## التفاصيل التقنية

### 1) أبعاد الاحتفاظ (الستة)

Component (حسب نطاق النسخ — D-112010) · Retention Period (يحدد بعد الاعتماد) · Media Type (نمطاً 3-2-1-1-0) · Location (Offsite نمطاً) · Encryption Status (at Rest and in Transit — D-112011) · Regulatory Requirements (Evidence Retention — §24) — **والحرفية الحاكمة: "القيم النهائية تحتاج إلى BIA وتحليل التكلفة والقدرات التقنية"** — متسقة حرفياً مع السلفي ("لا يتم تحديد قيم نهائية دون تحليل أهمية الخدمات والبيانات وتكلفة الاستعادة ومتطلبات العملاء الحكوميين" — D-111615 — لا flip — التطابق الموضوعي) وحرفية لا مدة واحدة للأسواق ("عدم افتراض مدة قانونية واحدة لجميع الأسواق" — D-111920 — لا flip).

### 2) الجسد

**صفر قيم احتفاظ معتمدة** (Gate 2 وGate 3 — §32) — وTenant-Specific Retention "عند الحاجة" بنمط سلاسل العزل السلفية (D-111921 — لا flip) — والمصفوفة إطار الاستثناءات المعتمدة (اعتماد الاستثناءات — D-112011).

## الاعتماديات

[backup-policy.md](backup-policy.md) — D-112011 · [data-sovereignty-assessment.md](data-sovereignty-assessment.md) — D-112023 · قرار ADR-112009.

## معايير القبول

AC-11 (توثيق Backup Retention) — الأبعاد بالحرفية والجسد التصوري.

## المراجع

- [backup-architecture.md](backup-architecture.md) — D-112010 · [../engineering/infrastructure/backup-recovery-strategy.md](../engineering/infrastructure/backup-recovery-strategy.md) — السلف · قرار ADR-112009.
