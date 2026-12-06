# مواصفة أمان وجودة الـ Workspace (Workspace Security Standards)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة أمان وجودة الـ Workspace — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.3-DOC-10 |
| **الخرج المرتبط** | WS-010 — Workspace Security Standards |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.3 — هندسة الـ Workspace |

## الغرض

تحويل معايير الأمان والجودة على مستوى الـ Workspace (§13) إلى مصفوفة حالة قابلة للفحص: ما هو منفذ فعلياً وما ينتظر، دون ادعاءات غير مدعومة.

## النطاق

- **يشمل:** أمان أعضاء JS/TS Workspace وحدودهم وصلاحياتهم.
- **لا يشمل:** أمان المستودع العام (REP-009) وأمان التطبيق (docs/security).

## التفاصيل التقنية

### 1) مصفوفة معايير الـ Workspace التسعة (§13)

| المعيار | الحالة | آلية الفحص/الدليل |
|---|---|---|
| مراجعة Dependencies | ✅ سياسة REP-006 + سجلات اعتماد (Prettier/vitest) | مراجعة PR + dependency-policy |
| استخدام Lockfiles | ✅ pnpm-lock.yaml يلتزم | install عبر القفل في CI |
| فحص Vulnerabilities | ⏳ جزئي (مراجعة يدوية) — آلي مؤجل D-06 المتبقي | pip-audit/npm audit عند الاعتماد |
| منع Circular Dependencies | ✅ **آلي** — validate-workspace-boundaries.py | بوابة CI مستقلة |
| منع Secrets داخل الحزم | ✅ فحص شامل للمستودع (validate-phase-10.2 §8) + لا Secrets في أي package.json | فحص أنماط آلي |
| تحديد Public APIs | ✅ قواعد WS-004 + فحص الاستيراد العميق آلياً | validate-workspace-boundaries.py |
| الالتزام بحدود Workspace | ✅ فحص اتجاه الاعتماد آلياً (packages لا تعتمد apps) | validate-workspace-boundaries.py |
| مراجعة Package Permissions | ✅ حزم خاصة (private:true) بلا نشر خارجي | package.json لكل حزمة |
| منع استيراد الملفات الداخلية غير المعلنة | ✅ فحص أنماط `@nexus/x/src/` آلياً | validate-workspace-boundaries.py |

### 2) قواعد إضافية ملزمة لأعضاء الـ Workspace

1. كل حزمة `private: true` — لا نشر إلى npmRegistry العام (حزم داخلية).
2. لا سكربتات postinstall في الحزم (منع تنفيذ عشوائي عند التثبيت).
3. الاعتماديات تُعلن في الحزمة المستهلكة حصراً — لا تسريب عبر الاعتماد العابر.
4. أي إضافة devDependency مشتركة تذهب للجذر بعد سجل اعتماد (نمط Prettier/vitest).

## الاعتماديات

- [dependency-boundaries.md](dependency-boundaries.md) · [../repository/security-standards.md](../repository/security-standards.md) (REP-009).
- [../repository/dependency-policy.md](../repository/dependency-policy.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| AC-10 | المصفوفة التساعية بحالة ودليل لكل معيار + القواعد الإضافية |

## المراجع

1. خطة MVB-PH10.3 (§13).
2. [../../validation/phase-10.3-validation-report.md](../../validation/phase-10.3-validation-report.md).
