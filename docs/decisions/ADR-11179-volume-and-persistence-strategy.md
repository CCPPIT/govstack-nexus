# ADR-11179: استراتيجية الأحجام والاستمرارية (Volume and Persistence Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11179 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) — **حالة §19 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## السياق (Context)

§8.1 الأنواع الأربعة و§8.2 القاعدة الحرجة: **"Critical Rule: حذف Container لا ينبغي أن يؤدي تلقائياً إلى حذف بيانات PostgreSQL"** و**"عمليات حذف Volumes محمية بإجراءات مراجعة ونسخ احتياطي"** — والجسد: nexus_pgdata وnexus_redisdata named volumes منفذة (REP-009 — تتجمد §23) — والسلفان DBE-012/013 (النسخ والاستعادة) — وتحذير §18: لا `docker compose down -v` دون مراجعة.

## بيان المشكلة (Problem)

أي استراتيجية استمرارية تُعتمد رسمياً وكيف تُحمى البيانات من الفقدان (Data Loss Critical — §22)؟

## محددات القرار (Decision Drivers)

القاعدة الحرجة · Data Loss Critical · الجسد القائم · السلفان DBE · Bind Mounts الخماسي §8.3 (تقييم بالقياس) · §23.

## البدائل (Options)

1. **Bind Mounts لبيانات القاعدة** — مرفوض: يخالف "Named Volume مخصص" حرفياً + مرتبط بمسار Host.
2. **Anonymous Volumes** — مرفوض: "أقل وضوحاً في الإدارة" حرفياً.
3. **حذف volumes عند down** — مرفوض: القاعدة الحرجة وتحذير §18 صريحان.

## القرار المقترح (Proposed Decision)

استراتيجية **Named-Volumes-الحاكم**: Named Volumes حصراً للبيانات الدائمة (القائم نمطاً معتمداً) — حذف أي Volume عملية صريحة: مراجعة + نسخة احتياطية سلفاً (DBE-012/013) — Bind Mounts للتطوير عند اعتمادها بالقياس الخماسي (Windows/WSL2 — ADR-11173) — لا Anonymous Volumes — والتمييز الخماسي (§17: Stop/Remove Container/Image/Volume/Network) معيار التشغيل — التفصيل: [CON-007](../engineering/development-environment/containers/volume-persistence-design.md).

## العواقب (Consequences)

إيجابية: القاعدة الحرجة مؤسسة بالجسد والإجراءات. سلبية: بلا bind mounts مفعلة — بقياسها.

## المخاطر (Risks)

Data Loss (**Critical — §22**) — الاستراتيجية والحماية تعالجان جذرياً.

## الأثر الأمني (Security Impact)

البيانات الدائمة داخل volumes مدارة — لا بيانات بسياق البناء (.dockerignore).

## الأثر التشغيلي (Operational Impact)

down الآمن افتراضياً — `-v` استثناء محمي حرفياً.

## الأثر على الاختبار (Testing Impact)

صفر volumes اختبارية — :memory:.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [CON-007](../engineering/development-environment/containers/volume-persistence-design.md).
