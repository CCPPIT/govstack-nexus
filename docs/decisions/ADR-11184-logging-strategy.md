# ADR-11184: استراتيجية السجلات (Logging Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11184 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) — **حالة §19 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## السياق (Context)

§13.1 المخطط (Application → **Standard Output / Error** → Container Logging Driver → Developer / Monitoring Tools) والمتطلبات الأربعة (لا ملفات داخل الحاوية وسيلة وحيدة · لا كلمات مرور أو Tokens · Correlation IDs عند الحاجة · سياسات احتفاظ) — والجسد: سجلات JSON بمعرف الطلب إلى stdout (BE-013 — منفذ حرفياً) · ENV PYTHONUNBUFFERED=1 بالbackend.Dockerfile (إخراج فوري — تعليق حرفي) · §23.

## بيان المشكلة (Problem)

أي استراتيجية سجلات حاويات تُعتمد؟

## محددات القرار (Decision Drivers)

المخطط والمتطلبات الأربعة · الجسد المنفذ (JSON→stdout·unbuffered) · §16 (المطوّر أولاً — لا Monitoring Stack) · §23.

## البدائل (Options)

1. **ملفات logs داخل الحاويات** — مرفوض: "عدم الاعتماد على ملفات Logs داخل Container بوصفها وسيلة التخزين الوحيدة" حرفياً.
2. **Stack رصد (ELK/Loki) الآن** — مرفوض: §16 المطور-أولاً + بلا تشغيل (§23) — بقراره.
3. **سجلات غير مهيكلة** — مرفوض: "Structured Logging قدر الإمكان" + BE-013 المنفذ.

## القرار المقترح (Proposed Decision)

استراتيجية **stdout-المهيكل** (القائم نمطاً): JSON بمعرف الطلب → Stdout/Stderr → Logging Driver (docker logs) — عدم طباعة أسرار (حقول محدودة — SEC-CON-005) — Correlation IDs عند الحاجة (BE-013 المعرّف القائم) — سياسات الاحتفاظ بالبيئات بقرارها — التفصيل: [CON-001](../engineering/development-environment/containers/containerization-architecture.md).

## العواقب (Consequences)

إيجابية: الجسد المتسق معتمد (JSON→stdout) — بلا هجرة. سلبية: بلا تجميع مركزي — بقرار مستقبلي.

## المخاطر (Risks)

Log Storage ضمن Resource Management (§13.2) — السياسات بقرار.

## الأثر الأمني (Security Impact)

عدم تسجيل كلمات المرور أو Tokens — منفذ بالحقول المحدودة.

## الأثر التشغيلي (Operational Impact)

docker logs -f مسار التشخيص — متسق مع §18.

## الأثر على الاختبار (Testing Impact)

4 اختبارات observability حية — السجلات مغطاة.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [CON-001](../engineering/development-environment/containers/containerization-architecture.md).
