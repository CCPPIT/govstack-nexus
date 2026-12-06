# Governance KPI Catalog — فهرس مؤشرات الحوكمة

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | فهرس المؤشرات (D-112219 — §20) |
| **معرف الوثيقة** | MVB-PH11.1.22-D-112219 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.22 — ضمن 11.1 |

## الغرض

توثيق مؤشرات الحوكمة العشرية — بجرد فعلي — **"يجب تحديد تعريفات القياس ومصادر البيانات قبل اعتماد الأهداف الرقمية"** (§20 حرفياً).

## النطاق

المؤشرات ×10 · قاعدة القياس · الجسد.

## التفاصيل التقنية

### 1) المؤشرات (§20 — العشرية)

| KPI | Purpose |
|---|---|
| Policy Compliance Rate | نسبة الالتزام |
| Critical Violation Count | عدد المخالفات الحرجة |
| Drift Detection Coverage | تغطية اكتشاف الانحراف |
| Mean Time to Detect Drift | سرعة اكتشاف الانحراف |
| Mean Time to Remediate | سرعة المعالجة |
| Unapproved Change Rate | نسبة التغييرات غير المعتمدة |
| Exception Expiration Rate | متابعة انتهاء الاستثناءات |
| Evidence Coverage | تغطية أدلة الالتزام |
| Policy Test Coverage | تغطية اختبارات السياسات |
| IaC Validation Success Rate | نجاح التحقق من IaC |

### 2) قاعدة القياس

التعريفات ومصادر البيانات قبل الأهداف الرقمية حرفياً — اتساقاً مع "يجب توحيد تعريف المقام والفترة الزمنية حتى تكون المؤشرات قابلة للمقارنة" السلفي (D-112117 finops — لا flip) و"لا يجوز تصنيف عنصر على أنه COMPLIANT دون وجود نتيجة تحقق وأدلة كافية" (D-112208 — لا flip).

### 3) الجسد الفعلي

**صفر قياس فعلي** (لا بيانات حوكمة — فحص آلي — §29 يحظر) — والفهرس جاهز عند Gate 5 وGate 9.

## الاعتماديات

[governance-reporting-specification.md](governance-reporting-specification.md) — D-112218 · [policy-testing-strategy.md](policy-testing-strategy.md) — D-112216 · [compliance-evidence-specification.md](compliance-evidence-specification.md) — D-112217.

## معايير القبول

AC-21 (تحديد Governance KPIs — العشرة وقاعدة القياس الحرفية).

## المراجع

- [infrastructure-governance-architecture.md](infrastructure-governance-architecture.md) — D-112201 · [governance-validation-report.md](governance-validation-report.md) — D-112225 · قرار ADR-112219.
