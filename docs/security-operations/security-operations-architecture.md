# معمارية عمليات الأمن — Security Operations Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية عمليات الأمن (D-111901 — §3 و§4) |
| **معرف الوثيقة** | MVB-PH11.1.19-D-111901 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## الغرض

تصميم منظومة Security Operations متكاملة — **"الانتقال من مفهوم الأمن باعتباره مجموعة إعدادات إلى مفهوم الأمن باعتباره عملية تشغيلية مستمرة"** — والحرفية الحاكمة: **"هذا نموذج معماري مقترح، وليس وصفاً لبنية تشغيلية موجودة"** — بجرد فعلي.

## النطاق

الأهداف SOC-001..014 · النشاطات الثلاثية · الطبقات التسعية · نماذج SOC.

## التفاصيل التقنية

### 1) الأهداف والنشاطات (§2 و§3.1 — SOC-001..014 والثلاثية)

SOC-001 Continuous Monitoring · SOC-002 Centralized Logging · SOC-003 Security Event Collection · SOC-004 Threat Detection · SOC-005 Event Correlation · SOC-006 Alert Management · SOC-007 Incident Management · SOC-008 Incident Response · SOC-009 Investigation · SOC-010 Recovery · SOC-011 Forensic Readiness · SOC-012 Security Governance · SOC-013 Operational Reporting · SOC-014 Continuous Improvement — والأنشطة الثلاثة (Monitor · Detect · Respond) — والفرق عن Security Engineering (§3.2 — تصميم الضوابط مقابل مراقبتها أثناء التشغيل — اتساق سلفي: هندسة 11.1.17/11.1.18 صممت الضوابط والاختبارات — هذه المرحلة تصمم المراقبة — لا flip).

### 2) نماذج SOC والطبقات (§3.3 و§4.2 — الأربعة والتسع)

Internal SOC · Managed SOC · Hybrid SOC · Cloud-Native SOC — **"لا يعني اعتماد هذه المرحلة إنشاء مركز SOC فعلي؛ بل تصميم المتطلبات اللازمة له"** — والطبقات التسع (Telemetry · Collection · Processing · Storage · Analytics · Detection · Alerting · Incident · Reporting) بالمسؤوليات الموثقة — والمخطط الهرمي (Application/Infrastructure/Identity Events → Log Collection → Event Processing → Security Analytics → SIEM → Detection/Correlation/Threat Intelligence → Alert Management → Incident Response → Investigation/Recovery → Security Reporting).

### 3) الجسد الحي (الجرد الدقيق)

**صفر بنية SOC فعلياً** — لا SIEM ولا Collectors ولا Dashboards تشغيلية (فحص آلي — صفر wazuh/splunk/prometheus/grafana مثبتة — §30 يحظر) — والمنظومة التصورية مقابلة بالجرد الحي المحدود (compose ×1 بخمس خدمات · ci.yml الوحيد · السجلات السلفية الأمنية D-111718 · المراقبة السلفية D-111613) — والهيكل التصوري (root security/ · infrastructure/monitoring · backend/shared/telemetry · governance/monitoring-policies — §25) **لا يُنشأ** ("مقترح للتنظيم، ولا يعني إنشاء أي ملفات أو مجلدات حالياً" — حرفياً).

## الاعتماديات

[../security/security-logging-specification.md](../security/security-logging-specification.md) — D-111718 سلفاً · [../security-testing/security-testing-strategy.md](../security-testing/security-testing-strategy.md) — D-111801 · قرار ADR-111903.

## معايير القبول

AC-01 (توثيق Security Operations Architecture) — هذه الوثيقة · SOC-001..014 بالجدول.

## المراجع

- [../engineering/infrastructure/infrastructure-monitoring-strategy.md](../engineering/infrastructure/infrastructure-monitoring-strategy.md) — D-111613 سلفاً · [security-monitoring-specification.md](security-monitoring-specification.md) — D-111902 · قرار ADR-111901.
