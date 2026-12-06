# مواصفة استعادة PostgreSQL — PostgreSQL Recovery Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استعادة PostgreSQL (D-112013 — §12) |
| **معرف الوثيقة** | MVB-PH11.1.20-D-112013 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.20 — ضمن 11.1 |

## الغرض

توثيق خطة مستقلة لاستعادة PostgreSQL — والحرفيات الحاكمة — بجرد فعلي.

## النطاق

المكونات السبعة · الأدوات الستة · التدفق · الضوابط.

## التفاصيل التقنية

### 1) المكونات (§12.1 — السبعة) والأدوات (§12.2 — الستة)

Logical Backup · Physical Backup · Base Backup · WAL Archiving · PITR · Database Configuration Backup · Database Role and Permission Recovery — والأدوات: pg_dump (Logical Database Backup) · pg_dumpall (Cluster-Level Logical Backup) · pg_restore (Restore Logical Backups) · pg_basebackup (Physical Base Backup) · WAL Archiving (Transaction Log Preservation) · pg_verifybackup (Backup Verification) — **"يجب تحديد الطريقة المناسبة حسب حجم قاعدة البيانات، وحجم التغييرات، وأهداف RTO/RPO"** — **"يجب اختبار هذه الآلية عملياً قبل اعتبارها وسيلة تعافٍ معتمدة"**.

### 2) التدفق والضوابط (§12.3 و§12.4 — التسعة)

التدفق التسعي (Database Failure → Incident Classification → Select Recovery Point → Verify Backup Integrity → Restore Database → Apply WAL if Required → Validate Data Integrity → Validate Application Access → Authorize Service Recovery) — والضوابط: **"منع استعادة النسخ فوق قاعدة الإنتاج دون موافقة"** · التحقق من البيئة المستهدفة · نسخة قاعدة البيانات · توثيق نقطة الاستعادة · اختبار Referential Integrity · عدد السجلات والعلاقات · صلاحيات المستخدمين · توثيق أي فقد بيانات · حفظ أدلة الاستعادة — متسقة حرفياً مع السلفي (Cleanup حصراً على قواعد الاختبار — D-111302 والاستعادة بنمط Restore Policy السلفية — لا flip).

### 3) الجسد الحي (الجرد الدقيق)

**nexus-postgres الحي بcompose** (volumes dev — لا نسخ احتياطية ولا WAL Archiving فعلياً — فحص آلي — "تفعيل WAL Archiving" و"إعداد Database Replication" محظوران حرفياً — §31) — وmigrations 0001 حصراً (سلف CON — لا flip) — والأدوات غير مثبتة (صفر pgBackRest/Barman) — والخطة إطار أول نسخة احتياطية معتمدة (Gate 3 وGate 7).

## الاعتماديات

[backup-architecture.md](backup-architecture.md) — D-112010 · [../engineering/infrastructure/backup-recovery-strategy.md](../engineering/infrastructure/backup-recovery-strategy.md) — D-111614 سلفاً · قرار ADR-112012.

## معايير القبول

AC-13 (توثيق PostgreSQL Recovery) — السبعة والستة والتدفق والضوابط بالحرفيات والجرد الحي.

## المراجع

- [object-storage-recovery-specification.md](object-storage-recovery-specification.md) — D-112014 · [../../infrastructure/docker/docker-compose.yml](../../infrastructure/docker/docker-compose.yml) — الحي · قرار ADR-112012.
