# ADR-1374: متغيرات البيئة (Environment Variables)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1374 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Proposed** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§11/§12 — **والقائم منفذ فعلاً**: .env.example بـ**9 مجموعات** (APPLICATION · DJANGO · DATABASE · REDIS · SECURITY · STORAGE · EXTERNAL_APIS · AI_SERVICES · LOGGING) بقاعدة [مطلوب]/[اختياري] الإلزامية + python-dotenv>=1.0,<2 (التحميل) + os.environ.get بقيم افتراضية آمنة بالإعدادات + production يرفض غياب [مطلوب] — و§25: تعديل Windows Environment Variables محظور.

## بيان المشكلة (Problem)

أي استراتيجية متغيرات تُعتمد رسمياً وكيف تبقى القاعدة الإلزامية نافذة؟

## محددات القرار (Decision Drivers)

القائم الحي (9 مجموعات) · §25 · قواعد §12.2 الثماني · Insecure Configuration (Critical — §24).

## البدائل (Alternatives)

1. **Secret Manager الآن** — مرفوض: ببيئات مستضافة مستقبلاً (§12.2 قاعدة 6 حرفياً — "عند الحاجة").
2. **تفكيك .env.example لقوالب لكل تطبيق** — مرفوض: القالب الموحد (ROOT-008) حي وقاعدة المستودع.
3. **متغيرات Windows النظام** — مرفوض: §25 + القالب المحلي أوضح وأكثر reproducibility.

## القرار المقترح (Proposed Decision)

اعتماد الاستراتيجية القائمة رسمياً: **.env.example الموحد** مصدر الحقيقة للقيم التوضيحية + .env المحلي (تجاهل Git) + python-dotenv للتحميل + إلزامية [مطلوب] بالإنتاج — القواعد الثماني §12.2 معياراً — Secret Manager بقرار نشر لاحق — التفصيل: [BE-009](../engineering/development-environment/backend/configuration-specification.md) و[BE-010](../engineering/development-environment/backend/secrets-management-policy.md).

## العواقب (Consequences)

إيجابية: قرار مؤسس بحي متكامل — Critical مغطاة. سلبية: التدوير والصلاحيات معلقة بمراحل Security (حرفياً).

## المخاطر (Risks)

Insecure Configuration (**Critical** — §24) — الثماني تعالجها.

## الأثر الأمني (Security Impact)

"لا أسرار حقيقية هنا أبداً" + تجاهل .env + رفض الإنتاج الناقص — ثلاثية القائمة.

## الأثر التشغيلي (Operational Impact)

نسخ→تعديل→تشغيل — سير العمل موحد (BE-017).

## الأثر على الاختبار (Testing Impact)

اختبارات على إعدادات testing بلا اعتماد .env حقيقي — عزل.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-009](../engineering/development-environment/backend/configuration-specification.md).
