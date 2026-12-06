# ADR-111812: اعتماد اختبار أمن رفع الملفات (File Upload Security Testing)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111812 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## السياق (Context)

المجالات العشرية — **"يجب تحديد سياسة منفصلة للملفات المرفوعة، مع تقييم الحاجة إلى Malware Scanning وContent Disarm and Reconstruction بحسب المخاطر"** — **والجسد الحي**: صفر Object Storage فعلي (سلف 11.1.16 المجمد) ومتطلبات §9.4 السلفية (Private by Default · Validation · Limits).

## بيان المشكلة (Problem Statement)

هل تُعتمد سياسة اختبار للملفات قبل وجود التخزين الفعلي؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (سياسة منفصلة · تقييم بحسب المخاطر) · المجالات العشرية · ST-007/ST-008 · الجسد (صفر تخزين).

## البدائل (Options Considered)

1. **Malware Scanning إلزامي فوراً** — مرفوض: الحرفية تقيّم "بحسب المخاطر" لا إلزاماً.
2. **إعداد MinIO محلياً للاختبار** — مرفوض: Object Storage مجمد بقرار سلفي (لا flip) وصفر بنية جديدة.
3. **اعتمد السياسة توثيقياً فوق متطلبات §9.4** — مقبول: السياسة جاهزة عند التفعيل.

## القرار (Decision) والمسوغة (Rationale)

اعتماد سياسة اختبار الملفات توثيقياً فوق متطلبات التخزين السلفية — والالتزام بالحرفية (تقييم Malware Scanning وCDR بحسب المخاطر عند التفعيل) — التفصيل: [../security-testing/file-security-test-specification.md](../security-testing/file-security-test-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: سياسة جاهزة مربوطة بالسلفية (Private by Default). سلبية: بلا تخزين فعلاً — الاختبار عند أول تفعيل.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا بنية جديدة — الفحص الآلي يثبت صفر Object Storage.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-testing/file-security-test-specification.md](../security-testing/file-security-test-specification.md).
