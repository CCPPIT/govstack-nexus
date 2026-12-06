# Configuration and Secrets Audit — تدقيق الإعدادات والأسرار

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تدقيق الإعدادات والأسرار (D-112309 — §12) |
| **معرف الوثيقة** | MVB-PH11.1.23-D-112309 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.23 — ضمن 11.1 |

## الغرض

توثيق تدقيق الإعدادات والأسرار — بجرد فعلي.

## النطاق

التحقق ×16 · القواعد الحرجة الخمسة · الجسد الحي.

## التفاصيل التقنية

### 1) القواعد الحرجة (§12 — الخمسة)

1. **لا تُحفظ الأسرار داخل Git.** · 2. **لا تُعرض الأسرار في Logs.** · 3. **لا تُستخدم Production Credentials في Development.** · 4. **يجب فصل صلاحيات البشر عن صلاحيات الخدمات.** · 5. **يجب أن يكون لكل Secret مالك وغرض وسياسة دورة حياة.**

### 2) الجرد الحي (أدلة مبدئية آلية)

- **القاعدة 1 حية فعلاً**: صفر *.pem/*.key/*.p12 بالمستودع (فحص آلي دائم — لا flip) و.env.example قالب صارم ("لا أسرار حقيقية هنا أبداً" — فحص آلي).
- **القاعدة 3 حية فعلاً**: فصل الإعدادات ×4 (base/development/production/testing — فحص آلي) وproduction يرفض التشغيل بغياب المتغيرات المطلوبة (سلفاً — لا flip).
- **القاعدة 4 حية سلفاً**: فصل البشر عن الخدمات بنمط PAM (لا flip) — والقاعدتان 2/5 توثيقية سلفاً ([../security/secrets-management-specification.md](../security/secrets-management-specification.md) و[../security/key-management-specification.md](../security/key-management-specification.md) — لا flip).
- إعدادات CI: ci.yml الوحيد بلا أسرار مدمجة (فحص آلي — لا mentions) — **والتدقيق الرسمي NOT PERFORMED محفوظ**.

## الاعتماديات

[../security/secrets-management-specification.md](../security/secrets-management-specification.md) — سلف الأسرار · [../governance/configuration-source-of-truth-matrix.md](../governance/configuration-source-of-truth-matrix.md) — سلف SoT · [repository-audit-report.md](repository-audit-report.md) — D-112303.

## معايير القبول

AC-10 (مراجعة Configuration and Secrets — القواعد الخمس والجسد الحي).

## المراجع

- [dependency-supply-chain-audit.md](dependency-supply-chain-audit.md) — D-112308 · [containerization-audit.md](containerization-audit.md) — D-112310 · قرار ADR-112309.
