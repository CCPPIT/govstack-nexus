# ADR-111315: سياسة الاحتفاظ ببيانات الاختبار (Test Data Retention)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111315 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## السياق (Context)

§19 الدورة الثمانية (Define→Generate→Validate→Load→Execute→Report→Cleanup→Reset) وRetention الخمسة (§19.2) والحرفية الحاكمة: **"يجب عدم الاحتفاظ ببيانات حساسة داخل Test Artifacts"** — والجسد: Reset الجذري الحي (:memory: تُحذف مع كل جلسة — نمط منفذ) — و§27.

## بيان المشكلة (Problem)

أي سياسة احتفاظ تُعتمد بلا تراكم؟

## محددات القرار (Decision Drivers)

الحرفية (لا حساسات بالArtifacts) · الخمسة (Temporary/CI/Failure/Performance/Synthetic Reference بسياساتها) · المطلقة السلفية (لا Cleanup على غير قاعدة الاختبار — D-111208) · §27.

## البدائل (Options)

1. **احتفاظ دائم بكل شيء** — مرفوض: Temporary Test Data "تحذف بعد الاختبار أو Session" حرفياً + Excessive Test Data (§26).
2. **حذف شامل للأدلة** — مرفوض: Failure Evidence "تحتفظ بها وفق سياسة التشخيص" — وEvidence إلزامية (§28 سلفاً).
3. **Artifacts بلا تنقيح** — مرفوض: الحرفية صريحة + "يجب إخفاء أو تنقيح البيانات الحساسة قبل إنشاء التقارير" (§21.2).

## القرار المقترح (Proposed Decision)

سياسة **الاحتفاظ-المنضبط-المنقّح**: الخمسة أنواع بسياساتها المعلنة (حذف بعد الجلسة · مدة معتمدة للCI · سياسة تشخيص للأدلة · إدارة مستقلة للأداء · إعادة توليد للمرجعية) — والتنقيح قبل التقارير والArtifacts قيد مطلق — والCleanup حصراً على بيئات الاختبار — والقرار معتمداً نمطاً عند أي بنية بيانات مستقبلية — التفصيل: [D-111316](../engineering/development-environment/testing/integration/test-data-lifecycle-policy.md).

## العواقب (Consequences)

إيجابية: لا تراكم ولا تسريب — الأدلة محفوظة بذكاء. سلبية: بلا بيانات للاحتفاظ — الإطار مستقبلي.

## المخاطر (Risks)

Excessive Test Data (§26) — "Retention and Cleanup" تعالج حرفياً.

## الأثر الأمني (Security Impact)

جوهر القرار — لا حساسات بالArtifacts.

## الأثر التشغيلي (Operational Impact)

:memory: الحي نمط Reset — لا تخزين آثار.

## الأثر على الاختبار (Testing Impact)

Evidence الحي (نتائج 22 passed) نمط التوثيق المشمول.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111316](../engineering/development-environment/testing/integration/test-data-lifecycle-policy.md).
