# ADR-111905: اعتماد نموذج السجل والتطبيع (Log Schema and Normalization)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111905 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## السياق (Context)

Schema الموحد (timestamp · level · service · event_type · actor_id · request_id · source · environment · outcome) والإثراء الثماني — **"هذا نموذج بيانات توضيحي فقط، وليس سجلاً حقيقياً"** — **"هذا سيناريو افتراضي لتوضيح تحليل الأحداث، وليس ادعاء بوجود حادث"** — والجسد الحي: Correlation IDs السلفية (D-111718) وأدوار RBAC والبيئات الثلاث.

## بيان المشكلة (Problem Statement)

هل يُعتمد Schema موحد للتطبيع أم تُحلل السجلات بصيغها الأصلية؟

## محددات القرار (Decision Drivers)

Schema التسعي · الإثراء الثماني · الحرفيتان (نموذج توضيحي · لا ادعاء حادث) · الاتساق السلفي.

## البدائل (Options Considered)

1. **تحليل بالصيغ الأصلية** — مرفوض: يفقد التطبيع ويمنع الربط الآلي.
2. **اعتماد ECS/OCSF القياسي حصراً** — مرفوض: اختيار قياسي يحتاج تقييم منصة SIEM أولاً (PENDING — D-111907).
3. **اعتماد Schema التسعي والإثراء الثماني** — مقبول: قابل للتوافق مع أي منصة مستقبلية.

## القرار (Decision) والمسوغة (Rationale)

اعتماد نموذج السجل الموحد وخط التطبيع والإثراء توثيقياً — والتوافق القياسي يقيّم مع المنصة — التفصيل: [../security-operations/event-normalization-specification.md](../security-operations/event-normalization-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: التحليل الآلي ممكن عند التفعيل بلا إعادة هندسة. سلبية: بلا سجلات فعلية — النموذج توضيحي.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا معالجة فعلية.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-operations/event-normalization-specification.md](../security-operations/event-normalization-specification.md).
