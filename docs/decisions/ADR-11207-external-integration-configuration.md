# ADR-11207: تكوين التكاملات الخارجية (External Integration Configuration)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11207 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## السياق (Context)

§15 الخدمات السبع وحقول التسعة والحرفية: **"يجب عدم وضع جميع التكاملات في إعدادات عامة واحدة دون فصل واضح"** — والجسد: integrations/ (27 ملفاً توثيقياً بلا اعتماديات) + مجموعات القالب المنفصلة (EXTERNAL · AI) + EXTERNAL_API_TIMEOUT_SECONDS=30 القائم + مفاتيح فارغة (= غير مفعّل حرفياً) — وExternal API Misconfiguration (High) — و§24: إعداد External API Credentials محظور.

## بيان المشكلة (Problem)

كيف تُعد تكاملات مستقبلية بفصل واضح وحقول جامعة؟

## محددات القرار (Decision Drivers)

الحرفية (الفصل الواضح) · الحقول التسعة · الجسد التكاملي القائم · High الحرفي · §24.

## البدائل (Options)

1. **إعدادات عامة واحدة للتكاملات** — مرفوض: الحرفية صريحة بالمنع.
2. **إعداد أسرار المزودين الآن** — مرفوض: §24 + بلا مزود معتمد — مفاتيح فارغة نمطاً.
3. **بلا حقول موحدة** — مرفوض: التسعة معيار التصميم — العشوائية تعارض.

## القرار المقترح (Proposed Decision)

نمذجة **التكامل-المفصل**: كل مزود جديد (من السبعة) بقرار اعتماد مستقل يحدد الحقول التسعة (Provider ID · Environment · Base URL · Auth Method · Credentials Reference · Timeout · Retry · Enabled · Health Check) — ومجموعة env مستقلة + دليل integrations خاص به — والحقن عبر CFG-006 — والفصل حرفياً — التفصيل: [CFG-011](../engineering/development-environment/configuration/external-integration-configuration.md).

## العواقب (Consequences)

إيجابية: مسار تكامل موحد مفصل — بلا إعدادات مختلطة. سلبية: بلا مزود فعلي — مفاتيح القالب فارغة نمطاً.

## المخاطر (Risks)

External API Misconfiguration (High — §23) — Integration Validation تعالج.

## الأثر الأمني (Security Impact)

Credentials Reference لا قيمة مباشرة — الأسرار بقرار CFG-006.

## الأثر التشغيلي (Operational Impact)

EXTERNAL_API_TIMEOUT القائم نمط الحقول — الامتداد بقرار.

## الأثر على الاختبار (Testing Impact)

Mock/Sandbox وفق مصفوفة البيئات (CFG-015) — بلا مزود حقيقي.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [CFG-011](../engineering/development-environment/configuration/external-integration-configuration.md).
