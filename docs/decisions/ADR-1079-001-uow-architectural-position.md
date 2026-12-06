# ADR-1079-001 — الموضع المعماري للوحدة (Unit of Work Architectural Position)

| الحقل | القيمة |
|---|---|
| **المعرف** | ADR-1079-001 |
| **الوثيقة التفصيلية** | [unit-of-work-architecture-specification](../architecture/unit-of-work/unit-of-work-architecture-specification.md) |
| **المرحلة** | MVB-PH10.7.9 |

## السياق (Context)

§3 تحدد الموضع: عقد UoW بالطبقات الداخلية المناسبة والتنفيذ داخل Infrastructure — مع قاعدة اعتماديات صارمة — والقرار القائم ADR-1071-008 (Option A) بانتظار هندسة هذه المرحلة.

## بيان المشكلة (Problem Statement)

أين تقيم وحدة العمل بنيوياً — وفيمن كل دور — بلا تسريب بنية تحتية للمجال ولا تنازع ملكية؟

## محددات القرار (Decision Drivers)

قاعدة الاعتماديات حرفياً §3.2 (Application يعتمد العقد · Infrastructure ينفذ · **Domain لا يعتمد Django أو Transaction APIs** · لا Connection/ORM للمجال) · المخطط المعماري §3.1 · الفرق الأساسي (UoW تنسق متعدد لا Aggregate واحد §2.2) · ADR-1071-008/C-21/C-22.

## البدائل (Alternatives)

UoW في العرض — تشتت الحدود خارج طبقة التنسيق · في المجال — تسريب بنية (محظور) · **عقد بالتطبيق + تنفيذ بالبنية + مجال نقي**.

## القرار المقترح (Proposed Decision)

الخيار الثالث: **Unit of Work Contract في طبقة التطبيق وDjango Unit of Work في البنية التحتية** — تنسق Repositories المتعددة ضمن وحدة واحدة؛ **Application تعتمد العقد وInfrastructure تنفذه وRepositories تستخدم بنية Persistence وDomain لا يعتمد Django أو Transaction APIs ولا يُمرر إليه Connection أو ORM Objects** (حرفياً §3.2)؛ الخيار A يبقى الافتراض (C-22) والتخصيص Option C بقرار تفعيل موثق (D-35).

## العواقب (Consequences)

- **إيجابية:** تنسيق مركزي بحد واحد؛ مجال نقي مفروض آلياً؛ مسار ترقية معلن.
- **سلبية:** طبقة إضافية عند تفعيل Option C — مؤجلة لحاجة موثقة.
- **التفعيل:** أول حالة متعددة التجمعات تفعّل وفق D-35 بمسار ADR-1071-008.

## المخاطر (Risks)

- انزلاق نحو UoW عامة لكل شيء — يعالج بحدود السياقات (UOW-013) وanti-pattern §17 ومراجعات المعمارية.

## الأثر الأمني (Security Impact)

لا Connection تصل المجال فيغلق سطح تخزين داخلي؛ عزل الطلب بمتطلب معماري أصيل (UOW-015).

## الأثر الأدائي (Performance Impact)

تنسيق مركزي يضبط مدة الوحدة وموارد الاتصال (UOW-017) — لا طبقات وسيطة مكررة.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §23).
