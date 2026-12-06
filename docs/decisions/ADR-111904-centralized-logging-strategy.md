# ADR-111904: اعتماد استراتيجية السجلات المركزية (Centralized Logging Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111904 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## السياق (Context)

المصادر التسعة والفئات العشرية والمتطلبات الحادية عشرية — **"هذا نموذج بيانات توضيحي فقط، وليس سجلاً حقيقياً"** — **"منع تسجيل Passwords"** — والاتساق السلفي ("يجب منع تسجيل كلمات المرور أو Tokens أو Secrets داخل السجلات" — D-111718 — لا flip).

## بيان المشكلة (Problem Statement)

هل تُعتمد استراتيجية سجلات مركزية موحدة أم سجلات متفرقة؟

## محددات القرار (Decision Drivers)

المصادر التسعة · المتطلبات الحادية عشرية · السجلات السلفية D-111718 · خارج النطاق (لا Collectors).

## البدائل (Options Considered)

1. **إعداد Fluent Bit/Vector فوراً** — مرفوض: "إعداد Log Collectors" حرفياً خارج النطاق (§30).
2. **سجلات متفرقة لكل خدمة** — مرفوض: تكسر Correlation وتفقد الفئات الموحدة.
3. **اعتماد الاستراتيجية والمتطلبات توثيقياً** — مقبول: Schema موحد والمصادر محددة.

## القرار (Decision) والمسوغة (Rationale)

اعتماد الاستراتيجية (المصادر والفئات وSchema والمتطلبات) توثيقياً فوق السجلات السلفية — والجمع بعد الاعتماد (Gate 2) — التفصيل: [../security-operations/logging-architecture.md](../security-operations/logging-architecture.md).

## العواقب الأمنية (Security Consequences)

إيجابية: منع تسجيل الأسرار قاعدة موحدة فوق السلفية. سلبية: بلا جمع فعلي — لا سجلات مركزية.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا Collectors — السجلات السلفية كما هي.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-operations/logging-architecture.md](../security-operations/logging-architecture.md).
