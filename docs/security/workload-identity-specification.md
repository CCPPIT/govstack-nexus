# مواصفات هويات الخدمات — Workload Identity Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | هويات الخدمات (D-111708 — §9) |
| **معرف الوثيقة** | MVB-PH11.1.17-D-111708 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## الغرض

توثيق تأمين الاتصالات بين مكونات النظام (§9) — والحرفية الحاكمة: **"يجب تفضيل الهويات قصيرة العمر والابتعاد عن Static Credentials طويلة العمر عندما تتوفر آلية أكثر أماناً"** — بجرد فعلي.

## النطاق

سلسلة الهويات · الخيارات الخمسة · المتطلبات السبعة.

## التفاصيل التقنية

### 1) سلسلة هويات الأعباء (§9.1) والخيارات (§9.2 — الخمسة)

Web Application → Backend API Identity → Worker Identity → External Integration Identity — والخيارات: OAuth 2.0 Client Credentials · Short-lived Access Tokens · Mutual TLS (mTLS) · Cloud Workload Identity · SPIFFE/SPIRE (عند الحاجة إلى بنية هوية موزعة متقدمة) — **والحرفية فوقها: "يجب تفضيل الهويات قصيرة العمر والابتعاد عن Static Credentials طويلة العمر عندما تتوفر آلية أكثر أماناً"** — متسقة حرفياً مع حرفية CI/CD السلفية (§17.2 — Workload Federation بدلاً من Cloud Credentials الثابتة — D-111717 — لا flip).

### 2) متطلبات الخدمة-إلى-الخدمة (§9.3 — السبعة)

تعريف هوية مستقلة للخدمة · تحديد الخدمات المسموح لها بالاتصال · التحقق من هوية الطرف الآخر · حماية الاتصالات أثناء النقل · تدوير بيانات الاعتماد عند الحاجة · تسجيل الاتصالات الحساسة · **"منع استخدام حسابات مشتركة غير قابلة للتتبع"** — متسقة حرفياً مع حرفية §5.1 (لا مشاركة حساب — D-111702 — التتبع قيد التوصيل).

### 3) الجسد الحي (الجرد الدقيق)

الخدمات الخمس بأسماء حاويات ثابتة فعلاً (nexus-backend · nexus-celery · nexus-web — سلف CON المجمدة) نمط هويات معرفة بلا مصادقة متبادلة (dev محلي) — و**صفر Workload Identity فعلية** (لا SPIFFE ولا Cloud Identity — §27: "ربط Identity Provider" و"إنشاء OAuth Clients" خارج النطاق) — ووحدة identity_access الحية (بلا JWT مؤقتاً — الجرد المثبت — D-111703) نمط المستقبل المحلي.

## الاعتماديات

[iam-architecture.md](iam-architecture.md) — فئات الهويات الآلية · [secrets-management-specification.md](secrets-management-specification.md) — D-111709 · قرار ADR-111707 وADR-111708.

## معايير القبول

AC-09 (تحديد Workload Identity Strategy) وAC-10 (توثيق Service-to-Service Security) — السلسلة والخمسة والسبعة بالحرفية.

## المراجع

- [../../infrastructure/docker/docker-compose.yml](../../infrastructure/docker/docker-compose.yml) — الحي · [authentication-specification.md](authentication-specification.md) — Workload Identity طريقة §6.1 · قرارا ADR-111707 وADR-111708.
