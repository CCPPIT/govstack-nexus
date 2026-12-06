# ADR-112122: تأجيل اختيار تقنيات FinOps (FinOps Technology Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112122 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## السياق (Context)

المرشحون العشرة (Native Cloud Billing APIs · Cloud Cost Reports · OpenCost · Prometheus · Grafana · Python / SQL · PostgreSQL / Analytics Store · Terraform / OpenTofu · Policy-as-Code) — **"OpenCost مفيد لتحليل تكاليف بيئات Kubernetes، ولا يمثل بديلاً شاملاً لكل جوانب FinOps في بيئة لا تستخدم Kubernetes"** — و**"تثبيت FinOps Tools" و"إنشاء Kubernetes Cluster" حرفياً خارج النطاق §32** — والجسد: صفر أدوات مثبتة.

## بيان المشكلة (Problem Statement)

هل تُعتمد أدوات FinOps قبل الحاجة الفعلية؟

## محددات القرار (Decision Drivers)

الحرفية (OpenCost مقيد بKubernetes — لا Cluster فعلي) · نمط الحد الأدنى السلفي (لا flip) · خارج النطاق حرفياً · Gate 8.

## البدائل (Options Considered)

1. **تثبيت OpenCost/Prometheus/Grafana** — مرفوض: "تثبيت FinOps Tools" حرفياً خارج النطاق §32.
2. **OpenCost حلاً شاملاً** — مرفوض: "ولا يمثل بديلاً شاملاً لكل جوانب FinOps في بيئة لا تستخدم Kubernetes" حرفياً.
3. **تأجيل الاختيار بالمرشحين الموثقين** — مقبول: التقييم التوافقي عند الحاجة (Gate 8).

## القرار (Decision) والمسوغة (Rationale)

توثيق المرشحين العشرة — وتأجيل أي اعتماد بعد التقييم التوافقي مع البيئة الفعلية — FinOps Tooling: NOT SELECTED — التفصيل: [../finops/finops-architecture.md](../finops/finops-architecture.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا تضخم أدوات — كل أداة مسندة بالتوافق. سلبية: بلا أدوات — التنفيذ مؤجل.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا تثبيت — الفحص الآلي يثبت الصفر الأدواتي.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../finops/finops-architecture.md](../finops/finops-architecture.md).
