# ADR-111704: معمارية التحكم بالأدوار (RBAC Architecture)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111704 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## السياق (Context)

§7.1 الأدوار السبعة والحرفية: **"هذه الأدوار مقترحة، وتحتاج إلى اعتمادها ضمن Identity and Access Management Architecture"** — و§7.4: **"التحقق من الصلاحيات في Backend وليس في واجهة المستخدم فقط"** — **والجسد الحي**: أدوار RBAC السبعة السلفية (D-111209 — مطابقة الهيكل الفعلي) وidentity_access الوحدة الحية.

## بيان المشكلة (Problem Statement)

أي معمارية RBAC تُعتمد؟

## محددات القرار (Decision Drivers)

الحرفية (مقترحة — اعتماد ضمن IAM) · §7.4 (Backend حصراً — الرفض من المصدر) · السلاسل السلفية (D-111209 — لا flip) · Overprivileged Accounts خطر R-111702.

## البدائل (Options Considered)

1. **تفويض بالواجهة الأمامية** — مرفوض: §7.4 حرفياً ("التحقق من الصلاحيات في Backend وليس في واجهة المستخدم فقط") — وسلاسل السلف.
2. **أدوار نهائية بدون اعتماد** — مرفوض: الحرفية صريحة ("تحتاج إلى اعتمادها ضمن Identity and Access Management Architecture").
3. **بلا RBAC** — مرفوض: SEC-002 هدف معلن — والمؤسسات المتعددة تحتاجه.

## القرار (Decision) والمسوغة (Rationale)

معمارية **RBAC-الخلفي-المعتمد**: السبعة أدوار (المتقاطعة حرفياً مع الفئات البشرية §5.1) تُعتمد ضمن IAM عند القرار — والتحقق حصراً بالBackend (identity_access الوحدة الحية نمطاً) — وObject-Level Authorization متطلب (§7.4) — والمراجعة الدورية — التفصيل: [D-111704](../security/authorization-specification.md) و[D-111705](../security/rbac-matrix.md).

## العواقب الأمنية (Security Consequences)

إيجابية: الرفض من المصدر — لا ثقة بالعميل — تخفيف Overprivileged. سلبية: بلا أدوار منشأة — بالاعتماد.

## العواقب التشغيلية (Operational Consequences)

identity_access الحية كما هي — التأسيس بقرار IAM.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [D-111705](../security/rbac-matrix.md).
