# ADR-1364: إصدار Django (Django Version)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1364 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§4: Django "Backend Application Framework" — **والقائم**: Django>=5.1,<5.3 (تعليق pyproject الحرفي: "فرع LTS الحالي 5.2") + بيئة التحقق 5.2.20 + 22 اختباراً حياً + settings ×5 + middleware كاملة — و§21: Pending — و§25: تثبيت Django محظور.

## بيان المشكلة (Problem)

أي إصدار Django يُعتمد رسمياً وما سياسة ترقيته؟

## محددات القرار (Decision Drivers)

LTS 5.2 القائم · requires-python >=3.12 · توافق DRF>=3.15,<3.17 · §25 · Compatibility Audit (BE-019).

## البدائل (Alternatives)

1. **قفل ==5.2.x فوراً** — مرفوض جزئياً: النطاقات أسلوب المستودع — الحسم بالتدقيق.
2. **الترقية لأحدث فوراً** — مرفوض: §25 + مراجعة سياسة الترقية.
3. **Django 4.x** — مرفوض: خارج النطاق القائم وبتقادم.

## القرار المقترح (Proposed Decision)

فرع LTS 5.2 أساس الاعتماد (بالنطاق القائم >=5.1,<5.3) — الحسم الرقمي النهائي بتدقيق التوافق — أي ترقية كبرى بقرار مستقبلي بعد مراجعتها — التفصيل: [BE-005](../engineering/development-environment/backend/django-environment-specification.md).

## العواقب (Consequences)

إيجابية: قرار مؤسس بالجسد الحي (22 اختباراً). سلبية: القفل الرقمي معلق بالتدقيق.

## المخاطر (Risks)

Python Version Conflict (High) — Governance المشتركة تعالج.

## الأثر الأمني (Security Impact)

فرع LTS يلقي الترقيات الأمنية الدورية — سياسة الإنتاج.

## الأثر التشغيلي (Operational Impact)

manage.py والسيرفر والتكوينات القائمة بلا تغيير.

## الأثر على الاختبار (Testing Impact)

22 اختباراً + فاحص الطبقات حي — التوافق مثبت.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-005](../engineering/development-environment/backend/django-environment-specification.md).
