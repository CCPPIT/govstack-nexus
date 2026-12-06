# سياسة اعتماد النشر — Deployment Approval Policy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | اعتماد النشر (D-111511 — §15) |
| **معرف الوثيقة** | MVB-PH11.1.15-D-111511 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## الغرض

توثيق نموذج الاعتماد وحوكمة النشر (§15) — بالحرفية: **"الأدوار هنا مقترحة، ويجب مطابقتها مع الهيكل التنظيمي الفعلي"** — بجرد فعلي.

## النطاق

الأدوار السبعة · شروط الإنتاج التسعة · الإصدار الطارئ.

## التفاصيل التقنية

### 1) نموذج الاعتماد (§15.1 — الأدوار السبعة)

Developer (إعداد التغيير) · Code Reviewer · QA Engineer · Security Reviewer · Release Manager · Platform Engineer · Authorized Approver (اعتماد النشر حسب السياسة) — **والحرفية الحاكمة: "الأدوار هنا مقترحة، ويجب مطابقتها مع الهيكل التنظيمي الفعلي"** — متسقة مع أدوار RBAC الستة السلفية (D-111209 — المطابقة نمطاً) وصفر CODEOWNERS (فحص آلي).

### 2) شروط Production Deployment (§15.2 — التسعة)

1. نجاح CI. 2. اعتماد Pull Request. 3. نجاح الاختبارات الحرجة. 4. مراجعة Security Findings. 5. سلامة Artifact. 6. توافق Database Changes. 7. **"جاهزية Rollback أو Recovery"**. 8. اعتماد Release. 9. **"توفر خطة مراقبة ما بعد النشر"** — متسقة مع Continuous Delivery الحاكمة (موافقة بشرية قبل Production — §3.3 — D-111501) وقاعدة الترقية الخامسة (§11.3 — D-111507).

### 3) الإصدار الطارئ (§15.3 — الستة) والحرفية الحاكمة

تعريف حالة الطوارئ · الجهات المخولة · الحد الأدنى من الاختبارات · التوثيق اللاحق · مراجعة ما بعد الحادثة · Audit Trail — **والحرفية الحاكمة: "لا يجوز أن تتحول Emergency Release إلى مسار دائم لتجاوز الجودة"** — متسقة مع حرفية الاستثناء الموثق السلفية (§11.4 — D-111408) — و§28: Deployment Authorization خارج النطاق.

## الاعتماديات

[cicd-architecture.md](cicd-architecture.md) — Continuous Delivery الحاكمة · [environment-promotion-policy.md](environment-promotion-policy.md) — D-111507 · قرار ADR-111513.

## معايير القبول

AC-14 (توثيق Release Approval Model) — الأدوار السبعة والشروط التسعة والحرفيتان.

## المراجع

- [rollback-recovery-plan.md](rollback-recovery-plan.md) — جاهزية التراجع (الشرط 7) · [acceptance-report.md](acceptance-report.md) — §27 · قرار ADR-111513.
