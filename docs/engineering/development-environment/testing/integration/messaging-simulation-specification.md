# مواصفة محاكاة الرسائل — Messaging Simulation Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | محاكاة الرسائل (D-111311 — §13) |
| **معرف الوثيقة** | MVB-PH11.1.13-D-111311 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## الغرض

توثيق محاكاة خدمات الرسائل والبريد والإشعارات (§13) — بجرد فعلي.

## النطاق

السيناريوهات التسعة · اختبار البريد المحلي.

## التفاصيل التقنية

### 1) سيناريوهات المحاكاة (§13.1 — التسعة)

Message Accepted · Message Delivered · Delivery Delayed · Delivery Failed · Invalid Recipient · Provider Unavailable · Rate Limit Exceeded · Duplicate Message · Webhook Delivery — وتقاطعها مع INT-006 (Notification Delivery — D-111305) وMessaging BB (Send, Delivery, Failure — D-111308).

### 2) اختبار البريد المحلي (§13.2)

خيارات مرشحة: **Mailpit · MailHog · Django Console Email Backend** — والحرفية: **"يمكن استخدام هذه الخيارات حسب الحاجة، بعد مراجعة توافقها مع البيئة المحلية"** — والحرفية الحاكمة: **"يجب ألا ترسل الاختبارات رسائل حقيقية إلى مستلمين خارجيين"** — والحدود (§27): تثبيت Mailpit أو MinIO محظور — وقرار ADR-111310 (الخيار بعد مراجعة التوافق — Tool Selection ضمن D-111318).

### 3) الجسد الحي

**CELERY_TASK_ALWAYS_EAGER = True** (testing.py الحي — المهام فورية بلا وسيط، ومنها أي مهام إشعار مستقبلاً — نمط العزل) — وصفر محاكاة رسائل فعلية (فحص آلي — messaging adapter حي بالجرد بلا تنفيذ — §27: تشغيل خدمات خارجية محظور) — والبريد بلا SMTP حقيقي بالإعدادات (جرد CFG).

## الاعتماديات

[mock-services-architecture.md](mock-services-architecture.md) — D-111306 · [local-integration-environment.md](local-integration-environment.md) — D-111314 (Email Testing بالStandard) · قرار ADR-111310.

## معايير القبول

AC-12 (تحديد Messaging Simulation) — التسعة والخيارات الثلاثة والحرفية الحاكمة.

## المراجع

- [integration-diagnostics-specification.md](integration-diagnostics-specification.md) — D-111317 · [phase-readiness-report.md](phase-readiness-report.md) — §27 · قرار ADR-111310.
