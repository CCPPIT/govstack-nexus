# ADR-111714: استراتيجية تقسيم الشبكات الأمنية (Network Segmentation Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111714 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## السياق (Context)

§13.1 المناطق الستة (Public · Application · Data · Management · Integration · Monitoring) والحرفية: **"لا يتم فتح أي منفذ أو تعديل قاعدة Firewall دون مراجعة وموافقة"** — **والجسد الحي**: التقسيم الثلاثي السلفي (Frontend/Backend/Data — §7.2 — D-111603 — لا flip — الستة توسعة موثقة) وports الحية المحلية (compose — سلف CON المجمدة) وPostgreSQL غير المعروضة (§7.4 — لا flip).

## بيان المشكلة (Problem Statement)

أي استراتيجية تقسيم أمني تُعتمد؟

## محددات القرار (Decision Drivers)

الحرفية (لا منفذ بلا موافقة) · المناطق الستة · الضوابط العشرة (Ingress/Egress · WAF · Traffic Monitoring) · Network Misconfiguration خطر R-111707 · حوكمة التغيير السلفية (D-111618 — لا flip).

## البدائل (Options Considered)

1. **شبكة واحدة مسطحة** — مرفوض: "Network Segmentation" ضابط معلن — وتقليل الحركة الجانبية (§12.4) مطلب Zero Trust.
2. **منافذ مفتوحة للتطوير السريع** — مرفوض: الحرفية صريحة ("لا يتم فتح أي منفذ... دون مراجعة وموافقة").
3. **بلا مناطق** — مرفوض: Public Network Exposure خطر سلفي — والمنصة حكومية.

## القرار (Decision) والمسوغة (Rationale)

استراتيجية **المناطق-الستة-المصمدة**: التقسيم الثلاثي السلفي يتوسع إلى الستة (Management وIntegration وMonitoring للمناطق التشغيلية) — والضوابط العشرة قيود التصميم — وقاعدة المنافذ: لا فتح ولا تعديل إلا بالمراجعة والاعتماد (الحرفية — اتساق دورة التغيير) — والتفصيل: [D-111713](../security/network-security-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: المناطق معزولة — انكشاف محدود بالتصميم. سلبية: بلا Firewall فعلي — القواعد بالتفعيل المعتمد.

## العواقب التشغيلية (Operational Consequences)

ports الحية كما هي — أي تغيير بالدورة المعتمدة.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [D-111713](../security/network-security-specification.md).
