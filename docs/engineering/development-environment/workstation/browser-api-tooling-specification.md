# مواصفة أدوات المتصفح وواجهات API (Browser & API Tooling Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة أدوات فحص المتصفح وواجهات API |
| **معرف الوثيقة** | MVB-PH11.1.2-WSA-012 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية أدوات الفحص (§14): **"توفير أدوات لفحص واجهات المستخدم وواجهات API"** — قدرات المتصفح الخمس وأدوات API المرشحة الأربع — **"يجب مراعاة إدارة API Tokens وعدم وضع Credentials داخل Collections مشتركة دون حماية"** (حرفياً).

## النطاق

التصميم — **بلا تثبيت** — الأدوات المرشحة بقراراتها المعلاة (ADR-11133) — والقدرات تربط بالفجوات المسجلة.

## التفاصيل التقنية

### المتصفح (§14 حرفياً — خمس قدرات)

| القدرة | الدليل الفعلي / الحالة |
|---|---|
| Chromium-based Browser | مرشح (Chrome/Edge) — بلا اعتماد صريح |
| Developer Tools | مضمّنة بالمتصفحات الكرومية — مرشح ضمناً |
| Responsive Testing | Device emulation بالمطور — يدعم Arabic RTL/English LTR (DERS-004) |
| Accessibility Inspection | فحص الوصولية — مرتبط بواجهات البوابات مستقبلاً |
| Network Inspection | فحص طلبات /api/v1/ — يدعم تتبع العقد |

### أدوات API المرشحة الأربع (§14 حرفياً — تقييم بلا اعتماد)

| الأداة | ملاحظة التقييم |
|---|---|
| **Bruno** | مفتوح المصدر، Collections ملفات قابلة للنسخ بالمستودع — الأقرب لفلسفة Configuration as Code |
| **Postman** | الأشهر — لكن Collections السحابية تتعارض مع حرفية Credentials المشتركة ما لم تحمَ |
| **curl** | عالمي وسكربتي — يكمل dev-commands وMakefile |
| **HTTPie** | صياغة بديهية — مرشح |

**"إدارة API Tokens وعدم وضع Credentials داخل Collections مشتركة دون حماية"** — والقاعدة البنيوية: صفر أسرار بالمستودع (متوافق §7.4: لا Secrets بWorkspace Settings) — والمتغيرات البيئية للأداة خارج Git.

### الربط بالاختبار

Browser Testing (WSA-008 القدرة السادسة) وPlaywright (مرشح — E2E فجوة DERS-004) يرتبطان بالمتصفح المرشح — وأي إطار E2E معتمد يحدد متصفح الأتمتة بقراره.

## الاعتماديات

[ADR-11133 أدوات المتصفح وAPI](../../../decisions/ADR-11133-browser-api-tooling.md) · [DERS-004 متطلبات الواجهة](../requirements/frontend-requirements.md) (FR-FE-006/008) · [خط الأساس الأمني WSA-013](workstation-security-baseline.md).

## معايير القبول

- **AC-13**: تحديد Browser & API Tools — القدرات الخمس والمرشحون الأربعة أعلاه بلا اعتماد.
- صفر تثبيت وصفر Collections مشتركة بأسرار (§23 حرفياً).

## المراجع

1. [مواصفة المحطة WSA-001](workstation-architecture-specification.md).
2. [DERS-016 قرار E2E](../requirements/open-decisions-register.md).
