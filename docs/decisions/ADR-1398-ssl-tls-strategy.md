# ADR-1398: استراتيجية SSL/TLS (SSL/TLS Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1398 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## السياق (Context)

§17 الحرفية: **"يجب تقييم SSL/TLS وفق بيئة التشغيل، وعدم افتراض أن اتصال التطوير المحلي يحتاج نفس إعدادات الإنتاج"** — **والقائم**: بلا SSL محلياً (شبكة compose داخلية · اتصال المضيف localhost) + بلا متغير DB_SSLMODE/PGSSLMODE بالقوالب + Encryption in Transit إنتاجياً معلق بقرار نشر — و§25.

## بيان المشكلة (Problem)

أي سياسة SSL/TLS تُعتمد رسمياً عبر البيئات الثلاث؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (التدرج البيئي صريح) · القائم (بلا SSL محلي) · Credential Exposure (**Critical**) · §25 · بيئة النشر معلقة.

## البدائل (Alternatives)

1. **SSL إلزامي بكل البيئات** — مرفوض: يخالف الحرفية صراحة (تعمية زائفة محلياً).
2. **بلا SSL حتى الإنتاج** — مرفوض جزئياً: التقييم الإنتاجي إلزامي — بقرار نشره.
3. **certificates محلية الآن** — مرفوض: §25 + تعقيد بلا حاجة محلية.

## القرار المقترح (Proposed Decision)

استراتيجية **التدرج-البيئي**: التطوير المحلي بلا SSL (الوضع القائم — وفق الحرفية) · الإنتاج بEncryption in Transit إلزامي (sslmode=require فأعلى) بقرار بيئة النشر المعتمد — والمتغير المستقبلي (sslmode) يضاف للقوالب بقرار تكوين — التفصيل: [DBE-015](../engineering/development-environment/database/security-specification.md).

## العواقب (Consequences)

إيجابية: سياسة صريحة بلا تعمية — جاهزية إنتاجية معلنة. سلبية: التنفيذ الإنتاجي معلق برهان النشر.

## المخاطر (Risks)

Credential Exposure (**Critical**) — التشفير الإنتاجي جزء المعالجة.

## الأثر الأمني (Security Impact)

Encryption in Transit إنتاجياً إلزامي — اعتراض صفر بالتصميم.

## الأثر التشغيلي (Operational Impact)

بلا شهادات محلية — تشغيل بسيط حتى القرار.

## الأثر على الاختبار (Testing Impact)

:memory: بلا شبكة — صفر أثر.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [DBE-015](../engineering/development-environment/database/security-specification.md).
