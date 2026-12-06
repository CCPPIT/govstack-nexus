# كشف انحراف التكوين — Configuration Drift Detection

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | كشف الانحراف (CFG-013 — الخرج CFG-D13 · §17) |
| **معرف الوثيقة** | MVB-PH11.1.9-CFG-013 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## الغرض

توثيق آلية كشف الاختلاف بين الإعدادات المعتمدة والفعلية (§17) — الأمثلة الخمسة والآليات الخمس — بمحاذاة معيار التوثيق القائم.

## النطاق

الأمثلة الخمسة · الآليات الخمس · الجسد.

## التفاصيل التقنية

### 1) أمثلة الانحراف (§17 — الخمسة الحرفية)

اختلاف إعدادات Staging عن المرجع المعتمد (مع مراعاة فجوة staging.py — CFG-002/004) · تغيير Database Endpoint دون تسجيل · استخدام Debug في بيئة غير تطويرية (**محكوم فعلاً** — DEBUG=False بtesting وproduction حرفياً) · وجود متغير غير موثق (معيار التوثيق يجعل السجل المرجع) · استخدام إصدار غير معتمد من إعدادات الخدمة.

### 2) آليات الكشف (§17 — الخمس الحرفية)

Configuration Validation (القواعد العشر — CFG-008) · CI Checks (ci.yml القائم نمطاً — امتداد بقرار CI معتمد) · Infrastructure as Code (compose المعلن نمطاً) · Configuration Audit (السجل المركزي + ADRs — مسار التدقيق القائم) · Deployment Policy Checks (بوابات النشر المستقبلية) — والتنفيذ الآلي "مستقبلاً" حرفياً (§17) — بقرارات معتمدة.

### 3) الاستراتيجية المستهدفة

المرجع المعتمد = السجل (CFG-005/014) + settings الملتزمة + القالب — وأي انحراف عنه يكشف بالآليات الخمس — والمثال الثالث (Debug خارج التطوير) محكوم فعلاً بالجسد — والبقية بقرارات الأتمتة — وConfiguration Drift (High — §23) Automated Auditing يعالج.

## الاعتماديات

[configuration-validation-rules.md](configuration-validation-rules.md) — CFG-008 · [configuration-change-management.md](configuration-change-management.md) — CFG-012 · [ci-integration-proposal.md](../containers/ci-integration-proposal.md) — CON-014 · قرار ADR-11209.

## معايير القبول

AC-15 (تحديد Drift Detection Strategy) — الخمسة والخمس بالحرفية.

## المراجع

- [configuration-readiness-report.md](configuration-readiness-report.md) — Configuration Drift (High) · [../backend/configuration-specification.md](../backend/configuration-specification.md) — BE-009.
