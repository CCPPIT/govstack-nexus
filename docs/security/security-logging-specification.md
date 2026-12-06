# مواصفات السجلات الأمنية — Security Logging Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | السجلات الأمنية (D-111718 — §18) |
| **معرف الوثيقة** | MVB-PH11.1.17-D-111718 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## الغرض

توثيق السجل الأمني المركزي (§18) — والحرفية الحاكمة: **"يجب منع تسجيل كلمات المرور أو Tokens أو Secrets داخل السجلات"** — بجرد فعلي.

## النطاق

الأحداث الحادية عشرية · متطلبات التدقيق الثمانية · SIEM.

## التفاصيل التقنية

### 1) أحداث الأمن (§18.1 — الحادية عشرية)

Authentication Success · Authentication Failure · MFA Challenge · Authorization Denied · Privilege Escalation · Secret Access · Key Usage · Configuration Change · Infrastructure Deployment · Policy Change · Administrative Action — **والتقاطعات الموثقة بالسلف**: Authorization Denied والرفض من Backend (D-111209) وSecret Access وKey Usage (D-111709/D-111710 — Audit Secret Access) وConfiguration Change (سلاسل CFG) وInfrastructure Deployment (تدوير الحوكمة — D-111618).

### 2) متطلبات التدقيق (§18.2 — الثمانية) والحرفية

Timestamp · Actor Identity · Action · Target Resource · Result · Source Context عند توفره · Correlation ID · Relevant Policy Decision — **والحرفية الحاكمة: "يجب منع تسجيل كلمات المرور أو Tokens أو Secrets داخل السجلات"** — **متسقة حرفياً مع السلاسل السلفية (السجلات النظيفة — LDW-008: "لا يجوز تسجيل الحساسات في السجلات" — لا flip — التطابق الموضوعي) وCorrelation/Trace IDs السلفية (D-111317)** — وSource Context مشروط ("عند توفره") حرفياً.

### 3) تكامل SIEM (§18.3 — الأربعة) والحرفية

Wazuh · OpenSearch Security Analytics · Microsoft Sentinel · Cloud-native SIEM — **"دراسة تكامل سجلات الأمن مع SIEM عند الحاجة"** و**"يجب تحديد متطلبات الاحتفاظ بالسجلات، وسلامتها، وصلاحيات الوصول إليها وفق المتطلبات الحكومية المعمول بها"** — والجسد: صفر SIEM مثبت (§27: "تثبيت SIEM" خارج النطاق — فحص آلي) — والRetention بمتطلبات السلف (D-111316 نمطاً — وفق الحكومية).

## الاعتماديات

[../engineering/devops/observability-specification.md](../engineering/devops/observability-specification.md) — سلف الملاحظة · [../engineering/development-environment/workflow/logging-diagnostics-design.md](../engineering/development-environment/workflow/logging-diagnostics-design.md) — LDW-008 · قرار ADR-111719.

## معايير القبول

AC-20 (تحديد Audit Logging Requirements) — الحادية عشرية والثمانية والحرفية.

## المراجع

- [incident-response-plan.md](incident-response-plan.md) — D-111719 · [../engineering/infrastructure/infrastructure-monitoring-strategy.md](../engineering/infrastructure/infrastructure-monitoring-strategy.md) — D-111613 · قرار ADR-111719.
