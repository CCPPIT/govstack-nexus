# سياسة إعدادات بيئة الاختبار — Environment Configuration Policy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | إعدادات بيئة الاختبار (D-111315 — §18) |
| **معرف الوثيقة** | MVB-PH11.1.13-D-111315 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## الغرض

توثيق الإعدادات المنفصلة للتحكم في الخدمات المحاكية (§18) — **"يجب دعم إعدادات منفصلة للتحكم في الخدمات المحاكية"** — بجرد فعلي.

## النطاق

الفئات الثمانية · القواعد السبعة · الجسد المجمد.

## التفاصيل التقنية

### 1) فئات الإعدادات المقترحة (§18.1 — الثمانية)

TEST_DATABASE_URL (اتصال قاعدة الاختبار) · MOCK_IDENTITY_URL · MOCK_PAYMENT_URL · MOCK_MESSAGING_URL · MOCK_REGISTRY_URL (عناوين الخدمات المحاكية) · TEST_OBJECT_STORAGE_ENDPOINT (التخزين التجريبي) · TEST_MODE (تفعيل سياق الاختبار) · TEST_DATA_SEED (Seed قابل للتكرار) — والحرفية الحاكمة: **"هذه أسماء توضيحية مقترحة، وليست إعدادات موجودة"** — والربط بالسلف: التسمية الثمانية (CFG-005) وPublic/Server-Only (CFG-003) وقواعد التحقق العشر (CFG-008).

### 2) قواعد الإعدادات (§18.2 — السبعة)

1. **"عدم مشاركة Production Credentials"**. 2. **"منع استخدام Mock Endpoints في Production"**. 3. **"التحقق من Environment قبل تشغيل الاختبارات"**. 4. **"عدم طباعة الأسرار"** (سلاسل LDW-008). 5. **"توفير قيم آمنة لملفات Examples"** (نمط القالب الحي 24 متغيراً بلا أسرار). 6. **"رفض الإعدادات غير المتوافقة"** (نمط سلوك الفشل الخمسي CFG-008). 7. **"توثيق كل Configuration Variable"** (سجل CFG-005) — والقرار ADR-111317 (الانتقال Configuration-controlled).

### 3) الجسد المجمد (بجرد فعلي)

**صفر TEST_*/MOCK_* بالإعدادات الفعلية** (فحص آلي — settings ×5: base/development/production/testing + القالب والExamples بلا أي متغير محاكاة) — وTEST_MODE غير موجودة والتحقق الحي نمط DJANGO_SETTINGS_MODULE الصريح (اختيار البيئة بالعين لا بالمتغير) — وTEST_DATABASE_URL بديلها الحي :memory: المضمنة — و§27: إنشاء ملفات Configuration محظور — والفئات الثمانية تُوثق بالسجل عند الاعتماد حصراً.

## الاعتماديات

[../configuration/](../../configuration/) — CFG سلاسل 11.1.9 · [local-integration-environment.md](local-integration-environment.md) — D-111314 · [identity-simulation-specification.md](identity-simulation-specification.md) — الفصل حسب البيئة · قرار ADR-111315.

## معايير القبول

AC-16 (تحديد Mock Environment Security) — الفئات الثمانية والقواعد السبعة بالحرفية والجسد المجمد.

## المراجع

- [integration-diagnostics-specification.md](integration-diagnostics-specification.md) — D-111317 (عدم طباعة الأسرار) · [../../../../../apps/backend/config/settings/](../../../../../apps/backend/config/settings/) — الحي · قرار ADR-111315.
