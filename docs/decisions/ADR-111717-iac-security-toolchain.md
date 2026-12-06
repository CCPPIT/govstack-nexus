# ADR-111717: سلسلة أدوات أمن IaC (IaC Security Toolchain)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111717 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## السياق (Context)

§16.1 الضوابط الثمانية (Static IaC Scanning · Policy as Code · Secrets Detection · Drift Detection · Deployment Approval) و§16.2 الأدوات (Checkov · tfsec · Trivy · OPA · Conftest + Sentinel) والدورة الثمانية — **والجسد**: صفر ملفات IaC فعلياً (صفر *.tf — فحص آلي — §27: "تعديل ملفات IaC" و"تثبيت Terraform" خارج النطاق سلفاً) والحوكمة السلفية (ADR-111519/D-111609 — Policy Validation وDrift — لا flip).

## بيان المشكلة (Problem Statement)

أي سلسلة أدوات أمن IaC تُعتمد؟

## محددات القرار (Decision Drivers)

الضوابط الثمانية · الأدوات الخمس · النموذج السلفي (التبنّي بعد Hosting — Stage 3 — لا flip) · نمط "لا أداة لمجرد شهرة" · §27.

## البدائل (Options Considered)

1. **Checkov/tfsec فوراً** — مرفوض: بلا ملفات IaC أصلاً (صفر *.tf) — و§27.
2. **بلا فحص IaC** — مرفوض: IaC Misconfiguration تهديد سلفي (§16.3 — Policy Validation) — والتبني قادم.
3. **أدوات متعددة متزامنة** — مرفوض: التراكم بلا حاجة — والسلسلة بعد اختيار أداة IaC ذاتها (ADR-111611 سلفاً — لا flip).

## القرار (Decision) والمسوغة (Rationale)

سلسلة **أمن-IaC-المرتبطة-بالتبنّي**: الضوابط الثمانية قيود مسبقة لأي ملف IaC مستقبلي — والأدوات تعتمد مع أداة IaC ذاتها (اتساق ADR-111611 — الأداة تختار الفاحص التكاملي) — والدورة الثمانية مسار كل تغيير — والتفصيل: [D-111716](../security/secure-iac-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا IaC بلا فحص مسبق — السلسلة جاهزة عند التبنّي. سلبية: بلا أدوات — لا IaC أصلاً.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — التفعيل مع أداة IaC.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [D-111716](../security/secure-iac-specification.md).
