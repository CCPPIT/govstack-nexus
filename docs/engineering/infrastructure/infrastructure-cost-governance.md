# حوكمة تكاليف البنية التحتية — Infrastructure Cost Governance

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | حوكمة التكلفة (D-111616 — §19) |
| **معرف الوثيقة** | MVB-PH11.1.16-D-111616 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## الغرض

توثيق إدارة تكاليف البنية (§19) — بالهدف السلفي: **"دون فرض تعقيد تشغيلي أو تكاليف غير مبررة في المراحل المبكرة"** — بجرد فعلي.

## النطاق

الفئات العشرية · المتطلبات التسعة · المبادئ السبعة.

## التفاصيل التقنية

### 1) فئات التكلفة (§19.1 — العشرة)

Compute Cost · Database Cost · Storage Cost · Network Egress · Load Balancer Cost · CDN Cost · Monitoring Cost · Backup Cost · CI/CD Runner Cost · Security Services Cost — **والجسد**: صفر موارد سحابية (تكلفة البنية صفر فعلاً — CI بنمط Actions المجاني المتوقع بلا مصادقة على التكلفة — فحص آلي بلا Cloud Account).

### 2) متطلبات إدارة التكلفة (§19.2 — التسعة)

Resource Tagging · Cost Allocation · Budget Alerts · Resource Utilization Monitoring · Idle Resource Detection · Storage Lifecycle Policies · Environment Shutdown Policies · Monthly Cost Review · Cost Forecasting — **متسقة حرفياً مع Resource Tagging السلفية (§14.5 و§22.3 — D-111609 وADR-111519 — لا flip)** — وEnvironment Shutdown Policies اتساقاً مع بيئات التطوير (لا تشغيل مستمر بلا حاجة — §19.3).

### 3) مبادئ التحسين (§19.3 — السبعة)

1. "لا تحجز موارد أكبر من الحاجة الفعلية." 2. "لا تشغل بيئات غير ضرورية بصورة مستمرة." 3. "راقب نمو التخزين." 4. "راجع تكاليف Network Egress." 5. "استخدم Autoscaling عندما يكون مبرراً." 6. "راجع موارد CI/CD." 7. "افصل تكلفة Development عن Production." — **وAutoscaling المشروط ("عندما يكون مبرراً") اتساقاً مع حرفيتا Avoid Premature Complexity و§20.4 (لا توسع دون متطلبات واضحة — لا flip)** — والقرار ADR-111618 (بعد Hosting Strategy).

## الاعتماديات

[cloud-provider-evaluation.md](cloud-provider-evaluation.md) — D-111607 · [environment-provisioning.md](environment-provisioning.md) — Cost Allocation وTagging · قرار ADR-111618.

## معايير القبول

AC-16 (توثيق Cost Governance) — العشرة والتسعة والسبع بالحرفيات المشروطة.

## المراجع

- [infrastructure-architecture.md](infrastructure-architecture.md) — Cost Awareness (§4) · [acceptance-report.md](acceptance-report.md) — §29 · قرار ADR-111618.
