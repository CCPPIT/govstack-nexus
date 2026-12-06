# سجل قرارات المرحلة 10.7.13 (ADR Register)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل قرارات المرحلة — التخزين والتخزين المؤقت |
| **معرف الوثيقة** | MVB-PH10.7.13-SC-023 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §32) |
| **المالك** | فريق معمارية GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.7.13 |

## الغرض

خريطة قرارات المرحلة الاثنتين والعشرين (§27) — كل قرار بأقسامه العشرة المطلوبة حرفياً (Context · Problem · Proposed Decision · Alternatives · Consequences · Security Implications · Operational Implications · **Performance Implications** · Testing Requirements · Approval Status) بامتدادات السلسلة (محددات القرار · المخاطر) — كلها بحالة **Proposed — Pending Approval (بوابة §32)**.

## النطاق

| القرار | الوثيقة التفصيلية | الحالة |
|---|---|---|
| [ADR-10713-001](../../decisions/ADR-10713-001-storage-architecture.md) | معمارية التخزين | Proposed — بوابة §32 |
| [ADR-10713-002](../../decisions/ADR-10713-002-relational-object-storage.md) | العلائقي مقابل الكائني | Proposed — بوابة §32 |
| [ADR-10713-003](../../decisions/ADR-10713-003-storage-provider-abstraction.md) | تجريد مزودي التخزين | Proposed — بوابة §32 |
| [ADR-10713-004](../../decisions/ADR-10713-004-object-storage-provider-selection.md) | انتقاء مزود التخزين | Proposed — بوابة §32 |
| [ADR-10713-005](../../decisions/ADR-10713-005-file-metadata-strategy.md) | استراتيجية الفوقية | Proposed — بوابة §32 |
| [ADR-10713-006](../../decisions/ADR-10713-006-upload-architecture.md) | معمارية الرفع | Proposed — بوابة §32 |
| [ADR-10713-007](../../decisions/ADR-10713-007-download-architecture.md) | معمارية التنزيل | Proposed — بوابة §32 |
| [ADR-10713-008](../../decisions/ADR-10713-008-file-integrity-checksum.md) | السلامة وchecksum | Proposed — بوابة §32 |
| [ADR-10713-009](../../decisions/ADR-10713-009-malware-scanning-strategy.md) | استراتيجية الفحص | Proposed — بوابة §32 |
| [ADR-10713-010](../../decisions/ADR-10713-010-document-classification-access-control.md) | التصنيف والوصول | Proposed — بوابة §32 |
| [ADR-10713-011](../../decisions/ADR-10713-011-storage-lifecycle-retention.md) | دورة الحياة والاحتفاظ | Proposed — بوابة §32 |
| [ADR-10713-012](../../decisions/ADR-10713-012-multipart-upload-strategy.md) | الرفع متعدد الأجزاء | Proposed — بوابة §32 |
| [ADR-10713-013](../../decisions/ADR-10713-013-cache-architecture.md) | معمارية التخزين المؤقت | Proposed — بوابة §32 |
| [ADR-10713-014](../../decisions/ADR-10713-014-cache-pattern-selection.md) | انتقاء النمط | Proposed — بوابة §32 |
| [ADR-10713-015](../../decisions/ADR-10713-015-cache-key-strategy.md) | استراتيجية المفاتيح | Proposed — بوابة §32 |
| [ADR-10713-016](../../decisions/ADR-10713-016-cache-invalidation-strategy.md) | استراتيجية الإبطال | Proposed — بوابة §32 |
| [ADR-10713-017](../../decisions/ADR-10713-017-redis-assessment.md) | تقييم Redis | Proposed — بوابة §32 |
| [ADR-10713-018](../../decisions/ADR-10713-018-cache-failure-strategy.md) | استراتيجية الفشل | Proposed — بوابة §32 |
| [ADR-10713-019](../../decisions/ADR-10713-019-storage-cache-observability.md) | المراقبة | Proposed — بوابة §32 |
| [ADR-10713-020](../../decisions/ADR-10713-020-backup-recovery-strategy.md) | النسخ والاستعادة | Proposed — بوابة §32 |
| [ADR-10713-021](../../decisions/ADR-10713-021-storage-cache-testing.md) | الاختبار | Proposed — بوابة §32 |
| [ADR-10713-022](../../decisions/ADR-10713-022-storage-security-data-sovereignty.md) | الأمن وسيادة البيانات | Proposed — بوابة §32 |

## التفاصيل التقنية

**التسويات المركزية:** C-26 (استراتيجية التخزين والتخزين المؤقت — فصل المحتوى عن الفوقية · عقود مستقلة عن المزودين · Cache-Aside أولاً · Redis غير إلزامي) وD-39 (تأجيل بنية التخزين والتخزين المؤقت الفعلية — §31 حرفياً: الحظر الخمسة عشر — تفعيل عند أول حالة معتمدة + مراجعة أمنية وحوكمة إقامة + ADR — سلم D-29..D-38) — في [سجل القرارات](../repository/repository-decisions.md).

**قائمة المرسيات:** DOC-12 (الجذر Port/Adapter) · EA-004 (ObjectStoragePort — العقد المثيل) · EA-005/006 (التوافقية والانتقاء) · EA-008/009 (المهلة والإعادة للفشل) · EA-011 (التبرير بالحمل) · EA-016 (الآثار الخارجية للرفع) · EA-017/018 (الملاحظة والاختبار) · EA-021 (حوكمة الاعتماديات) · REP-001/002 (معايير العقود) · REP-011/QS-013 (الأمن والعزل) · QS-005/QS-018 (العقود والملاحظة) · DI-009 (الأقفال) · DI-016 (التدقيق) · ADR-1078-015 (الأحداث المجرّدة) · TX-016/017 (المقاييس) · UOW-017 · PM/ORM/C-11 (حدود النموذج) · D-21/D-27/D-38/D-39.

## الاعتماديات

كل وثائق SC-001..022 · [سجل القرارات](../repository/repository-decisions.md) · C-26/D-39.

## معايير القبول

- AC-24: القرارات مراجعة وحالات الاعتماد مسجلة (22/22 بالجدول أعلاه).
- الحالة: Proposed — Pending Approval (بوابة §32).

## المراجع

MVB-PH10.7.13 §27 · §28 (SC-001..023) · C-26/D-39.
