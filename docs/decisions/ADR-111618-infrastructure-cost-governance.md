# ADR-111618: حوكمة تكاليف البنية التحتية (Infrastructure Cost Governance)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111618 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## السياق (Context)

§19.1 الفئات العشرية و§19.2 المتطلبات التسعة (Resource Tagging · Cost Allocation · Budget Alerts · Idle Resource Detection) و§19.3 المبادئ السبعة ("لا تحجز موارد أكبر من الحاجة الفعلية" · "استخدم Autoscaling عندما يكون مبرراً") — **والهدف السلفي: "دون فرض تعقيد تشغيلي أو تكاليف غير مبررة في المراحل المبكرة"** — **والجسد**: صفر موارد سحابية (تكلفة صفر — فحص آلي).

## بيان المشكلة (Problem)

كيف تُحكم التكاليف من البداية؟

## محددات القرار (Decision Drivers)

الهدف السلفي (لا تكاليف غير مبررة) · المتطلبات (Tagging · Allocation · Alerts) · المبادئ السبعة (Autoscaling المشروط) · Poor Cost Visibility خطر §26 · §27.

## البدائل (Options)

1. **إنفاق غير محدود بالتطوير** — مرفوض: المبدأ الأول ("لا تحجز موارد أكبر من الحاجة الفعلية") وOver-Engineering خطر معلن.
2. **بلا حوكمة تكلفة** — مرفوض: Poor Cost Visibility → تجاوز الميزانية خطر §26 — والهدف السلفي صريح.
3. **Autoscaling شامل فوري** — مرفوض: المبدأ الخامس مشروط حرفياً ("عندما يكون مبرراً") — و§20.4.

## القرار المقترح (Proposed Decision)

حوكمة **التكلفة-من-التصميم**: الفئات العشرية إطار الرقابة — والمتطلبات التسعة قيود التشغيل (Resource Tagging إلزامي — اتساق §14.5 و§22.3 سلفاً — Budget Alerts وIdle Resource Detection وMonthly Cost Review) — والمبادئ السبعة قواعد دائمة (افصل تكلفة Development عن Production — اتساق فصل البيئات السلفي) — والتفصيل: [D-111616](../engineering/infrastructure/infrastructure-cost-governance.md).

## العواقب (Consequences)

إيجابية: التكلفة محكومة منذ أول مورد — لا مفاجآت. سلبية: بلا موارد — الحوكمة إطار جاهز.

## المخاطر (Risks)

Poor Cost Visibility (§26) — "Cost Governance" تعالج حرفياً.

## الأثر الأمني (Security Impact)

Resource Tagging يدعم التتبع والاستجابة — وحوكمة الوصول بالتخصيص.

## الأثر التشغيلي (Operational Impact)

صفر أعباء — الحوكمة تبدأ بأول مورد بقرار.

## الأثر على الاختبار (Testing Impact)

Environment Shutdown Policies تحمي بيئات الاختبار من الاستمرار بلا حاجة.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §28). — التفصيل: [D-111616](../engineering/infrastructure/infrastructure-cost-governance.md).
