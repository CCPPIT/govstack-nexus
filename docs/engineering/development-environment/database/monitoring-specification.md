# مواصفة مراقبة قاعدة البيانات — Database Monitoring Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة المراقبة (DBE-016 — §18) |
| **معرف الوثيقة** | MVB-PH11.1.5-DBE-016 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## الغرض

توثيق استراتيجية المراقبة والتشخيص (§18) — والحرفية الحاكمة: **"في مرحلة التطوير، تكفي أدوات التشخيص المناسبة، أما Production Observability فتحتاج تصميماً مستقلاً"** — دون تثبيت أدوات مراقبة (§25).

## النطاق

المحاور التسعة المراقبة — بجرد فعلي.

## التفاصيل التقنية

### 1) المحاور التسعة — الحالة الفعلية

| المحور | الوضع |
|---|---|
| Database Availability | **قائمة فعلاً** — healthcheck pg_isready (كل 5 ثوان · مهلة 3 · 10 محاولات) |
| Connection Count | تشخيص يدوي مستقبلاً (pg_stat_activity عبر psql) — بلا أداة |
| Query Performance | مستقبلي بقرار ADR-1395 (بلا أداة الآن) |
| Slow Queries | مستقبلي — log_min_duration_statement بقرار تكوين معتمد |
| Database Size | تشخيص يدوي (psql) — بلا أداة |
| Storage Usage | حجم nexus_pgdata بDocker — بلا أداة |
| Lock Contention | تشخيص يدوي مستقبلاً |
| Transaction Failures | عبر سجلات Django الموحدة (JSON بمعرف الطلب) |
| Backup Status | معلق — بقرار النسخ (ADR-1392/1393) |

### 2) التشخيص القائم

فحصا الجاهزية بcompose (pg_isready · redis ping) + /api/health/ بالتطبيق + سجلات الحاويات — تكفي مرحلة التطوير حرفياً — وأدوات المراقبة الخارجية (metrics · dashboards) بقراراتها بعد بيئة النشر.

### 3) الحدود

لا أدوات مراقبة جديدة (§25) · لا Production Observability الآن (الحرفية) — تصميمها المستقل برهان مراحل Operations.

## الاعتماديات

[../backend/logging-specification.md](../backend/logging-specification.md) — BE-013 · [database-tools-specification.md](database-tools-specification.md) · قرار ADR-1395.

## معايير القبول

AC-18 (متطلبات المراقبة معرفة) — التسعة بالحالة والحرفية.

## المراجع

- [../docker-architecture.md](../docker-architecture.md) · [database-readiness-report.md](database-readiness-report.md).
