# ADR-111721: عزل أمن تعدد المستأجرين (Multi-Tenant Security Isolation)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111721 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## السياق (Context)

§21 المتطلبات الثمانية ومستويات العزل الخمسة (Logical · Database-Level · Schema-Level · Dedicated Database · Dedicated Infrastructure) والحرفية: **"لا يتم اختيار نموذج العزل قبل اعتماد Multi-Tenancy Architecture ومتطلبات العملاء الحكوميين"** — و§7.4: **"تطبيق Tenant Isolation عند دعم تعدد المؤسسات"** — وCross-Tenant Data Exposure خطر **Critical** (R-111704).

## بيان المشكلة (Problem Statement)

أي نموذج عزل يُعتمد لمتعدد الحكومات والمؤسسات؟

## محددات القرار (Decision Drivers)

الحرفية (لا نموذج قبل اعتماد المعمارية والمتطلبات) · الخمسة (تدرج العزل) · Data Sovereignty الحكومية (§20.3 — لا سياسة واحدة — لا flip) · سلاسل الفصل السلفية (بيانات المواطنين — §10.4 — لا flip).

## البدائل (Options Considered)

1. **Logical Isolation وحده نهائياً** — مرفوض: Cross-Tenant Data Exposure خطر Critical — والحكومات تتطلب مستويات أعلى محتملاً.
2. **Dedicated Infrastructure لكل عميل فوراً** — مرفوض: الحرفية ("لا يتم اختيار نموذج العزل قبل اعتماد Multi-Tenancy Architecture") — وOver-Engineering نمطاً.
3. **بلا عزل معلن** — مرفوض: "منع الوصول غير المصرح به إلى بيانات المؤسسات الأخرى" (§7.4) حرفي.

## القرار (Decision) والمسوغة (Rationale)

نموذج **العزل-المؤجل-المتدرج**: المتطلبات الثمانية إطار العزل (Identity · Data · Authorization · Policies · Admin · Audit · Boundaries · Configuration) — والخمسة سلّم تدرج (من Logical إلى Dedicated Infrastructure) — والاختيار بعد اعتماد Multi-Tenancy Architecture ومتطلبات العملاء الحكوميين (الحرفية) — مع Tenant Audit Trails بكل مستوى — التفصيل: [D-111720](../security/government-security-governance.md).

## العواقب الأمنية (Security Consequences)

إيجابية: عزل مسند بمتطلبات سيادية — لا اختيار مسبق خاطئ. سلبية: بلا نموذج — القرار بعد المعمارية.

## العواقب التشغيلية (Operational Consequences)

البنية الحية أحادية المستأجر نمطاً — النموذج بقرارات العملاء.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [D-111720](../security/government-security-governance.md).
