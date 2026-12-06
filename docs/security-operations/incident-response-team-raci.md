# فريق الاستجابة ومصفوفة المسؤوليات — Incident Response Team RACI

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | فريق الاستجابة (D-111914 — §15) |
| **معرف الوثيقة** | MVB-PH11.1.19-D-111914 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## الغرض

توثيق المسؤوليات التشغيلية لفريق الاستجابة — والحرفية الحاكمة — بجرد فعلي.

## النطاق

الأدوار العشرة · الحرفية · الجسد.

## التفاصيل التقنية

### 1) الأدوار (§15 — العشرة)

Incident Commander (قيادة الحادث) · Security Analyst (تحليل الأحداث) · Security Engineer (معالجة الضوابط) · Infrastructure Engineer (البنية التحتية) · Backend Engineer (تحليل مكونات Backend) · Database Administrator (حماية واستعادة قواعد البيانات) · IAM Administrator (إدارة هويات الوصول) · Legal / Compliance (التقييم القانوني والتنظيمي) · Communications Owner (إدارة التواصل المعتمد) · Business Owner (تقييم أثر الحادث).

### 2) الحرفية والاتساق

**"قد يجمع فريق صغير أكثر من دور، لكن يجب عدم إلغاء فصل المسؤوليات في القرارات الحساسة"** — متسقة حرفياً مع سلاسل فصل الصلاحيات السلفية (SoD بالضوابط — نمط PAM السلفي "فصل الحساب الإداري عن الحساب اليومي" — D-111707 — وApproval Owner بقرارات §23 السلفية — لا flip) — والتصعيد بأدواره الستة (§22.2 — D-111920 — لا flip).

### 3) الجسد

**صفر فريق فعلي** (الأدوار التصورية بلا أشخاص معينين — فحص آلي — والفريق "يجب تحديد" مستقبلاً — Gate 5 Incident Response Approval) — وRACI (Responsible · Accountable · Consulted · Informed) بالأدوار العشرة عبر مراحل الدورة السبعية (D-111912) — والتصعيد التنظيمي بأدواره الستة (§22.2 — D-111920 — لا flip).

## الاعتماديات

[incident-response-plan.md](incident-response-plan.md) — D-111912 · [../security/pam-specification.md](../security/pam-specification.md) — فصل الصلاحيات سلفاً · قرار ADR-111914.

## معايير القبول

AC-15 (تحديد Incident Response Roles) — العشرة بالحرفية والجسد التصوري.

## المراجع

- [security-governance-policies.md](security-governance-policies.md) — التصعيد · [incident-response-plan.md](incident-response-plan.md) — D-111912 · قرار ADR-111914.
