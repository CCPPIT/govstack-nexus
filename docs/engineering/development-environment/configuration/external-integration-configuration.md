# تكوين التكاملات الخارجية — External Integration Configuration

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تكوين التكاملات (CFG-011 — الخرج CFG-D11 · §15) |
| **معرف الوثيقة** | MVB-PH11.1.9-CFG-011 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## الغرض

توثيق إعداد التكاملات الخارجية (§15) — الخدمات السبع وحقول التسعة والحرفية: **"يجب عدم وضع جميع التكاملات في إعدادات عامة واحدة دون فصل واضح"** — بجرد فعلي للبنية التكاملية القائمة.

## النطاق

الخدمات السبع · الحقول التسعة · الجسد · الحدود.

## التفاصيل التقنية

### 1) الخدمات الخارجية (§15 — السبع الحرفية)

Government Identity Providers · Payment Providers · Messaging Services · Building Block Implementations · AI Model Providers · Object Storage Providers · Monitoring Services — والجسد: integrations/ (27 ملفاً — building-blocks ×7 · adapters ×3 · external-providers · ai ×6 · contracts/schemas/conformance/compatibility/tests/specifications) يجردها توثيقياً — **بلا اعتماديات أو أسرار فعلية** (EXTERNAL_EXAMPLE_API_KEY وAI_API_KEY فارغة = غير مفعّل — تعليقا القالب الحرفيان).

### 2) حقول إعداد التكامل (§15 — التسعة الحرفية)

| Field | Purpose | الجسد |
|---|---|---|
| Provider ID | معرف المزود | أسماء أدلة integrations + قواعد التسمية |
| Environment | البيئة | قوالب ×3 + الفصل (CFG-002) |
| Base URL | عنوان الخدمة | نمط NEXT_PUBLIC_API_BASE_URL/EXTERNAL_API_TIMEOUT |
| Authentication Method | أسلوب المصادقة | توثيق integrations/adapters — بلا اعتماد |
| Credentials Reference | مرجع بيانات الاعتماد | مرجع الـenv (فارغة الآن) — الحقيقي بقرار CFG-006 |
| Timeout | مهلة الاتصال | **EXTERNAL_API_TIMEOUT_SECONDS=30** (قائم فعلاً) |
| Retry Policy | سياسة إعادة المحاولة | تصميم مستقبلي بالعقود — بلا قيم قبل الحمل |
| Enabled | حالة التفعيل | AI_PROVIDER=none نمطاً (فارغ/none = غير مفعّل) |
| Health Check | التحقق من الاتصال | /api/health/ نمطاً — فحوص المزودين بقرار |

### 3) الحرفية الحاكمة والجسد

**"يجب عدم وضع جميع التكاملات في إعدادات عامة واحدة دون فصل واضح"** — والجسد يطبقها: مجموعات مستقلة بالقالب (EXTERNAL · AI منفصلتان — القاعدة 6 من LS-012 "افصل إعدادات كل خدمة") + أدلة integrations منفصلة لكل نوع + عقود api-v1.yaml — وكل مزود جديد بمجموعته وأدلته وقراره.

### 4) الاستراتيجية المستهدفة

أول تكامل فعلي (Identity أو Payment...) يُعتمد بقرار مستقل يحدد الحقول التسعة — والإعداد بفصل حرفي — وبلا أسرار حقيقية قبل قرار CFG-006 — وExternal API Misconfiguration (High — §23) تقييم Integration Validation يعالج.

## الاعتماديات

[../../integrations/README.md](../../../integrations/README.md) — الجرد · [environment-variables-registry.md](environment-variables-registry.md) — CFG-005 · [secrets-management-architecture.md](secrets-management-architecture.md) — CFG-006 · قرار ADR-11207.

## معايير القبول

AC-13 (تحديد External Integration Configuration) — السبعة والتسعة والحرفية.

## المراجع

- [../local-services/api-mocking-specification.md](../local-services/api-mocking-specification.md) — LS-008 · [../backend/backend-security-specification.md](../backend/backend-security-specification.md) — BE-016.
