# ADR-1399: عمليات قاعدة البيانات المحلية (Local Database Operations)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1399 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## السياق (Context)

§19/§20 التشغيل المحلي على Windows — **"الأوامر النهائية ستحدد بعد اعتماد طريقة استضافة PostgreSQL والأدوات والإصدارات"** حرفياً — **والقائم**: Makefile docker-up/down (compose -f infrastructure/docker/docker-compose.yml) + التدفق العشري (DBE-017) + dev-commands.ps1 (أوامر الجودة) + setup-dev.ps1 يرشد إلى compose في خاتمته + إعادة التشغيل التلقائية — و§25: لا سكربتات جديدة ولا خدمات Windows.

## بيان المشكلة (Problem)

أي نموذج عمليات محلية يُعتمد رسمياً وكيف يبقى PowerShell-أولاً؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (الأوامر النهائية بعد الاعتماد) · القائم الحي (Makefile + ps1) · §25 · Windows Command Incompatibility (Medium) · قراري ADR-1381/1383 السلفان.

## البدائل (Alternatives)

1. **سكربتات عمليات قاعدة جديدة الآن** — مرفوض: §25 (إنشاء ملفات فعلية) + بلا استراتيجية معتمدة.
2. **أوامر Bash-only** — مرفوض: يخالف عرف المستودع ("ألا تعتمد على Bash فقط" — BE-017).
3. **خدمة Windows للقاعدة** — مرفوض: الحرفية §19 — موافقة منفصلة + يتعارض مع المسار الحاوي.

## القرار المقترح (Proposed Decision)

اعتماد نموذج العمليات القائم رسمياً: docker-up/down (Makefile) + التدفق العشري الموثق (DBE-017) + التشخيص الخمسي — PowerShell-أولاً بالتوثيق — والحسم النهائي للأوامر (وسيناريوهات إضافية) بعد اعتماد الاستضافة والأدوات والإصدارات (حرفياً) — التفصيل: [DBE-017](../engineering/development-environment/database/windows-workflow.md).

## العواقب (Consequences)

إيجابية: نموذج حي متسق — بلا تغييرات نظام. سلبية: الأوامر النهائية معلقة بالقرارات السلفة — موثقة بالحرفية.

## المخاطر (Risks)

Windows Command Incompatibility (Medium) — PowerShell-أولاً يعالج.

## الأثر الأمني (Security Impact)

بلا خدمات أو Firewall دون موافقة — الحرفية قيداً.

## الأثر التشغيلي (Operational Impact)

أمرا up/down موحدان — إدارة نظيفة للدورة الكاملة.

## الأثر على الاختبار (Testing Impact)

pytest مستقل عن القاعدة الحية — لا تداخل العمليات بالاختبار.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [DBE-017](../engineering/development-environment/database/windows-workflow.md).
