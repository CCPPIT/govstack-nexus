# ADR-112223: تأجيل اختيار تقنيات الحوكمة (Governance Technology Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112223 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.22 — ضمن 11.1 |

## السياق (Context)

المرشحون ×10 (OPA · Conftest · Checkov · Terraform/OpenTofu · CSPM · OPA Testing · Drift Tools · Custom Reporting · Protected Storage) — **"الاختيار النهائي يعتمد على مزود البنية التحتية والأدوات المعتمدة في المراحل السابقة"** — و**"تثبيت OPA أو Conftest" و"تثبيت Checkov" حرفياً خارج النطاق §29** — والجسد: صفر أدوات مثبتة.

## بيان المشكلة (Problem Statement)

هل تُعتمد تقنيات الحوكمة قبل البيئة؟

## محددات القرار (Decision Drivers)

الحرفية (الاختيار بعد المزود والأدوات السلفية) · نمط الحد الأدنى السلفي (لا flip) · خارج النطاق حرفياً · Gate 3.

## البدائل (Options Considered)

1. **تثبيت OPA وCheckov فوراً** — مرفوض: "تثبيت OPA أو Conftest" و"تثبيت Checkov" حرفياً خارج النطاق §29.
2. **قائمة كاملة دفعة واحدة** — مرفوض: نمط الحد الأدنى السلفي ("لا ينبغي اعتماد جميع هذه الأدوات دفعة واحدة" — لا flip).
3. **تأجيل الاختيار بالمرشحين الموثقين** — مقبول: التقييم التوافقي عند البيئة (Gate 3).

## القرار (Decision) والمسوغة (Rationale)

توثيق المرشحين العشرة — وتأجيل أي اعتماد بعد المزود والأدوات المعتمدة — التفصيل: [../governance/policy-engine-evaluation.md](../governance/policy-engine-evaluation.md).

## العواقب الأمنية (Security Consequences)

إيجابية: الأدوات مسندة بالتوافق الفعلي — R-112212 (Tool Vendor Lock-in) مغطاة بPortability Assessment السلفي. سلبية: بلا أدوات — التنفيذ مؤجل.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا تثبيت — الفحص الآلي يثبت الصفر الأدواتي.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../governance/policy-engine-evaluation.md](../governance/policy-engine-evaluation.md).
