# مواصفات اختبار أمن قواعد البيانات والبيانات — Database & Data Security Test Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | أمن البيانات (D-111813 — §17) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111813 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق اختبار الضوابط الحامية للبيانات (§17) — والحرفية الحاكمة: **"يجب عدم استخدام بيانات حكومية حقيقية أو بيانات شخصية فعلية في الاختبارات دون تصريح وضوابط مناسبة"** — بجرد فعلي.

## النطاق

الفئات الحادية عشرية · الحرفية · الجسد الحي.

## التفاصيل التقنية

### 1) فئات الاختبار (§17 — الحادية عشرية)

Database Access Control · Least Privilege · Encryption at Rest · Encryption in Transit · Backup Protection · Sensitive Data Exposure · Tenant Isolation · Data Retention · Audit Integrity · SQL Injection Resistance · Database Error Handling — **متسقة حرفياً مع سلاسل السلف (الوصول والفصل — D-111704 · التشفير — D-111711 · النسخ — D-111614 · الاحتفاظ — D-111316 · سلامة التدقيق — D-111718 · SQL Injection بمخاطر Backend — D-111808 — لا flip)**.

### 2) الحرفية الحاكمة والجسد

**"يجب عدم استخدام بيانات حكومية حقيقية أو بيانات شخصية فعلية في الاختبارات دون تصريح وضوابط مناسبة"** — **متسقة حرفياً مع منع بيانات المواطنين السلفي ("لا يجوز نسخ بيانات المواطنين أو البيانات الحكومية الحقيقية إلى بيئات التطوير والاختبار" — §10.4 — D-111506 وSynthetic Data بالسلاسل — لا flip — التطابق الموضوعي)** — **والجسد الحي**: :memory: الحي بالعزل الجذري (سلف D-111205) والبيانات الاصطناعية السلفية (Seed والFactories — D-111302/111303 — "هذا المثال تعليمي") — وnexus-postgres الحي (compose — بلا بيانات حقيقية — volumes dev) — وCleanup حصراً على قواعد الاختبار (السلف المطلق — لا flip).

## الاعتماديات

[../engineering/development-environment/testing/test-data-management-policy.md](../engineering/development-environment/testing/test-data-management-policy.md) — منع البيانات الحقيقية · [../engineering/development-environment/testing/integration/synthetic-data-specification.md](../engineering/development-environment/testing/integration/synthetic-data-specification.md) — البيانات الاصطناعية السلفية · [../security/encryption-architecture.md](../security/encryption-architecture.md) — D-111711 · قرار ADR-111811.

## معايير القبول

AC-14 (توثيق Database Security Tests) — الحادية عشرية بالحرفية والجسد السلفي.

## المراجع

- [../engineering/development-environment/testing/integration/](../engineering/development-environment/testing/integration/) — السلف · [file-security-test-specification.md](file-security-test-specification.md) — D-111814 · قرار ADR-111811.
