# إدارة تغييرات التكوين — Configuration Change Management

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | إدارة التغيير (CFG-012 — الخرج CFG-D12 · §16) |
| **معرف الوثيقة** | MVB-PH11.1.9-CFG-012 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## الغرض

توثيق حوكمة تغييرات التكوين (§16) — باعتبارها **"تغييرات هندسية قابلة للمراجعة والتدقيق"** — بالدورة الثمانية والمتطلبات السبعة — بمحاذاة سلاسل الحوكمة السابقة.

## النطاق

الدورة الثمانية · المتطلبات السبعة · القاعدة العابرة · الجسد.

## التفاصيل التقنية

### 1) دورة التغيير (§16.1 — الثمانية الحرفية)

Change Request → Impact Analysis → Security Review → Approval → Configuration Update → Validation → Audit Record → Rollback if Required — والمرحلة الواقعة حالياً: لا تغييرات مسموحة إطلاقاً (Configuration Files وEnvironment Changes: NOT AUTHORIZED — §24) — فالدورة نمط الاعتماد المستقبلي بقرار.

### 2) متطلبات التغيير (§16.2 — السبعة الحرفية)

تسجيل سبب التغيير · تحديد البيئة المتأثرة · تحديد المسؤول عن التغيير · مراجعة الأثر الأمني · التحقق قبل التطبيق · توثيق النتيجة · توفير Rollback Strategy — والسمات الموثقة (Owner · Environment · Sensitive — CFG-014) تغذي المتطلبين 2-3 — والمراجعة الأمنية (Security Review) مرحلة صريحة قبل الاعتماد — متسقة مع درس سلاسل ADR (لا انتقال حالة بلا بوابة).

### 3) القاعدة العابرة (§16.2 الأخيرة)

**"لا يجب أن يؤدي تغيير Configuration إلى تعديل غير مقصود في بيئات أخرى"** — والجسد يطبقها بنيوياً: ملفات settings منفصلة + قوالب ×3 + مجموعات القالب المستقلة — فتغيير بيئة لا يمس جارتها — والتحقق قبل التطبيق (القواعد العشر — CFG-008) يمنع الانتشار.

### 4) الاستراتيجية المستهدفة

التغيير عبر دورة ثمانية موثقة (طلب → أثر → أمن → اعتماد → تحديث → تحقق → تدقيق → استرداد) — والتدقيق عبر سجل المستودع (ADRs + السجل المركزي) — وRollback مضمونة بحفظ الحالة السابقة (git للملفات غير السرية · نسخ القيم المؤسسية) — والأتمتة (إن لزم) بقرار مع Excessive Automation منعته (سلف LDW).

## الاعتماديات

[configuration-drift-detection.md](configuration-drift-detection.md) — CFG-013 · [environment-separation-specification.md](environment-separation-specification.md) — CFG-002 · [../architecture/repository/repository-decisions.md](../../../architecture/repository/repository-decisions.md) — السجل المركزي · قرار ADR-11208.

## معايير القبول

AC-14 (توثيق Configuration Change Management) — الثمانية والسبعة والقاعدة.

## المراجع

- [configuration-readiness-report.md](configuration-readiness-report.md) — Unauthorized Changes (High) · [../database/migration-governance.md](../database/migration-governance.md) — نمط الحوكمة السلفي.
