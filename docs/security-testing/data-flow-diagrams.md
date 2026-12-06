# مخططات تدفق البيانات — Data Flow Diagrams

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مخططات التدفق (D-111805 — §8) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111805 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق حركة البيانات وحدود الثقة (§8) — والحرفية الحاكمة: **"يجب تحديد البيانات الحساسة التي تعبر كل حد ثقة، وكيفية المصادقة عليها وحمايتها"** — بجرد فعلي.

## النطاق

مسار التقديم · الحدود السبعة · الجسد.

## التفاصيل التقنية

### 1) مسار تقديم المزود (§8.1 — حرفياً)

Software Provider → Provider Portal → API Gateway → Authentication / Authorization → Submission Application Service → (PostgreSQL + Object Storage + Audit Service) → Reviewer Workflow — **والحدود السبعة** (§8.2): Internet→Web Application · Web→Backend · Backend→Database · Backend→Object Storage · Backend→External Provider · User Identity→Application · CI/CD→Deployment Infrastructure.

### 2) الحرفية والاتساق

**"يجب تحديد البيانات الحساسة التي تعبر كل حد ثقة، وكيفية المصادقة عليها وحمايتها"** — متسقة حرفياً مع سلاسل السلف (الحدود السبعة — §4.2 — D-111701 · جدول المسارات — §7.5 — D-111603 · المفاتيح والمصادقة — D-111708 — لا flip) — والAudit Service بنمط السجلات الأمنية (D-111718 — Correlation IDs — Repudiation الضابط).

### 3) الجسد الحي (الجرد الدقيق)

الملف مفهومياً — والنقاط الحية المقابلة: PostgreSQL وRedis بcompose (نمط Backend→Database — شبكة داخلية حية) وObject Storage غير موجود (سلف 11.1.16 — بقراره) وExternal Integrations غير موصولة (integrations/ سلفية بلا اتصالات) وCI→Deployment غير منفذ (لا نشر — §28 سلفاً) — والمخطط إطار التحليل عند التفعيل (Trust Boundary Analysis بالدورة — D-111802).

## الاعتماديات

[attack-surface-inventory.md](attack-surface-inventory.md) — D-111804 · [../security/infrastructure-security-architecture.md](../security/infrastructure-security-architecture.md) — الحدود §4.2 · قرار ADR-111801.

## معايير القبول

AC-06 (إعداد Data Flow Diagrams) — المسار والحدود السبعة بالحرفية.

## المراجع

- [stride-analysis.md](stride-analysis.md) — D-111803 · [../../infrastructure/docker/docker-compose.yml](../../infrastructure/docker/docker-compose.yml) — الحي · قرار ADR-111801.
