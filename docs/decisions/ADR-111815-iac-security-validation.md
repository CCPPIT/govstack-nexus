# ADR-111815: اعتماد تحقق أمن البنية ككود (IaC Security Validation)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111815 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## السياق (Context)

الطبقات الثمانية (Syntax Validation → Post-Deployment Verification) والمرشحون الخمسة (Checkov · Trivy · Conftest · OPA · Terraform Validation) — **"لا يتم اعتماد أي أداة أو تشغيلها على بيئة فعلية قبل تحديد النطاق"** — **والجسد الحي**: صفر ملفات IaC فعلياً — والاتساق السلفي (الحوكمة الثمانية ADR-111519 وضوابط IaC الآمنة D-111716).

## بيان المشكلة (Problem Statement)

هل تُعتمد بوابة تحقق IaC قبل وجود ملفات IaC؟

## محددات القرار (Decision Drivers)

الجسد (صفر *.tf) · الطبقات الثمانية · الاتساق السلفي (Approval Before Apply) · خارج النطاق (تعديل IaC).

## البدائل (Options Considered)

1. **كتابة Terraform وفحصه** — مرفوض: "تعديل ملفات IaC" خارج النطاق وIaC مجمد سلفاً.
2. **بوابة CI لفحص IaC** — مرفوض: تعديل CI خارج النطاق.
3. **إطار قبول أول ملف مستقبلي** — مقبول: الطبقات الثمانية بوابة قبول عند Stage 3 (بقرار التبنّي).

## القرار (Decision) والمسوغة (Rationale)

اعتماد إطار التحقق الثماني كبوابة قبول لأول ملف IaC مستقبلي — والطبقات تتكامل مع الحوكمة السلفية دون تكرار — التفصيل: [../security-testing/iac-security-test-specification.md](../security-testing/iac-security-test-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا ملف IaC مستقبلي يُطبق دون الثمانية. سلبية: بلا تحقق فعلي (لا ملفات أصلاً).

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — صفر IaC يفحصه الآلي — الإطار توثيقي.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-testing/iac-security-test-specification.md](../security-testing/iac-security-test-specification.md).
