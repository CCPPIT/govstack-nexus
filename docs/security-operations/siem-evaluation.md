# تقييم منصات SIEM — SIEM Evaluation Document

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تقييم SIEM (D-111906 — §9) |
| **معرف الوثيقة** | MVB-PH11.1.19-D-111906 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## الغرض

توثيق تقييم منصات SIEM المرشحة — والحرفيتان الحاكمتان — بجرد فعلي.

## النطاق

المسؤوليات الثمانية · المرشحون الخمسة · المعايير العشرية.

## التفاصيل التقنية

### 1) المسؤوليات (§9.1 — الثمانية)

Centralized Security Event Collection · Log Search · Event Correlation · Detection Rules · Alert Generation · Incident Investigation · Security Reporting · Compliance Evidence Support.

### 2) المرشحون (§9.2 — الخمسة) والحرفية الأولى

| Platform | Category |
|---|---|
| Wazuh | Open-source Security Monitoring |
| Elastic Security | Security Analytics and SIEM |
| Splunk Enterprise Security | Enterprise SIEM |
| Microsoft Sentinel | Cloud-native SIEM |
| Google Security Operations | Cloud Security Operations |

— **"اختيار المنصة يعتمد على التكلفة، وحجم الأحداث، ومكان استضافة البيانات، والقدرات التشغيلية، ومتطلبات سيادة البيانات الحكومية"** — متسقة حرفياً مع سلاسل Data Sovereignty السلفية ("لا يجوز افتراض أن سياسة أمنية واحدة مناسبة لكل دولة" — §20.3 — D-111720 — لا flip) وCloud السلفي ("لا يوجد مزود معتمد حالياً" — D-111607 — لا flip).

### 3) المعايير (§9.3 — العشرة) والحرفية الثانية والجسد

Data Ingestion · Search and Analytics · Detection Engineering · Integration Support · Retention · Data Residency · Access Control · Scalability · Operational Complexity · TCO — **"SIEM Selection Status: PENDING APPROVAL"** — **والجسد الحي**: **صفر SIEM مثبتة** (فحص آلي — صفر wazuh/splunk/sentinel/elasticsearch بالحزمة — §30 "شراء SIEM" و"نشر Wazuh أو Splunk أو Sentinel" محظوران حرفياً) — والاتساق السلفي (SIEM ضمن الضوابط العشرة — D-111414 — وSIEM Selection السلفي — D-111613 "بحسب Hosting Strategy" — لا flip).

## الاعتماديات

[security-monitoring-specification.md](security-monitoring-specification.md) — D-111902 · [detection-engineering-specification.md](detection-engineering-specification.md) — D-111907 · قرار ADR-111907.

## معايير القبول

AC-07 (تقييم SIEM Options) — الثمانية والخمسة والعشرة بالحرفيتين والجسد الصفري.

## المراجع

- [../security/cspm-assessment.md](../security/cspm-assessment.md) — نمط التقييم السلفي · [detection-rules-catalog.md](detection-rules-catalog.md) — D-111908 · قرار ADR-111907.
