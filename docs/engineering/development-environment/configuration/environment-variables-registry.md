# سجل متغيرات البيئة — Environment Variables Registry

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل المتغيرات (CFG-005 — الخرج CFG-D05 · §8) |
| **معرف الوثيقة** | MVB-PH11.1.9-CFG-005 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## الغرض

توثيق معيار التسمية (§8.2) وسجل المتغيرات (§8.3) — بالحرفيتين: **"هذه أسماء توضيحية وليست قائمة نهائية معتمدة"** و**"القائمة النهائية يجب أن تُشتق من متطلبات التطبيقات والتكاملات المعتمدة"** — بجرد فعلي للقالب القائم.

## النطاق

التسمية الثمانية · السجل السباعي · القالب القائم · التسلسل.

## التفاصيل التقنية

### 1) معيار التسمية (§8.2 — الثمانية حرفياً)

1. استخدام UPPER_SNAKE_CASE. 2. استخدام Prefix واضح عند الحاجة (DJANGO_ · POSTGRES_ · STORAGE_ · EXTERNAL_ · AI_ · LOG_ — القالب يطبقها فعلاً). 3. تجنب الأسماء الغامضة. 4. عدم تكرار الأسماء لمعانٍ مختلفة. 5. توثيق كل متغير (القالب: تعليق عربي لكل سطر — منفذ حرفياً). 6. تحديد Required أم Optional (القالب: [مطلوب]/[اختياري] — منفذ). 7. تحديد Public أم Secret (Public: NEXT_PUBLIC_API_BASE_URL — الوحيد). 8. تحديد البيئات المستخدمة.

### 2) السجل المرجعي (§8.3 — السباعي بالحالة)

| Variable | Type | Required | Sensitive | Environment | الجسد |
|---|---|---|---|---|---|
| APP_ENV | String | Yes | No | All | DJANGO_SETTINGS_MODULE القائم مكافئ الوظيفة (باسم مشروعي) |
| APP_DEBUG | Boolean | Yes | No | All | DJANGO_DEBUG (True للتطوير حصراً — False إلزامياً Testing/Production) |
| DATABASE_URL | URL | Yes | Yes | All | POSTGRES_* الخماسية (تفكيك مشروعي معتمد — لا URL موحد) |
| DJANGO_SECRET_KEY | String | Yes | Yes | All | قائم — "قيمة تجريبية — استبدلها بقيمة عشوائية طويلة" |
| REDIS_URL | URL | Conditional | Yes | Relevant Profiles | قائم — Conditional بقرار ADR-1418 |
| EMAIL_HOST | String | Conditional | No | Relevant Environments | **غائب** — فئة مؤجلة (قرار ADR-1422) |
| EXTERNAL_API_KEY | String | Conditional | Yes | Relevant Environments | EXTERNAL_EXAMPLE_API_KEY (قالب فارغ = غير مفعّل) |

والحرفية: **"هذه أسماء توضيحية وليست قائمة نهائية معتمدة"** — أسماء §8.3 مرجع وظيفي لا استبدال للمعتمد (ROOT-008) — و**"القائمة النهائية يجب أن تُشتق من متطلبات التطبيقات والتكاملات المعتمدة"** — الاشتقال بقرارات الاعتماد.

### 3) السجل الفعلي (الجسد — القالب الموحد)

9 مجموعات موثقة تعليقاً عربياً: DJANGO (5) · POSTGRES (5) · REDIS/CELERY (2) · CSRF/SSL (2) · STORAGE (3) · EXTERNAL (2) · AI (2) · LOG (2) · NEXT_PUBLIC (1) — 24 متغيراً بلا أسرار حقيقية — والسجل المركزي الموثق (هذا الملف + القالب) يوفّي Duplicate Variables (Medium — §23).

### 4) الاستراتيجية المستهدفة

أي متغير جديد يدخل القالب بمجموعته ووثائق 8 سمات (CFG-014) بقرار — ولا حذف أو إعادة تسمية للقائم بلا تغيير معتمد (Change Management — CFG-012).

## الاعتماديات

[configuration-documentation-standard.md](configuration-documentation-standard.md) — CFG-014 · [../local-services/configuration-specification.md](../local-services/configuration-specification.md) — LS-012 · قرار ADR-11200.

## معايير القبول

AC-05 (اعتماد Naming Convention مقترح) — الثمانية · AC-06 (إعداد Environment Variables Registry) — السباعي والجسد بالحرفيتين.

## المراجع

- [../../../.env.example](../../../../.env.example) — القالب الموحد · [../backend/configuration-specification.md](../backend/configuration-specification.md) — BE-009.
