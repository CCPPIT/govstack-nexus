# ADR-1372: الفحص والتنسيق (Linting and Formatting)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1372 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Proposed** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§4: Ruff للفحص والتنسيق — **والقائم حي كامل**: ruff>=0.8,<1 (check + format) بتكوين pyproject (line-length=160 "للتعليقات العربية الإلزامية" · py312 · استبعاد migrations · select [E,F,I,N,W] · تجاوزات settings) + pre-commit v0.8.4 (خطافان) + CI (ruff check + ruff format --check) + Makefile + dev-commands.ps1 — و§21: Proposed.

## بيان المشكلة (Problem)

أي تكوين جودة يُعتمد رسمياً وكيف يبقى موحداً عبر الخطاف وCI والمحلي؟

## محددات القرار (Decision Drivers)

القائم الحي الثلاثي القنوات · §25 (لا تثبيت) · line-length=160 الفريد (تعليق عربي لكل سطر — قيد مستودع) · تجاوزات settings لنمط Django.

## البدائل (Alternatives)

1. **Black + isort + flake8** — مرفوض: استبدال قائم حي — Ruff موحد أدنى وأسرع.
2. **تغيير line-length=88 قياسي** — مرفوض: يكسر التعليق العربي الإلزامي لكل سطر (قيد مستودع).
3. **قواعد أشد (C للتعقيد) الآن** — مرفوض جزئياً: التشديد التدريجي بقرار عند الحاجة.

## القرار المقترح (Proposed Decision)

اعتماد **Ruff (check + format) بالتكوين القائم رسمياً** — القنوات الثلاث (pre-commit · CI · Makefile/ps1) موحدة — التجاوزات الموثقة (settings · migrations) حصرية — أي قواعد جديدة بقرار — التفصيل: [BE-015](../engineering/development-environment/backend/code-quality-specification.md).

## العواقب (Consequences)

إيجابية: قرار مؤسس بحي ثلاثي القنوات — صفر خلاف تنسيق. سلبية: بلا نواقص جوهرية — التشديد بقرار لاحق.

## المخاطر (Risks)

Slow Build (Medium — §23 الواجهة) — ruff سرعة معروفة + cache.

## الأثر الأمني (Security Impact)

الفحص يسقط الأنماط الخطرة مبكراً (مكمل BE-016).

## الأثر التشغيلي (Operational Impact)

بوابة lint خضراء حياً — أمر واحد موحد بكل القنوات.

## الأثر على الاختبار (Testing Impact)

22 اختباراً بأسلوب موحد — صفر نزاعات تنسيق.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-015](../engineering/development-environment/backend/code-quality-specification.md).
