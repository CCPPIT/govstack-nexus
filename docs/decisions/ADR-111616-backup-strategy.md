# ADR-111616: استراتيجية النسخ الاحتياطي (Backup Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111616 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## السياق (Context)

§18.1 النطاق السبعة عشرية-العشري و§18.2 الأنواع الخمسة (Full · Incremental · Differential · Snapshot · Point-in-Time Recovery) و§18.3 المتطلبات الثمانية (Encryption · Backup Integrity Verification · Restore Testing) — **والجسد**: صفر Backup Jobs فعلي (§27 حرفياً: "تشغيل Backup Jobs" خارج النطاق — فحص آلي بلا cron ولا jobs) — وسلاسل DBE السلفية (backup-policy/restore-policy — لا flip).

## بيان المشكلة (Problem)

أي استراتيجية نسخ تُعتمد؟

## محددات القرار (Decision Drivers)

النطاق (PostgreSQL · State · Configuration · Evidence) · الأنواع الخمسة · المتطلبات (Restore Testing إلزامي) · Inadequate Backups خطر §26 · السلاسل السلفية.

## البدائل (Options)

1. **Backup Jobs فورية** — مرفوض: §27 ("تشغيل Backup Jobs" محظور) — وبلا بنية مستهدفة أصلاً.
2. **بلا نسخ** — مرفوض: Inadequate Backups → فقدان البيانات خطر §26 — والمنصة حكومية حساسة.
3. **نسخ بلا اختبار استعادة** — مرفوض: Restore Testing وBackup Integrity Verification متطلبان حرفيان — ونسخة غير مجربة ليست نسخة.

## القرار المقترح (Proposed Decision)

استراتيجية **النسخ-المتدرج-المُختبر**: النطاق السبع إطار ما يُنسخ (PostgreSQL أولاً — ثم State وConfiguration عند التبنّي) — والأنواع الخمسة بالمستوى المناسب (Snapshots وPoint-in-Time Recovery بالخصائص المثبتة — حرفية HA سلفاً — لا flip) — والمتطلبات الثمانية قيود التشغيل (Encryption · Access Control · Retention · Integrity Verification · Restore Testing · Audit Trail) — والتفصيل: [D-111614](../engineering/infrastructure/backup-recovery-strategy.md).

## العواقب (Consequences)

إيجابية: استراتيجية جاهزة مسندة — لا نسخ رمزية. سلبية: بلا Jobs — التفعيل بالبنية الفعلية.

## المخاطر (Risks)

Inadequate Backups (§26) — "Restore Testing" تعالج حرفياً.

## الأثر الأمني (Security Impact)

Encryption وAccess Control للنسخ — Offsite Assessment بالقرار.

## الأثر التشغيلي (Operational Impact)

صفر Jobs — التفعيل مع البيئة الفعلية.

## الأثر على الاختبار (Testing Impact)

Restore Testing إطار قبول — وسلاسل الاختبار السلفية لا تتأثر.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §28). — التفصيل: [D-111614](../engineering/infrastructure/backup-recovery-strategy.md).
