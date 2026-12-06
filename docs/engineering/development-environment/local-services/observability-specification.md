# مواصفة الرصد المحلي — Observability Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة الرصد (LS-014 — §16) |
| **معرف الوثيقة** | MVB-PH11.1.6-LS-014 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## الغرض

توثيق قدرة المطور على معرفة حالة الخدمات (§16) — والحرفية الحاكمة: **"يمكن تأجيل Prometheus وGrafana إلى مرحلة لاحقة إذا لم تكن هناك حاجة فعلية لهما في التطوير المحلي"** — دون Monitoring Stack فعلي (§24 حصراً).

## النطاق

المطلوب التسعي — بجرد فعلي.

## التفاصيل التقنية

### 1) المطلوب التسعي — الحالة الفعلية

| المتطلب | القائم |
|---|---|
| Service Health Status | healthchecks آلية للقاعدة وRedis (pg_isready · redis ping) + /api/health/ للتطبيق |
| Startup Errors | docker logs + depends_on يمنع بدء تابع لخدمة غير صحية |
| Application Logs | سجلات JSON الموحدة بمعرف الطلب (BE-013) |
| Worker Logs | `-l info` بالخدمة (نexus-celery — تعليق compose "بسجلات مفصلة") |
| Task Failures | سجلات الموحد + بلا آلية قائمة بعد |
| Queue Status | بلا أداة — تشخيص مستقبلي (README monitoring معلن) |
| Email Capture Inspection | بلا خدمة بريد (LS-006) — معلق |
| Database Connectivity | healthcheck pg_isready + اختبارات :memory: |
| Storage Availability | بلا تخزين كائنات — معلق |

### 2) المرجع المعلن بالمستودع

infrastructure/monitoring/README.md الحرفي: "مراقبة صحة عمال Celery وطول الطوابير ومعدلات الفشل" — **"الخطة: دمج Flower أو مقاييس Prometheus في مرحلة البنية التحتية المتقدمة"** — متسق حرفياً مع تأجيل الحرفية — القرار: ADR-1431 (Pending).

### 3) الحدود

لا Prometheus/Grafana/Flower الآن (§24) — الأدوات التشخيصية القائمة (healthchecks + logs + /api/health/) تكفي حرفياً.

## الاعتماديات

[../backend/logging-specification.md](../backend/logging-specification.md) — BE-013 · [../database/monitoring-specification.md](../database/monitoring-specification.md) — DBE-016 · قرار ADR-1431.

## معايير القبول

AC-14 (متطلبات الرصد معرفة) — التسعة بالحالة والمرجع المعلن.

## المراجع

- [../docker-architecture.md](../docker-architecture.md) · [local-services-readiness-report.md](local-services-readiness-report.md).
