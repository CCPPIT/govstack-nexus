# خطة التراجع والاستعادة — Rollback & Recovery Plan

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | التراجع والاستعادة (D-111512 — §16) |
| **معرف الوثيقة** | MVB-PH11.1.15-D-111512 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## الغرض

توثيق التراجع والاستعادة (§16) — **"Rollback هو العودة إلى إصدار سابق أو حالة تشغيل مستقرة عند فشل الإصدار الجديد"** — بجرد فعلي.

## النطاق

المحفزات السبعة · الاستراتيجية · التمييز الخماسي · أهداف الاستعادة.

## التفاصيل التقنية

### 1) محفزات التراجع (§16.2 — السبعة) والاستراتيجية (§16.3)

Application Startup Failure · Critical API Failure · Health Check Failure · Severe Performance Regression · Critical Security Regression · Data Integrity Problems · Business-Critical Workflow Failure — والاستراتيجية (New Deployment → Health Verification → Healthy: Continue / Unhealthy: Stop Rollout → Rollback Assessment → Execute Recovery → Verify Stable State) — **والقاعدة الخامسة (§11.3 — "يجب أن تكون عملية التراجع محددة قبل النشر" — D-111507) قيد سابق**.

### 2) التمييز الحاكم (§16.4 — الخمسة) والحرفية

Application Rollback · Container Image Rollback · Configuration Rollback · Database Recovery · Data Restoration — **والحرفية الحاكمة: "لا يمكن افتراض أن التراجع عن التطبيق سيعيد قاعدة البيانات تلقائياً إلى حالتها السابقة"** — **"يجب تصميم Recovery Strategy مستقلة للبيانات"** — متسقة حرفياً مع القواعد الحرجة السلفية (§13.3 — "لا تربط Rollback التطبيق تلقائياً بعكس Migration" — D-111509).

### 3) أهداف الاستعادة (§16.5 — RTO/RPO) والحرفية

RTO (Recovery Time Objective) · RPO (Recovery Point Objective) — **والحرفية الحاكمة: "ولا ينبغي تحديد قيم رقمية نهائية قبل دراسة متطلبات Availability وData Criticality والقيود التشغيلية"** — **متسقة حرفياً مع الرباعية المنعّة السلفية (لا اختراع أرقام — D-111211/D-111415 — Baseline أولاً — لا flip)** — والجسد: صفر تراجع فعلي (§28 — تشغيل Rollback محظور) — والBackup سلاسل DBE سلفاً (restore-policy).

## الاعتماديات

[migration-governance.md](migration-governance.md) — D-111509 (القواعد الحرجة) · [../database/restore-policy.md](../database/restore-policy.md) — الاستعادة السلفية · قرار ADR-111514.

## معايير القبول

AC-15 (تحديد Rollback and Recovery Strategy) — المحفزات والاستراتيجية والتمييز والحرفية.

## المراجع

- [../database/backup-policy.md](../database/backup-policy.md) — السلف · [acceptance-report.md](acceptance-report.md) — §27 · قرار ADR-111514.
