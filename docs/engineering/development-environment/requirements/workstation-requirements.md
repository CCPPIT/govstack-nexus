# متطلبات جهاز المطور (Workstation Requirements)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | متطلبات جهاز المطور |
| **معرف الوثيقة** | MVB-PH11.1.1-DERA-002 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.1 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

تحديد متطلبات جهاز المطور (§4) — تقييم موارد §4.1 وبرمجيات §4.2 — **"يجب التمييز بين البرامج الضرورية والبرامج الاختيارية"** (حرفياً) — **"لا نحدد مواصفات نهائية قبل معرفة عبء التشغيل الفعلي، خصوصاً عند تشغيل Next.js وDjango وPostgreSQL وDocker معاً"** (حرفياً).

## النطاق

جدول تقييم الموارد الست والبرمجيات العشر بتقسيمها الضروري/الاختياري — بلا تثبيت (§26 حرفياً) وبلا مواصفات نهائية (الحرفية §4.1).

## التفاصيل التقنية

### جدول تقييم الموارد (§4.1 حرفياً — للتقييم لا للتثبيت)

| المورد | المطلوب تقييمه | الدليل الفعلي / الحالة |
|---|---|---|
| CPU | Processor Cores | عبء التشغيل الموازي (web + backend + قاعدة) — غير مقاس فعلياً — سؤال مفتوح [DERA-016](open-decisions-register.md) |
| RAM | Available Memory | أثقل سيناريو: Next dev + Django + PostgreSQL + Docker معاً — غير مقاس |
| Storage | Free Disk Space | node_modules + .next + بيئة بايثون + صور حاويات — غير مقاس |
| Disk Type | SSD Recommended | الحرفية §4.1 كما هي — بلا قياس |
| Network | Stable Internet Connection | pnpm/pip downloads — متطلب دخول |
| Virtualization | Required if Docker Desktop is selected | Docker بحالة Should Have — Pending Evaluation |

### البرمجيات (§4.2 حرفياً — عشر بالتقسيم)

| البرنامج | التصنيف | الدليل الفعلي |
|---|---|---|
| Windows | ضروري (المنصة المستهدفة — §5.1 DEA-002) | السياق الحالي |
| Visual Studio Code | ضروري (المحرر المقترح) | .editorconfig موحد |
| Git | ضروري | setup-dev.ps1 يفحصه — ≥2.40 بالـREADME |
| PowerShell | ضروري | سكربتات ×3 قائمة |
| Node.js | ضروري | engines ≥20.11 — CI node 20 |
| pnpm | ضروري | packageManager 9.15.9 |
| Python | ضروري | ≥3.12 — CI 3.12 |
| Python Virtual Environment | ضروري | pip install -e ".[dev]" (Makefile) |
| PostgreSQL Client | **اختياري** | يفيد المسار الأصلي؛ حاوية القاعدة تغني عنه جزئياً — رهن استراتيجية القاعدة المؤجلة |
| Docker Desktop | **اختياري — if approved** | Should Have — Pending Evaluation (§21) |

### الأدلة الفعلية (Repository Inspection)

setup-dev.ps1 يفحص node/pnpm/python/git قبل التثبيت — dev-up.ps1 يرفع الخدمات — dev-commands.ps1 واجهة الأوامر الموحدة ببارامتر -Command — والجرد الفعلي لمواصفات الجهاز المتاح سؤال مفتوح §23 ("ما مواصفات الجهاز المتاحة؟") — **يجب عدم افتراض الإجابة**.

## الاعتماديات

[معمارية الجهاز DEA-002](../workstation-architecture.md) · [متطلبات OS DERA-003](os-compatibility-requirements.md) · [سجل القرارات المفتوحة](open-decisions-register.md) (السؤالان: المواصفات المتاحة · Docker Desktop).

## معايير القبول

- **AC-02**: توثيق Workstation Requirements — الموارد الست والبرمجيات العشر بالتقسيم أعلاه.
- صفر تثبيت وصفر مواصفة نهائية بلا قياس فعلي (§26/§4.1 حرفياً).

## المراجع

1. [DERS الوثيقة الأم](ders-development-environment-requirements.md) — DERA-001.
2. [DERA-016 القرارات المفتوحة](open-decisions-register.md).
