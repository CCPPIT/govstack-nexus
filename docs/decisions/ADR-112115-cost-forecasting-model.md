# ADR-112115: تأجيل نموذج توقع التكاليف (Cost Forecasting Model)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112115 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## السياق (Context)

المدخلات التسعية والمعادلة التوضيحية — **"يجب تسجيل الافتراضات ومصدر بياناتها؛ لا يجوز تقديم توقع مالي بوصفه رقماً مضموناً"** — وR-112110 (Inaccurate Cost Forecasting — Medium — Forecast Validation) — والجسد: صفر بيانات تاريخية.

## بيان المشكلة (Problem Statement)

هل تُنشر توقعات بلا بيانات وافتراضات موثقة؟

## محددات القرار (Decision Drivers)

الحرفية (الافتراضات موثقة والرقم غير مضمون) · المدخلات التسعية · R-112110 · Gate 5.

## البدائل (Options Considered)

1. **توقع فوري بأرقام مضمونة** — مرفوض: "لا يجوز تقديم توقع مالي بوصفه رقماً مضموناً" حرفياً.
2. **إهمال التوقع** — مرفوض: Budget Variance وForecast Accuracy مطلوبة (§16.3/§24).
3. **اعتماد النموذج والافتراضات الموثقة** — مقبول: التوقع بعد بيانات فعلية.

## القرار (Decision) والمسوغة (Rationale)

اعتماد نموذج التوقع (المدخلات والمعادلة التوضيحية) توثيقياً — والافتراضات موثقة إلزامياً والرقم غير مضمون حرفياً — والتفعيل بعد بيانات (Gate 5) — التفصيل: [../finops/cost-forecasting-specification.md](../finops/cost-forecasting-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا توقعات مضللة تُبنى عليها قرارات — R-112110 مغطاة. سلبية: بلا توقع فعلي — النموذج توثيقي.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا توقعات منشورة.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../finops/cost-forecasting-specification.md](../finops/cost-forecasting-specification.md).
