# معمارية النشر — Deployment Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية النشر (D-111508 — §12) |
| **معرف الوثيقة** | MVB-PH11.1.15-D-111508 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## الغرض

توثيق استراتيجيات النشر (§12) — بالحرفية: **"هذه الاستراتيجيات خيارات تقييمية، ولا ينبغي اعتماد إحداها دون معرفة البنية التحتية ومتطلبات Availability"** — بجرد فعلي.

## النطاق

الخيارات الخمسة · التوصية التأسيسية · المتطلبات التسعة.

## التفاصيل التقنية

### 1) خيارات الاستراتيجية (§12.1 — الخمسة)

| Strategy | Description | Use Case |
|---|---|---|
| Recreate | إيقاف النسخة القديمة وتشغيل الجديدة | أنظمة بسيطة أو نوافذ صيانة |
| Rolling Deployment | استبدال النسخ تدريجياً | تقليل الانقطاع |
| Blue-Green | تشغيل بيئتين والتبديل بينهما | تقليل مخاطر الانتقال |
| Canary | نشر تدريجي لمجموعة صغيرة | التغييرات عالية المخاطر |
| Feature Flags | تفعيل ميزات مستقلة عن النشر | Controlled Rollout |

— والحرفية فوقها: **"هذه الاستراتيجيات خيارات تقييمية، ولا ينبغي اعتماد إحداها دون معرفة البنية التحتية ومتطلبات Availability"** — وFeature Flags متسقة مع سلف CFG-010 ("ليست بديلاً عن Authentication أو Authorization" — لا flip).

### 2) التوصية التأسيسية (§12.2 — الخمسة) والحرفية الحاكمة

**"ابدأ بتصميم Deployment بسيط"** · **"تجنب إدخال Kubernetes دون مبرر"** · **"حدد متطلبات Availability أولاً"** · **"قيّم Docker Deployment"** · **"احتفظ بإمكانية الانتقال إلى استراتيجيات متقدمة عند الحاجة"** — متسقة حرفياً مع التدرج الرباعي السلفي (§28 سلف 11.1.14 — Progressive Adoption) — وcompose الحي (5 خدمات معرفة فعلاً بلا Kubernetes) نمط التقييم.

### 3) متطلبات النشر (§12.3 — التسعة)

Deployment Authorization · Artifact Verification · Configuration Validation · Database Compatibility · Health Checks (**موجودة فعلاً بنمط compose الحي**) · Deployment Logging · Failure Detection · Rollback Readiness · Post-Deployment Testing — والجسد: صفر نشر فعلي (§28 — Deployment Execution: NOT AUTHORIZED).

## الاعتماديات

[environment-promotion-policy.md](environment-promotion-policy.md) — D-111507 · [rollback-recovery-plan.md](rollback-recovery-plan.md) — D-111512 · قرار ADR-111510.

## معايير القبول

AC-11 (تحديد Deployment Strategy Options) — الخمسة والتوصية التأسيسية بالحرفية.

## المراجع

- [../containers/](../containers/) — سلف compose الحي · [acceptance-report.md](acceptance-report.md) — §30 · قرار ADR-111510.
