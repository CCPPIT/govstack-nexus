# هندسة إدارة الهويات — IAM Architecture Document

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية IAM (D-111702 — §5) |
| **معرف الوثيقة** | MVB-PH11.1.17-D-111702 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## الغرض

توثيق إدارة الهويات (§5) — والحرفية الحاكمة: **"لا يجوز مشاركة حساب شخصي بين الخدمات أو استخدام حساب مسؤول بشري لتشغيل العمليات الآلية"** — بجرد فعلي.

## النطاق

فئات الهويات · الـIdP والمرشحون الأربعة · البروتوكولات.

## التفاصيل التقنية

### 1) فئات الهويات (§5.1)

**A. Human Identities** (الثمانية): Platform Administrator · Government Administrator · Organization Administrator · Software Provider · Technical Reviewer · Compliance Assessor · Security Auditor · Government Architect — **B. Machine Identities** (الستة): Backend Service Identity · CI/CD Pipeline Identity · Background Worker Identity · Database Service Identity · External Integration Identity · Deployment Agent Identity — **والحرفية فوقها: "لا يجوز مشاركة حساب شخصي بين الخدمات أو استخدام حساب مسؤول بشري لتشغيل العمليات الآلية"** — متسقة مع أسماء الحاويات الثابتة السلفية (nexus-celery حساب خدمة مستقل بcompose — سلف CON).

### 2) مزود الهوية (§5.2) — المرشحون الأربعة والحرفية

Keycloak (Open-source IAM) · Authentik · Managed Identity Provider · Cloud-native IAM — لإدارة: Authentication · SSO · MFA · Identity Federation · Session Management · Account Lifecycle · Identity Audit — **قرار الاختيار: PENDING APPROVAL** — **"يجب تقييم التوافق مع OIDC وOAuth 2.0 وSAML 2.0 بحسب حالات الاستخدام الفعلية"** — **والجسد الحي المؤجل**: المصادِقات الافتراضية بالsettings ("يضاف JWT في مرحلة المصادقة الفعلية" — تعليق الحي المباشر — الجرد الدقيق) — وidentity_access الوحدة الحية (DDD كاملة — application/domain/infrastructure/presentation) نمط المستقبل المحلي — والربط المستقبلي بالفئات الثمانية البشرية (أدوار السلف السبعة — D-111209 نمطاً).

## الاعتماديات

[../engineering/development-environment/testing/security-testing-strategy.md](../engineering/development-environment/testing/security-testing-strategy.md) — الأدوار السلفية · [rbac-matrix.md](rbac-matrix.md) — D-111705 · قرار ADR-111701.

## معايير القبول

AC-02 (تحديد أنواع الهويات) وAC-03 (توثيق IAM Architecture) — الفئتان والمرشحون بالحرفية والجسد المؤجل.

## المراجع

- [../engineering/devops/secrets-management-specification.md](../engineering/devops/secrets-management-specification.md) — سلف DevOps · [authentication-specification.md](authentication-specification.md) — D-111703 · قرار ADR-111701.
