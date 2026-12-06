# استراتيجية مراقبة الإصدارات — Release Observability Strategy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مراقبة الإصدارات (D-111516 — §20) |
| **معرف الوثيقة** | MVB-PH11.1.15-D-111516 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## الغرض

توثيق الإشارات التشغيلية المرتبطة بكل إصدار (§20) — **"يجب ربط كل Release بإشارات تشغيلية تساعد على اكتشاف المشاكل"** — بجرد فعلي.

## النطاق

الإشارات الثلاثية · الارتباط الخماسي.

## التفاصيل التقنية

### 1) الإشارات المطلوبة (§20.1 — الثلاثية)

**Metrics**: Request Rate · Error Rate · Latency · Resource Utilization · Deployment Failure Rate · **Logs**: Application Logs · Deployment Logs · Migration Logs · Security Events · **Traces**: Distributed Request Tracing عند الحاجة · Cross-Service Request Correlation · Error Traceability — **والجسد الحي نمطاً**: السجلات النظيفة (LDW-008) وobservability الحي (test_observability + سلاسل الملاحظة السلفية — بنية المراقبة بinfrastructure/monitoring) — والمنصة المتكاملة بقرارها (§21 — OpenTelemetry-Compatible Stack — PENDING).

### 2) ارتباط الإصدار (§20.2 — الخمسة) والحرفية

**"يجب أن يكون ممكناً معرفة الإصدار المسؤول عن مشكلة تشغيلية معينة"** — عبر: Release ID · Build ID · Commit SHA · Artifact Digest · Deployment Timestamp — **والتتبع الحاكم (CD-009) يتحقق بالحقول الخمسة** — متسق مع هوية الـArtifact الثلاثية عشر (D-111503) وبيانات الإصدار (D-111510) وCorrelation/Trace IDs السلفية (D-111317) — والقرار ADR-111518.

## الاعتماديات

[release-management.md](release-management.md) — D-111510 · [../workflow/logging-diagnostics-design.md](../workflow/logging-diagnostics-design.md) — LDW-008 · قرار ADR-111518.

## معايير القبول

AC-19 (تحديد Release Observability) — الثلاثية والارتباط الخماسي بالحرفية.

## المراجع

- [../testing/automation/test-reporting-standard.md](../testing/automation/test-reporting-standard.md) — السلف إن وجد · [post-deployment-verification.md](post-deployment-verification.md) — D-111515 · قرار ADR-111518.
