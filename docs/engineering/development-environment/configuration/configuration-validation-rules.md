# قواعد التحقق من التكوين — Configuration Validation Rules

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | قواعد التحقق (CFG-008 — الخرج CFG-D08 · §11.2..11.3) |
| **معرف الوثيقة** | MVB-PH11.1.9-CFG-008 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## الغرض

توثيق قواعد التحقق العشر (§11.2) وسلوك الفشل الخمسي (§11.3) — بجرد فعلي للتحقق المنفذ.

## النطاق

القواعد العشر · سلوك الفشل الخمسي · الجسد.

## التفاصيل التقنية

### 1) قواعد التحقق (§11.2 — العشر الحرفية)

وجود المتغيرات الإلزامية · نوع البيانات · صحة URL · صحة Boolean Values · صحة Port Numbers · القيم المسموح بها · التوافق بين الإعدادات · عدم وجود إعدادات متناقضة · عدم وجود Secrets فارغة · **منع Debug في Production** — والجسد المنفذ: الإلزامية (production يرفض الغياب فعلاً) · Boolean (DJANGO_DEBUG) · القيم المسموحة (ValidateSet سلفاً وAI_PROVIDER=none) · التوافق (DEBUG=False testing) · منع Debug بالإنتاج (حرفياً بالتعليق) — والقواعد الأعمق (URL · Port · التناقضات) تُنفذ بأداة التحقق بقرار.

### 2) سلوك الفشل (§11.3 — الخماسي الحرفي)

إذا فشل إعداد أساسي: 1. **يجب إيقاف بدء التطبيق.** 2. عرض اسم المتغير المفقود أو غير الصحيح. 3. **عدم عرض قيمته السرية.** 4. تقديم رسالة قابلة للتشخيص. 5. تسجيل الخطأ دون كشف البيانات الحساسة — والجسد القريب: production يوقف البدء عند غياب [مطلوب] برسالة المتغير (النمط 1-2-4 منفذ) — والقاعدة 3-5 (بلا قيمة · بلا كشف) قيد دائم لأي رسالة تحقق.

### 3) الاستراتيجية المستهدفة

القواعد العشر معيار قبول أي أداة تحقق مستقبلية (dev:check السلفية · CI Checks — CFG-013) — وعدم كشف الأسرار قيد مشترك مع LDW-008/ADR-11192 (بلا أسرار بالتقارير) — والتنفيذ الآلي بقرار معتمد (§24).

## الاعتماديات

[configuration-loading-specification.md](configuration-loading-specification.md) — CFG-007 · [../workflow/environment-validation-design.md](../workflow/environment-validation-design.md) — LDW-004 (الخماسي النتائجي) · قرار ADR-11203.

## معايير القبول

AC-09 (توثيق Validation Rules) — العشر والخماسي بالجسد.

## المراجع

- [configuration-readiness-report.md](configuration-readiness-report.md) — Invalid Configuration (High) وDebug Enabled in Production (Critical) · [../backend/configuration-specification.md](../backend/configuration-specification.md) — §7.4.
