# ADR-111606: نموذج استضافة PostgreSQL (PostgreSQL Hosting Model)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111606 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## السياق (Context)

§10.1: **PostgreSQL** قاعدة البيانات المقترحة — **"لكن نموذج الاستضافة لم يعتمد بعد"** — والخيارات الأربعة (§10.2: Self-Hosted · Managed · Private Cloud · Government Data Center) والمتطلبات الاثنتا عشرية (§10.3) وحرفية HA: **"لا ينبغي تفعيل كل هذه الخصائص دون تحديد RTO وRPO وAvailability Requirements"** — **والجسد الحي**: nexus-postgres حي (postgres:16-alpine — سلف CON المجمد) وinit/01-init.sql حية و:memory: بالاختبارات (سلف D-111205 — فجوة PostgreSQL الموثقة) — وصفر PostgreSQL Instance سحابية (§27).

## بيان المشكلة (Problem)

أي نموذج استضافة يُعتمد للإنتاج؟

## محددات القرار (Decision Drivers)

الحرفية ("نموذج الاستضافة لم يعتمد بعد") · HA المشروطة (RTO/RPO أولاً) · المتطلبات الاثنتا عشرية · §4.1 (Government Data Center خيار سيادي — لا افتراض موحد) · §27.

## البدائل (Options)

1. **Managed فوراً** — مرفوض: الحرفية صريحة ("نموذج الاستضافة لم يعتمد بعد") و§27 ("إنشاء PostgreSQL Instance" محظور).
2. **HA كامل مبكراً** — مرفوض: حرفية §10.4 ("لا ينبغي تفعيل كل هذه الخصائص دون تحديد RTO وRPO") — والرباعية المنعّة سلفاً.
3. **SQLite إنتاجياً** — مرفوض: PostgreSQL المقترحة الموثقة وفجوة SQLite الموثقة سلفاً (D-111205 — "لا ينبغي الاعتماد على SQLite وحدها" — لا flip).

## القرار المقترح (Proposed Decision)

تأجيل **اختيار النموذج** بقرار معتمد بعد Discovery (Stage 1 — Workload وHosting Constraints وData Residency — §29) — والنمط المجسد حاضراً (nexus-postgres الحي للتطوير) — والمتطلبات الاثنتا عشرية إطار أي اختيار — وHA بالخصائص المثبتة فقط (الحرفية) — والتفصيل: [D-111606](../engineering/infrastructure/database-infrastructure.md).

## العواقب (Consequences)

إيجابية: الاختيار مبنياً على متطلبات مقاسة لا افتراضات. سلبية: بلا قاعدة إنتاجية — القرار مؤجل موثقاً.

## المخاطر (Risks)

Single Point of Failure (§26) — "Availability Assessment" تعالج حرفياً.

## الأثر الأمني (Security Impact)

Network Isolation وEncryption وAudit Requirements — قيود أي استضافة.

## الأثر التشغيلي (Operational Impact)

nexus-postgres الحي كما هو — الإنتاج بقرار.

## الأثر على الاختبار (Testing Impact)

:memory: الحي نمط الاختبار — وفجوة PostgreSQL موثقة تستكمل بالقرار.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §28). — التفصيل: [D-111606](../engineering/infrastructure/database-infrastructure.md).
