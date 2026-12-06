# حوكمة نشر ترحيلات قاعدة البيانات — Database Migration Governance

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | حوكمة الـMigrations (D-111509 — §13) |
| **معرف الوثيقة** | MVB-PH11.1.15-D-111509 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## الغرض

توثيق حوكمة ترحيلات قاعدة البيانات (§13) — **"تعد Database Migrations من أكثر جوانب النشر حساسية"** — والحرفية الحاكمة: **"يجب ألا يتم تشغيل Django Migrations بصورة عشوائية أو متزامنة من عدة Application Instances"** — بجرد فعلي.

## النطاق

المتطلبات الثمانية · النمط التوسعي-الانكماشي · القواعد الحرجة الست.

## التفاصيل التقنية

### 1) متطلبات الـMigration (§13.1 — الثمانية)

Migration Review · Migration Dependency Validation · Backup Strategy Assessment · Execution Authorization · Migration Logging · Failure Handling · Schema Compatibility · Rollback Assessment — والجسد: migrations الوراثية (migration-governance سلفاً — DBE سلاسل) — والترحيل الوحيد 0001 (مجمد — فحص آلي — §28: تشغيل Migrations محظور).

### 2) نمط Expand-and-Contract (§13.2)

Current Schema → **Expand** (Add Compatible Structure) → Deploy Compatible Application → Migrate Data → Remove Old Dependencies → **Contract** (Remove Old Structure) — **"هذا يقلل مخاطر كسر التطبيق أثناء التحديثات المتدرجة"** — متسق مع سلاسل الMigration السلفية (تقييم التوافق — compat).

### 3) القواعد الحرجة (§13.3 — الستة)

**"لا تفترض أن Database Migration قابلة للتراجع دائماً"** · **"لا تربط Rollback التطبيق تلقائياً بعكس Migration"** · **"يجب تقييم Data Loss Risk"** · **"يجب توثيق إجراءات Recovery"** · **"يجب اختبار Migrations على نسخة مناسبة من البيانات غير الإنتاجية"** · **"يجب تحديد مسؤولية الموافقة على تغييرات Schema"** — متسقة مع Data Protection السلفية (§10.4 — D-111506) والفصل السلفي (Cleanup حصراً على قواعد الاختبار — D-111208).

## الاعتماديات

[../database/migration-governance.md](../database/migration-governance.md) — السلف · [rollback-recovery-plan.md](rollback-recovery-plan.md) — D-111512 · قرار ADR-111511.

## معايير القبول

AC-12 (توثيق Database Migration Governance) — الثمانية والنمط والقواعد الست بالحرفية.

## المراجع

- [../../../../../apps/backend/modules/identity_access/infrastructure/persistence/migrations/0001_initial.py](../../../../apps/backend/modules/identity_access/infrastructure/persistence/migrations/0001_initial.py) — الحي المجمد · [acceptance-report.md](acceptance-report.md) — §27 · قرار ADR-111511.
