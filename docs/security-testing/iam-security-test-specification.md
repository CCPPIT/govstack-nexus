# مواصفات اختبار أمن الهوية والتفويض — IAM Security Test Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | اختبار IAM (D-111812 — §16) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111812 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق اختبار صحة تطبيق IAM "وليس مجرد وجوده" (§16) — بجرد فعلي.

## النطاق

حالات المصادقة الحادية عشرية · التفويض الثمانية · المثال الرسمي.

## التفاصيل التقنية

### 1) حالات المصادقة (§16 — الحادية عشرية)

Valid Login · Invalid Credentials · Account Lockout or Throttling · MFA Enforcement · Session Expiration · Session Revocation · Token Expiration · Token Signature Validation · Password Reset Security · SSO Configuration · Identity Provider Failure — **والجسد الحي**: password_hashing/policy حيتان (نمط Valid/Invalid وPassword Reset — المدققات الحية) وJWT مؤجل (نمطاً Token Expiration — بالتفعيل) وIdP غير موصول (Failure نمطاً — بالقرار) — وصفر SSO/MFA فعلي (سلف 11.1.17 المجمد).

### 2) حالات التفويض (§16 — الثمانية) والمثال الرسمي

Role Enforcement · Object-Level Authorization · Function-Level Authorization · Tenant Isolation · Privilege Escalation Prevention · Unauthorized Administrative Actions · Policy Evaluation · Permission Revocation — **والمثال المعلن حرفياً**: Scenario: A Provider attempts to access another Provider's product → Expected Result: Access denied → Security Evidence: HTTP authorization failure · No unauthorized data returned · Audit event recorded · No information leakage through error messages — **متسق حرفياً مع سلاسل السلف (D-111209: "لا يكفي اختبار أن المستخدم يرى الواجهة المناسبة؛ يجب اختبار رفض الطلب غير المصرح به من Backend نفسه" — و"اختبار رفض الطلب غير المصرح به" نمطاً — لا flip — التطابق الموضوعي) وST-001 وEvidence الحقيقي (Audit — D-111718)**.

### 3) الجسد

identity_access الوحدة الحية (DDD) هدف الاختبارات — وصفر Test Suites أمنية جديدة (tests/security غير منشأة — §30 تصوري و§36 "تعديل ملفات CI/CD" — فحص آلي) — والاختبارات الحية 22 نمطاً (Unit Security Tests — سلاسل RBAC والرفض).

## الاعتماديات

[../security/authorization-specification.md](../security/authorization-specification.md) — D-111704 سلفاً · [../engineering/development-environment/testing/security-testing-strategy.md](../engineering/development-environment/testing/security-testing-strategy.md) — D-111209 · قرار ADR-111810.

## معايير القبول

AC-13 (توثيق IAM Security Tests) — الحادية عشرية والثمانية والمثال بالحرفية والاتساق.

## المراجع

- [../../apps/backend/modules/identity_access/](../../apps/backend/modules/identity_access/) — الحي · [database-security-test-specification.md](database-security-test-specification.md) — D-111813 · قرار ADR-111810.
