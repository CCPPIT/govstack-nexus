# ADR-1392: استراتيجية النسخ الاحتياطي (Backup Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1392 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## السياق (Context)

§15.1 الأهداف الخمسة و§15.2 الأدوات الأربعة و§15.3 الثمانية والحرفية: **"لا يتم اعتماد أرقام RPO وRTO قبل تحديد المتطلبات التشغيلية"** — **والقائم**: pg_dump/pg_restore/psql متاحة بالصورة القائمة + حجم دائم nexus_pgdata (استمرارية وليست نسخاً) + **صفر Backup Jobs وملفات نسخ** (.dump/.backup = 0) — و§25: إعداد Backup Jobs محظور.

## بيان المشكلة (Problem)

أي استراتيجية نسخ احتياطي تُعتمد ومتى تُحدد أرقامها؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (بلا RPO/RTO قبل المتطلبات التشغيلية) · §25 · Database Corruption (High) · بيئة التشغيل معلقة · pg_dump المرشح الأساسي.

## البدائل (Alternatives)

1. **Backup Job يومي الآن** — مرفوض: §25 حصراً (إعداد Backup Jobs) + بلا متطلبات تشغيلية.
2. **Physical Backup الآن** — مرفوض: نطاق نشر — Logical كافٍ للتطوير.
3. **بلا استراتيجية نهائياً** — مرفوض: Database Corruption High — التصميم إلزامي.

## القرار المقترح (Proposed Decision)

استراتيجية **Logical-أولاً**: pg_dump أداة النسخ المرشحة (متاحة بالصورة) — جدولة النسخ والاحتفاظ والتشفير وموقع التخزين وصلاحياته بقرار معتمد بعد تحديد المتطلبات التشغيلية — ثم أرقام RPO/RTO (حرفياً بعد لا قبل) — وحجم nexus_pgdata حماية استمرارية لا نسخاً — التفصيل: [DBE-012](../engineering/development-environment/database/backup-policy.md).

## العواقب (Consequences)

إيجابية: أرقام مستقبلية مؤسسة بالمتطلبات — الأداة جاهزة. سلبية: بلا نسخ الآن — الموثق بالحرفية و§25.

## المخاطر (Risks)

Database Corruption (High) — الاستراتيجية وقرارها المعتمد يعالجان.

## الأثر الأمني (Security Impact)

تشفير النسخ وصلاحياتها بقرارها — لا تخزين مكشوف.

## الأثر التشغيلي (Operational Impact)

أمر pg_dump يدوي ممكن عبر الحاوية عند الحاجة — والجدولة بقرار.

## الأثر على الاختبار (Testing Impact)

Backup Restore Testing طبقة معلنة (DBE-014) — تفعيلها بقرار ADR-1393.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [DBE-012](../engineering/development-environment/database/backup-policy.md).
