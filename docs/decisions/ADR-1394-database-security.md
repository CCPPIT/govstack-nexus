# ADR-1394: أمن قاعدة البيانات (Database Security)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1394 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## السياق (Context)

§17 المتطلبات العشرة والحرفية: **"يجب تقييم SSL/TLS وفق بيئة التشغيل، وعدم افتراض أن اتصال التطوير المحلي يحتاج نفس إعدادات الإنتاج"** — **والقائم فعلاً**: بيانات الاتصال من البيئة (إلزامية الإنتاج) + لا superuser + شبكة compose داخلية + healthchecks + سجلات JSON محدودة الحقول + صفر أسرار بالكود (فحص آلي) — وCredential Exposure وUncontrolled Database Access **Critical** — و§25.

## بيان المشكلة (Problem)

أي استراتيجية أمن قاعدة تُعتمد رسمياً وكيف تنفصل بين البيئات؟

## محددات القرار (Decision Drivers)

العشرة حرفياً · الحرفية الحاكمة (SSL وفق البيئة) · Criticals الثلاثة (Credential Exposure · Production Data · Uncontrolled Access) · §25 · متمم BE-016 (11.1.4).

## البدائل (Alternatives)

1. **SSL إلزامياً حتى محلياً** — مرفوض: الحرفية صريحة بعدم افتراض تشابه المحلي والإنتاج.
2. **بلا قيود شبكة** — مرفوض: Network Access Restrictions مطلب حرفي.
3. **فرض كل المتطلبات فوراً** — مرفوض: §25 + بعضها برهان بيئات النشر.

## القرار المقترح (Proposed Decision)

استراتيجية **التناسب-البيئي**: المتطلبات العشرة معيار ملزم بتدرج بيئي — التطوير المحلي (كلمات تطوير + شبكة compose + بلا SSL) · الإنتاج (إلزامية البيئة + SSL بقرار ADR-1398 + أدوار مفصلة بقرار ADR-1386) — والحماية القائمة (إلزامية · لا superuser · فحص آلي) أساساً معتمداً — التفصيل: [DBE-015](../engineering/development-environment/database/security-specification.md).

## العواقب (Consequences)

إيجابية: أمن بلا تعقيد زائف محلياً ولا تفويت إنتاجياً. سلبية: التشفير والتدقيق الشامل معلقان بقراريهما.

## المخاطر (Risks)

Credential Exposure (**Critical**) — القواعد السبع والفحص الآلي تعالجان.

## الأثر الأمني (Security Impact)

هذا القرار هو الاستراتيجية — الثلاثية Critical مغطاة بالتصميم.

## الأثر التشغيلي (Operational Impact)

Patch Management عبر إصدار الصورة المعلن — تحديث بقرار.

## الأثر على الاختبار (Testing Impact)

فحص "صفر سلاسل اتصال/أسرار بالكود" آلي مستمر — شاهد دائم.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [DBE-015](../engineering/development-environment/database/security-specification.md).
