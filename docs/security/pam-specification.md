# مواصفات إدارة الصلاحيات الحساسة — PAM Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفات PAM (D-111707 — §8) |
| **معرف الوثيقة** | MVB-PH11.1.17-D-111707 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## الغرض

توثيق إدارة الحسابات والصلاحيات ذات التأثير المرتفع (§8) — بجرد فعلي.

## النطاق

الحسابات الستة · الضوابط الثمانية · الجسد.

## التفاصيل التقنية

### 1) الحسابات المحمية (§8 — الستة)

Infrastructure Administrator · Cloud Administrator · Database Administrator · Security Administrator · Production Deployment Administrator · IAM Administrator — **والجسد**: صفر حسابات إدارية فعلية (لا Cloud Account ولا IAM Users — §27 حرفياً: "إنشاء IAM Users أو Roles فعلية" و"تفعيل MFA على حسابات فعلية" خارج النطاق — فحص آلي).

### 2) ضوابط PAM (§8 — الثمانية)

1. **"فصل الحساب الإداري عن الحساب اليومي"** · 2. **"MFA إلزامي للعمليات الحساسة"** · 3. **"صلاحيات مؤقتة عند الإمكان"** · 4. **"مراجعة واعتماد العمليات الحرجة"** · 5. **"تسجيل جلسات الإدارة عند الحاجة"** · 6. **"مراقبة استخدام الصلاحيات المرتفعة"** · 7. **"إلغاء الصلاحيات عند انتهاء الحاجة"** · 8. **"تطبيق Break-glass Access بسياسات محكمة"** — **متسقة حرفياً مع سلاسل السلف (MFA للإدارية — §6.2 — D-111703 · Break-glass بالضوابط السبعة — §19.3 — D-111719 · "صلاحيات مؤقتة" = Least Privilege الزمني — §3.2 — لا flip)** — والضابط السابع اتساقاً مع Teardown Governance و"إلغاء الصلاحيات عند انتهاء الحاجة" السلفية.

## الاعتماديات

[iam-architecture.md](iam-architecture.md) — D-111702 · [incident-response-plan.md](incident-response-plan.md) — Break-glass · قرار ADR-111706.

## معايير القبول

AC-08 (تحديد PAM Requirements) — الستة والثمانية بالحرفية.

## المراجع

- [zero-trust-architecture.md](zero-trust-architecture.md) — D-111712 · [secrets-management-specification.md](secrets-management-specification.md) — D-111709 · قرار ADR-111706.
