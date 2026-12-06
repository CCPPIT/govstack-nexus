# ADR-11212: مدير اعتماديات Python (Python Dependency Manager)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11212 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## السياق (Context)

§6.1 المرشحون الخمسة (pip · venv · Poetry · uv · pip-tools) والحرفية: **"لا يتم اعتماد أداة نهائية قبل تقييم توافقها مع Python Runtime وDjango وWindows Workflow"** — و§6.2 المعايير التسعة (ثلاثة Critical: Reproducible · Resolution · Django Compatibility) — والجسد: pip + venv المنفذان (سلسلة BE virtualenv) + pyproject وحدها بلا lockfile — و§26: تثبيت Python Dependency Manager محظور.

## بيان المشكلة (Problem)

أي أداة إدارة اعتماديات Python تُعتمد ومتى؟

## محددات القرار (Decision Drivers)

الحرفية (التقييم قبل الاعتماد) · المعايير الثلاثة الحرجة · الجسد القائم (pip+venv يعمل) · Windows Workflow (سلسلة 11.1.1) · §26.

## البدائل (Options)

1. **uv فوراً (الأسرع)** — مرفوض: §26 (التثبيت محظور) + "لا يتم اعتماد أداة نهائية قبل التقييم" + Windows Workflow غير مقيَّم فعلياً.
2. **Poetry فوراً** — مرفوض: التقييم الفعلي معلق بالبوابة — والمزج مع pip بلا مبرر يخالف §6.3.
3. **البقاء بلا أداة locking للأبد** — مرفوض: Reproducible Installation **Critical** — فجوة §8.1 تحال بقرار.

## القرار المقترح (Proposed Decision)

الإبقاء على **pip + venv** أساساً فعلياً معتمداً (يخدم التطوير والCI) — واعتماد أداة locking (من Poetry/uv/pip-tools بعد تقييم فعلي بالمعايير التسعة — وWindows Workflow منها) بقرار معتمد مستقل بعد البوابة — مع قاعدة §6.3: أسلوب locking واحد لا مزج — التفصيل: [DEP-004](../engineering/development-environment/dependencies/package-manager-evaluation.md).

## العواقب (Consequences)

إيجابية: لا هجرة قسرية — التقييم يسبق الاعتماد. سلبية: بلا Python Lockfile مؤقتاً — الفجوة بقرارها ADR-11214.

## المخاطر (Risks)

Inconsistent Environments (High — §25) — Reproducible Installation يعالج بقرار ADR-11214.

## الأثر الأمني (Security Impact)

أي أداة تُفحص Supply Chain قبل الاعتماد (§9.1).

## الأثر التشغيلي (Operational Impact)

venv القائم والسكربتات تعمل — الانتقال بقرار مدروس.

## الأثر على الاختبار (Testing Impact)

pytest/pytest-django القائمة — الترقية بقرار DEP-012.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [DEP-004](../engineering/development-environment/dependencies/package-manager-evaluation.md).
