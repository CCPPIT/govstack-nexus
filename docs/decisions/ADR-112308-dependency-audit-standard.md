# ADR-112308: اعتماد معيار تدقيق الاعتماديات (Dependency Audit Standard)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112308 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.23 — ضمن 11.1 |

## السياق (Context)

DEP-001..010 — والجسد الحي: pnpm-lock 2946 سطراً وpyproject backend وvenv pinned exact — والسلاسل السلفية (لا flip).

## بيان المشكلة (Problem Statement)

هل تُدقق الاعتماديات بمعيار موحد؟

## محددات القرار (Decision Drivers)

DEP ×10 · الجسد الحي · سلاسل 11.1.10 السلفية · Gate 1.

## البدائل (Options Considered)

1. **تثبيت أدوات فحص فوراً** — مرفوض: "تثبيت Dependencies" حرفياً خارج النطاق §32.
2. **إهمال المعيار** — مرفوض: VAL-008 حرفياً.
3. **المعيار بالجسد الحي** — مقبول: Lockfiles والpyproject الحية أدلة فعالية.

## القرار (Decision) والمسوغة (Rationale)

اعتماد معيار تدقيق الاعتماديات (العشرية) توثيقياً — والجسد الحي أساساً — التفصيل: [../audits/dependency-supply-chain-audit.md](../audits/dependency-supply-chain-audit.md).

## العواقب الأمنية (Security Consequences)

إيجابية: سلسلة التوريد محكومة سلفاً (SBOM وScanning — لا flip). سلبية: بلا فحص أدوات فعلي.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا تثبيت.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../audits/dependency-supply-chain-audit.md](../audits/dependency-supply-chain-audit.md).
