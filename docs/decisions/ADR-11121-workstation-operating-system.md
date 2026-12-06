# ADR-11121: نظام تشغيل محطة العمل (Workstation Operating System)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11121 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 |

## السياق (Context)

§4 حرفياً: "Windows هو نظام التشغيل المستهدف لمحطة العمل في هذا التصميم" — والبنية القائمة PowerShell-first (سكربتات ×3) وMakefile ببديل Windows الرسمي — وDevice Audit NOT PERFORMED.

## بيان المشكلة (Problem)

أي نظام تشغيل يُقرر لخط أساس المحطة، وكيف يثبت القرار دون فحص الجهاز الفعلي؟

## محددات القرار (Decision Drivers)

السياق الحالي (Windows) · البنية القائمة · Portability وCompatibility (§2) · §23 (بلا تعديل جهاز) · Device Audit المعلق.

## البدائل (Alternatives)

1. **Linux-first** — مرفوض: يخالف السياق والبنية القائمة.
2. **macOS بالتوازي** — مرفوض: بلا مستخدم مثبت.
3. **إجهاض القرار حتى الفحص** — مرفوض جزئياً: التصميم يعلو التثبيت — "المستهدف" تصفية التصميم لا الاعتماد (FINAL GOVERNANCE STATEMENT).

## القرار المقترح (Proposed Decision)

Windows نظام تشغيل المحطة المستهدف **بالتصميم** — والاعتماد الفعلي بعد Device Audit وCompatibility Review والموافقة (بوابة §24) — التفصيل: [WSA-002](../engineering/development-environment/workstation/operating-system-architecture.md).

## العواقب (Consequences)

إيجابية: تصميم متسق مع السياق القائم. سلبية: قرار معلق حتى الفحص — موثق بحالة البوابة.

## المخاطر (Risks)

تفاوت أجهزة المطورين — الملفات الأربعة (WSA-003) والفحص المعلق يعالجان.

## الأثر الأمني (Security Impact)

Device Encryption Assessment وOS Updates ضمن خط الأساس (WSA-013) — بلا تعطيل وسائل الحماية حرفياً.

## الأثر التشغيلي (Operational Impact)

واجهة الأوامر الموحدة (Makefile + dev-commands.ps1) تجعل النظام شفافاً للسير.

## الأثر على الاختبار (Testing Impact)

الأوامر الاختبارية موحدة بpackage.json — منصة-محايدة النتائج.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [WSA-002](../engineering/development-environment/workstation/operating-system-architecture.md).
