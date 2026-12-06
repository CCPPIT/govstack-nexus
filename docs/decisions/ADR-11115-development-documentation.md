# ADR-11115: توثيق التطوير (Development Documentation)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11115 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 |

## السياق (Context)

§16 يجعل docs/engineering/development-environment وdocs/engineering/devops جزء الهيكل المستهدف — والقائم: README + CONTRIBUTING + docs/engineering/{devops,development-environment} + docs/decisions + governance/policies/engineering-standards.md — والحوكمة التوثيقية بDEA-001.

## بيان المشكلة (Problem)

أين يسكن توثيق البيئة وكيف يبقى مصدراً حياً لا أرشيفاً متحجراً؟

## محددات القرار (Decision Drivers)

Configuration as Code (§2) · التوثيق داخل المستودع حصراً · عرف المستودع (سجلان متكاملان) · عرف DEV-DEL-018 (هيكل مستهدف ليس أمراً بإنشاء).

## البدائل (Alternatives)

1. **ويكي خارجي (Confluence/Notion)** — مرفوض: خارج المستودع — يخالف Configuration as Code ويقطع النسخة عن الحقيقة.
2. **توثيق متفرق بأدلة عشوائية** — مرفوض: يهدم قابلية الاكتشاف والمراجعة.
3. **إنشاء كل أدلة التوثيق المستقبلية الآن** — مرفوض: عرف "ليس أمراً بإنشاء" — تنشأ بأدوارها عند الحاجة المعتمدة.

## القرار المقترح (Proposed Decision)

حوكمة ثلاثية الطبقات: **README** (الأوامر الحية) · **docs/engineering/** (المواصفات — development-environment للمعمارية · devops للتشغيل) · **docs/decisions/** (القرارات بسلسلة ADR-11101..11115) — وأداة أو إعداد بلا توثيق في الطبقات الثلاث ليس جزءاً من البيئة — وكل تحديث توثيقي يمر بحوكمة المراجعة — التفصيل: [DEA-001](../engineering/development-environment/development-environment-architecture.md).

## العواقب (Consequences)

إيجابية: مصدر حقيقة واحد قابل للمراجعة في PRs. سلبية: انضباط تحديث إلزامي — تفرضه بوابات الجودة.

## المخاطر (Risks)

انفصال التوثيق عن الواقع بعد تغييرات مستقبلية — قاعدة "المصادر الحية أولاً" تربطهما.

## الأثر الأمني (Security Impact)

التوثيق نفسه بلا أسرار — والفحص النظائي آلي بالمحققين.

## الأثر التشغيلي (Operational Impact)

كل سؤال تشغيلي له موضع توثيق معروف مسبقاً.

## الأثر على الاختبار (Testing Impact)

محقق المرحلة يتحقق من الوثائق ذاتها (وجود · أقسام · اتساق) — التوثيق جزء الاختبار.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [DEA-001](../engineering/development-environment/development-environment-architecture.md).
