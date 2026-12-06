# تقرير تقييم مزودي Cloud — Cloud Provider Evaluation Report

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تقييم الـCloud (D-111607 — §12) |
| **معرف الوثيقة** | MVB-PH11.1.16-D-111607 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## الغرض

توثيق استراتيجية السحابة (§12) — والحرفية الحاكمة: **"يجب اختيار مزود الاستضافة بناءً على متطلبات المشروع الفعلية، وليس بناءً على شهرة المزود أو انتشار استخدامه"** — بجرد فعلي.

## النطاق

النماذج الستة · المزودون الستة · مصفوفة التقييم · مبدأ القرار.

## التفاصيل التقنية

### 1) نماذج النشر السحابي (§12.1 — الستة)

Public Cloud · Private Cloud · Hybrid Cloud · Government Cloud · On-Premises · Multi-Cloud — **والجسد**: صفر Cloud فعلي (لا Cloud Account ولا VMs — §27 حرفياً: "إنشاء Cloud Account" و"إنشاء Virtual Machines" خارج النطاق — فحص آلي).

### 2) المزودون (§12.2 — الستة) والمصفوفة (§12.3)

AWS · Microsoft Azure · Google Cloud · Regional Cloud Providers · Government Cloud Providers · Self-Hosted Infrastructure — **"لا يوجد مزود معتمد حالياً"** — والمصفوفة: Security Capabilities (**Critical**) · Government Compliance (**Critical**) · Data Residency (**Critical**) · Regional Availability وPostgreSQL Support وContainer Support وObject Storage وNetworking Capabilities وDisaster Recovery وCost Predictability وOperational Complexity (High) · Vendor Lock-in (Medium / High) — **والحرفية فوقها: "لا يجوز افتراض أن جميع الحكومات يمكنها استخدام نفس نموذج الاستضافة أو نفس مزود Cloud" (§4.1 — لا flip)**.

### 3) مبدأ القرار (§12.4) والحرفية المزدوجة

**"يجب اختيار مزود الاستضافة بناءً على متطلبات المشروع الفعلية، وليس بناءً على شهرة المزود أو انتشار استخدامه"** — **"GOVSTACK NEXUS قد يحتاج مستقبلاً إلى دعم نماذج استضافة مختلفة تبعاً لمتطلبات الحكومات والعملاء، لكن ذلك لا يعني أن MVP يجب أن يبدأ بـ Multi-Cloud Architecture"** — متسقة مع نمط "لا أداة لمجرد شهرة" السلفي (D-111215) والتجنب السلفي (§20.4 — Multi-Cloud — لا flip) — والقراران ADR-111608 وADR-111609 بعد Stage 1 Discovery (§29 — Infrastructure Requirements الفعلية).

## الاعتماديات

[registry-evaluation.md](../development-environment/cicd/registry-evaluation.md) — الحرفية السلفية المجاورة (لا Registry قبل Hosting Strategy) · [iac-architecture.md](iac-architecture.md) — D-111609 · قرارا ADR-111608 وADR-111609.

## معايير القبول

AC-07 (تقييم Cloud Deployment Models) — الستة والمصفوفة والمبدأ المزدوج بالحرفية.

## المراجع

- [../devops/infrastructure-as-code-assessment.md](../devops/infrastructure-as-code-assessment.md) — سلف IaC · [acceptance-report.md](acceptance-report.md) — Cloud Provider PENDING (§28) · قرارا ADR-111608 وADR-111609.
