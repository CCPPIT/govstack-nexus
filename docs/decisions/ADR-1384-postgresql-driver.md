# ADR-1384: مشغل PostgreSQL (PostgreSQL Driver)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1384 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## السياق (Context)

§11.3: "Psycopg هو المرشح للتكامل بين Python وPostgreSQL" بمراجعاته الخمسة — **والقائم حي**: psycopg[binary]>=3.2,<4 (تعليق pyproject: "مشغل PostgreSQL الحديث (psycopg 3) مع الثنائيات الجاهزة") + ENGINE postgresql بالبيئات الثلاث + توافق فعلي (بيئة التحقق تستورد psycopg — 22 اختباراً) — والسلف: BE-011 (11.1.4 — ADR-1370 Pending) — و§25: تثبيت Dependencies محظور.

## بيان المشكلة (Problem)

أي إصدار مشغل يُعتمد رسمياً وكيف تُغلق المراجعات الخمسة؟

## محددات القرار (Decision Drivers)

المراجعات الخمسة حرفياً (Python · PostgreSQL · Windows Installation · Django · Deployment) · الثنائيات الجاهزة (بلا بناء محلي — Windows) · النطاق القائم · التدقيق الموحد (DBE-019).

## البدائل (Alternatives)

1. **psycopg2** — مرفوض: التراجع عن psycopg 3 القائم الحديث المعلن.
2. **قفل ==3.2 فوراً** — مرفوض جزئياً: النطاقات أسلوب المستودع — الحسم بالتدقيق.
3. **مشغل غير رسمي** — مرفوض: خارج المرشح الحرفي.

## القرار المقترح (Proposed Decision)

**psycopg 3** المشغل المعتمد-المقترح (بالنطاق القائم >=3.2,<4) — المراجعات الخمسة مغطاة فعلياً (توافق حي ×4 + Windows بالثنائيات) — الحسم الرقمي النهائي بالتدقيق الموحد بتنسيق مع ADR-1370 (11.1.4) — التفصيل: [DBE-008](../engineering/development-environment/database/django-connectivity-specification.md).

## العواقب (Consequences)

إيجابية: قرار مؤسس بحي متكامل — بلا بناء محلي على Windows. سلبية: القفل الرقمي معلق — التنسيق مع قرار 11.1.4 إلزامي.

## المخاطر (Risks)

Version Incompatibility (High) — التدقيق الموحد يعالج.

## الأثر الأمني (Security Impact)

مشغل رسمي بنطاق معلن — تحديثات أمنية دورية.

## الأثر التشغيلي (Operational Impact)

backend.Dockerfile والتثبيت المحلي كلاهما بالثنائيات — لا تعقيد.

## الأثر على الاختبار (Testing Impact)

22 اختباراً + استيراد psycopg حي — التوافق مثبت.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [DBE-008](../engineering/development-environment/database/django-connectivity-specification.md).
