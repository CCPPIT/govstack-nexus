# مواصفة Ports & Adapters (Ports & Adapters Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة Ports & Adapters |
| **معرف الوثيقة** | MVB-PH10.7.12-EA-002 |
| **الإصدار / الحالة** | v1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق الهندسة — GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.7.12 |

## الغرض

توثيق النمط المعماري **Ports & Adapters** — عزل منطق التطبيق عن التقنيات الخارجية — بالمفهوم والبنية المقترحة والتدفق والقواعد السبع (§3).

## النطاق

النمط وحدوده — لا تنفيذ Ports أو Adapters (§28/D-38) — والجذر: DOC-12 (نمط Port/Adapter معلن منذ 10.7.1).

## التفاصيل التقنية

### 1) المفهوم والبنية المقترحة (§3.1/§3.2 حرفياً)

**Port** يعرّف العقد المطلوب من التطبيق · **Adapter** ينفذ ذلك العقد لتقنية/مزود خارجي بعينه · **طبقة التطبيق تعتمد على الـPort لا على المزود الخارجي** (حرفياً §3.1) — البنية المقترحة: `APPLICATION/DOMAIN → INTERNAL PORT → ADAPTER INTERFACE → (Provider A | Provider B | Provider C) → External Services` — والمثال المرجعي: حالة استخدام تخزين مستندات تعتمد **عقد تخزين داخلي** — لا تعتمد مباشرة AWS SDK أو Azure SDK أو أي مكتبة خاصة-بمزود (حرفياً §3.2).

### 2) التدفق التكاملي (§4.2 حرفياً)

`API Request → Application Use Case → Internal Port → Adapter Resolver/Configuration → Selected Provider Adapter → External API/Infrastructure → Provider Response → Response Translation → Application Result` — **تفاصيل المزود الخارجي لا تتجاوز الحد الداخلي إلا إذا طلبتها عقد موثق صراحة** (حرفياً §4.2).

### 3) القواعد المعمارية السبع (§3.3 حرفياً)

1. **المجال لا يستورد SDKs خارجية** إطلاقاً.
2. **التطبيق لا يعتمد تنفيذات خاصة-بالمزود**.
3. **محولات المزودين في البنية أو وحدات تكامل مخصصة**.
4. **الاستجابات الخارجية تترجم إلى عقود تطبيق داخلية**.
5. **أخطاء خاصة-بالمزود تترجم فئات أخطاء داخلية مستقرة**.
6. **اختيار المحول صريح ومحكوم**.
7. **لا مزود خارجي يصبح اعتمادية إلزامية بصمت**.

## الاعتماديات

- [../infrastructure/external-adapter-architecture.md](../infrastructure/external-adapter-architecture.md) — DOC-12.
- [EA-003](adapter-placement-specification.md) · [EA-004](internal-port-contract-specification.md) · [EA-013](error-translation-specification.md).
- [ADR-10712-002](../../decisions/ADR-10712-002-ports-adapters-strategy.md).

## معايير القبول

- AC-02: حدود Ports & Adapters معرفة (المفهوم + التدفق + القواعد السبع).
- AC-03: استقلالية المجال عن SDKs المزودين محفوظة (فحص آلي — صفر SDKs في domain/).

## المراجع

1. مواصفة المرحلة 10.7.12 (§3، §4.2).
2. [ADR-10712-002](../../decisions/ADR-10712-002-ports-adapters-strategy.md).
