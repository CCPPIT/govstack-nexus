# ADR-1102 — دعم أنظمة التشغيل (Operating System Support)

| الحقل | القيمة |
|---|---|
| **المعرف** | ADR-1102 |
| **الوثيقة التفصيلية** | [workstation-specification](../engineering/devops/workstation-specification.md) |
| **المرحلة** | MVB-PH11 |

## السياق (Context)

§3.1 تعرف "Windows 11 / Linux Compatible" ومنصة الهدف — والفعلي: سكربتات PowerShell ثلاثة (setup-dev · dev-up · dev-commands) وREADME ببدء سريع Windows+PowerShell — والساندبوكس بنيته Linux.

## بيان المشكلة (Problem Statement)

كيف يدعم نظاماً أساسياً بلا قسوة على الآخر — فلا ينكسر onboarding على Linux ولا يهمل Windows الرسمي؟

## محددات القرار (Decision Drivers)

§3.1 حرفياً (Windows Development / Linux-Compatible Runtime / Cloud-Ready) · §4.1 (PowerShell بالأدوات العشر) · السكربتات القائمة · CI على ubuntu-latest (حرفياً ci.yml) · أدوات المشروع عابرة-للمنصات (pnpm/python/docker).

## البدائل (Alternatives)

Windows فقط — خلاف "Linux-Compatible Runtime" حرفياً · Linux فقط — يهمل بيئة التطوير الموثقة · **Windows أساس التطوير + Linux runtime/CI**.

## القرار المقترح (Proposed Decision)

الخيار الثالث: **Windows 11 بيئة التطوير الأولية (السكربتات الثلاثة وREADME حرفياً) وLinux بيئة التشغيل والCI (ubuntu-latest حرفياً) — الأدوات المشتركة عابرة-المنصات وPowerShell الأداة الرسمية للأتمتة المحلية — كل سكربت جديد عبر-المنصات أو بغلاف Bash مكافئ يوثق بقراره (D-43)** — لا سكربت جديد الآن (§25).

## العواقب (Consequences)

- **إيجابية:** onboarding Windows موثق آلياً وCI على Linux يحاكي التشغيل.
- **سلبية:** ازدواج غلاف محتمل مستقبلاً — مقصودة بحرفية الأنظمتين.
- **التفعيل:** مع نطاق أدوات معتمد (D-43).

## المخاطر (Risks)

- مسارات/سطور نهاية مكسورة بين المنظومتين — يعالج ب.gitattributes وpre-commit (end-of-file-fixer) والفحوص.

## الأثر الأمني (Security Impact)

مسارات التنفيذ الموحدة تحد مخاطر سكربتات فوضوية — ExecutionPolicy الموثقة بالبدء السريع.

## الأثر التشغيلي (Operational Impact)

تشغيل CI على Linux وتشغيل محلي على Windows بنفس المدققين والاختبارات.

## الأثر على الاختبار (Testing Impact)

الاختبارات تعمل بالمنظومتين (Python/pnpm عابرة) — CI دليل التشغيل المستمر.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26).
