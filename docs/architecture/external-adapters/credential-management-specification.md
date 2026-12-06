# مواصفة إدارة المصادقة والاعتماديات (Credential Management Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة إدارة المصادقة والاعتماديات |
| **معرف الوثيقة** | MVB-PH10.7.12-EA-012 |
| **الإصدار / الحالة** | v1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق الهندسة — GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.7.12 |

## الغرض

توثيق **المصادقة وإدارة الاعتماديات** — الطرق المحتملة ومتطلبات الأمن العشرة ودورة حياة الاعتماد (§13).

## النطاق

تصميم الإدارة — **لا بيانات اعتماد خارجية تُحصل أو تُخزن** (§28 حرفياً) — **مزود إدارة الأسرار الفعلي لم يقرر بعد** (حرفياً §13) — والاتساق: نمط الأسرار من البيئة المعتمد (SECRET_KEY من البيئة دائماً).

## التفاصيل التقنية

### 1) الطرق المحتملة (§13 حرفياً)

API Keys · OAuth 2.0 · OpenID Connect · Mutual TLS · Signed Requests · Client Certificates · Service Accounts — **الطريقة الملائمة تعتمد المزود ومتطلبات أمن التكامل**.

### 2) متطلبات الأمن العشرة (§13 حرفياً)

1. **لا تدمج بيانات اعتماد أبداً** (Never hardcode credentials).
2. **لا أسرار في مصدر الكود** (Never commit secrets to source control).
3. **تخزين الأسرار بآلية إدارة أسرار معتمدة**.
4. **وصول بأقل امتياز** (Least-privilege).
5. **تعريف تدوير الاعتماديات** (Rotation).
6. **تقييد رؤية الاعتماديات**.
7. **حماية الرموز في الذاكرة والسجلات** (اتساق EA-017 — Never log tokens).
8. **التحقق من جمهور ونطاق الرمز حيث ينطبق** (Audience/Scope).
9. **TLS للتواصل الخارجي**.
10. **تعريف إجراءات الإبطال والاستجابة للحوادث** (Revocation/Incident).

### 3) دورة حياة الاعتماد (§13 حرفياً)

`Credential Provisioning → Secure Storage → Runtime Retrieval → Authenticated Request → Rotation/Revocation → Audit & Monitoring` — **ومزود إدارة الأسرار الفعلي لم يقرر بعد** (حرفياً — قراره المستقبلي بقرار ADR وبوابة بنية — D-38) — حماية مفاتيح Idempotency وربطها بالفاعل اتساقاً مع §21 من 10.7.11.

## الاعتماديات

- [../orm/orm-security-standard.md](../orm/orm-security-standard.md) — معايير الأمن القائمة.
- [EA-017](observability-specification.md) · [EA-019](integration-security-assessment.md) · [EA-020](provider-lifecycle-specification.md).
- [ADR-10712-012](../../decisions/ADR-10712-012-credential-management.md).

## معايير القبول

- AC-13: متطلبات إدارة الاعتماديات موثقة (الطرق السبع + العشرة + دورة الحياة + الحرفية: مزود الأسرار لم يقرر).

## المراجع

1. مواصفة المرحلة 10.7.12 (§13).
2. [ADR-10712-012](../../decisions/ADR-10712-012-credential-management.md).
