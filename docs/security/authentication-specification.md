# مواصفات المصادقة — Authentication Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفات المصادقة (D-111703 — §6) |
| **معرف الوثيقة** | MVB-PH11.1.17-D-111703 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## الغرض

توثيق التحقق من الهوية (§6) — بجرد فعلي دقيق.

## النطاق

الطرق الثمانية · المتطلبات الثمانية · الجسد الحي.

## التفاصيل التقنية

### 1) طرق المصادقة (§6.1 — الثمانية)

| Method | Description | Security Consideration |
|---|---|---|
| Password | كلمة مرور | تخزين آمن وتطبيق سياسات قوية |
| MFA | مصادقة متعددة العوامل | **مطلوبة للحسابات الحساسة** |
| Passkeys | مفاتيح مرور | خيار قوي مقاوم للتصيد |
| TOTP | رموز زمنية | بديل أو عامل إضافي |
| SSO | دخول موحد | إدارة مركزية للهوية |
| OAuth 2.0 | تفويض الوصول | **ليس بروتوكول مصادقة بحد ذاته** |
| OpenID Connect | طبقة هوية فوق OAuth 2.0 | مناسب لتسجيل الدخول الموحد |
| Workload Identity | هوية الخدمات | مصادقة الخدمات دون أسرار ثابتة عند الإمكان |

### 2) المتطلبات (§6.2 — الثمانية)

**"MFA للحسابات الإدارية والحساسة"** · حماية جلسات المستخدمين · انتهاء الجلسات وفق سياسات المخاطر · حماية من Credential Stuffing · Rate Limiting لمحاولات الدخول · تسجيل أحداث المصادقة · **"منع تخزين كلمات المرور بصيغ قابلة للاسترجاع"** · توفير إجراءات آمنة لاستعادة الحساب.

### 3) الجسد الحي (الجرد الدقيق)

AUTH_PASSWORD_VALIDATORS مفعّلة فعلاً بconfig/settings/base.py (مدققات قوة كلمة المرور الرسمية في Django — §75 الحي) — **وJWT مؤجل موثقاً**: DEFAULT_AUTHENTICATION_CLASSES بتعليق حي صريح ("يضاف JWT في مرحلة المصادقة الفعلية" — base.py:107 — الجرد الآلي) — وpassword_hashing.py وpassword_policy.py وdjango_password_hasher.py حية بالوحدة (عزل Domain — Clean Architecture سلفاً) — وRate Limiting بمتطلبات الأمن السلفية (SEC سلاسل) — والفصل الحرفي (OAuth تفويض لا مصادقة) اتساقاً مع سلاسل RBAC السلفية (لا flip).

## الاعتماديات

[iam-architecture.md](iam-architecture.md) — D-111702 · [../engineering/development-environment/testing/security-testing-strategy.md](../engineering/development-environment/testing/security-testing-strategy.md) — اختبار المصادقة سلفاً · قرار ADR-111702 وADR-111703.

## معايير القبول

AC-04 (توثيق Authentication Requirements) — الثمانية والثمانية بالجرد الدقيق.

## المراجع

- [../../apps/backend/config/settings/base.py](../../apps/backend/config/settings/base.py) — الحي (JWT مؤجل موثقاً) · [../../apps/backend/modules/identity_access/domain/services/password_policy.py](../../apps/backend/modules/identity_access/domain/services/password_policy.py) — الحي · قرارا ADR-111702 وADR-111703.
