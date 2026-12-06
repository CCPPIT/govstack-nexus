# مواصفات أمن الشبكات — Network Security Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | أمن الشبكات (D-111713 — §13) |
| **معرف الوثيقة** | MVB-PH11.1.17-D-111713 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## الغرض

توثيق أمن الشبكات (§13) — والحرفية الحاكمة: **"لا يتم فتح أي منفذ أو تعديل قاعدة Firewall دون مراجعة وموافقة"** — بجرد فعلي.

## النطاق

المناطق الستة · الضوابط العشرة · حوكمة Ingress/Egress.

## التفاصيل التقنية

### 1) المناطق الأمنية (§13.1 — الستة) والضوابط (§13.2 — العشرة)

Public Zone · Application Zone · Data Zone · Management Zone · Integration Zone · Monitoring Zone — والضوابط: Firewall Rules · Network Segmentation · Ingress Controls · Egress Controls · Private Network Connectivity · Secure DNS · TLS Termination · DDoS Protection · Web Application Firewall (WAF) · Network Traffic Monitoring — **متسقة حرفياً مع سلاسل السلف (التقسيم الثلاثي §7.2 وWAF الستة — D-111603/D-111604 سلف 11.1.16 — لا flip — المناطق الستة توسعة موثقة)**.

### 2) حوكمة الدخول والخروج (§13.3 — الستة) والحرفية

تحديد الخدمات المستقبِلة والكائمة على الإنترنت والوجهات المسموحة والمنافذ وقواعد المنع وإجراءات مراجعة تغييرات الشبكة — **والحرفية الحاكمة: "لا يتم فتح أي منفذ أو تعديل قاعدة Firewall دون مراجعة وموافقة"** — متسقة حرفياً مع حوكمة التغيير السلفية (§21 — D-111618 — "تتطلب هذه العمليات مراجعة واعتماداً صريحاً" وNetwork Misconfiguration خطر معلن — لا flip) وNetwork Configuration: NOT AUTHORIZED (بوابة سلف 11.1.16).

### 3) الجسد الحي (الجرد الدقيق)

ports بcompose محدودة بlocalhost الحي (سلف CON المجمدة — بلا تعديل — §28 سلفاً) وPostgreSQL غير معرّضة (متسقة حرفياً مع "لا تعرض PostgreSQL مباشرة للإنترنت" — §7.4 — D-111603) — وصفر Firewall Rules فعلية (§27: "تعديل Firewall Rules" و"تعديل Network Configuration" خارج النطاق).

## الاعتماديات

[../engineering/infrastructure/network-architecture.md](../engineering/infrastructure/network-architecture.md) — D-111603 سلفاً · [zero-trust-architecture.md](zero-trust-architecture.md) — تقليل الحركة الجانبية · قرار ADR-111714 وADR-111715.

## معايير القبول

AC-15 (توثيق Network Security Requirements) — الستة والعشرة والحرفية بالجرد.

## المراجع

- [../../infrastructure/docker/docker-compose.yml](../../infrastructure/docker/docker-compose.yml) — ports الحي · [../../infrastructure/security/](../../infrastructure/security/) — السلف · قرارا ADR-111714 وADR-111715.
