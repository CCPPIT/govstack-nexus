# سجل قرارات التحويل — Containerization ADR Register

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل قرارات التحويل (CON-015 — الخرج CON-D15 · §19) |
| **معرف الوثيقة** | MVB-PH11.1.7-CON-015 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## الغرض

تسجيل قرارات §19 الخمسة عشر (ADR-11171..11185) — **"الحالة الأولية لجميع القرارات: PROPOSED"** (حرفياً) — بحالة "Proposed — Pending Approval (بوابة §24)" — لا تعتبر معتمدة إلا بعد توثيق القرار ومراجعته والموافقة عليه.

## النطاق

السجل الحرفي للقرارات والبوابة — بالحالة والأدلة.

## التفاصيل التقنية

### سجل القرارات الخمسة عشر — الحالة الحرفية والوثائق التفصيلية

| ADR | القرار | الحالة | الوثيقة التفصيلية |
|---|---|---|---|
| ADR-11171 | Docker Runtime Strategy | **PROPOSED** | [docker-runtime-evaluation.md](docker-runtime-evaluation.md) |
| ADR-11172 | Docker Desktop vs Alternative Runtime | **PROPOSED** | [docker-runtime-evaluation.md](docker-runtime-evaluation.md) |
| ADR-11173 | WSL2 Strategy | **PROPOSED** | [windows-wsl2-compatibility.md](windows-wsl2-compatibility.md) |
| ADR-11174 | Compose Architecture | **PROPOSED** | [compose-design.md](compose-design.md) |
| ADR-11175 | Frontend Container Strategy | **PROPOSED** | [frontend-dockerfile-specification.md](frontend-dockerfile-specification.md) |
| ADR-11176 | Backend Container Strategy | **PROPOSED** | [backend-dockerfile-specification.md](backend-dockerfile-specification.md) |
| ADR-11177 | PostgreSQL Hosting Strategy | **PROPOSED** | [containerization-architecture.md](containerization-architecture.md) |
| ADR-11178 | Redis and Celery Profiles | **PROPOSED** | [compose-design.md](compose-design.md) |
| ADR-11179 | Volume and Persistence Strategy | **PROPOSED** | [volume-persistence-design.md](volume-persistence-design.md) |
| ADR-11180 | Network Architecture | **PROPOSED** | [network-design.md](network-design.md) |
| ADR-11181 | Environment Configuration | **PROPOSED** | [environment-configuration-strategy.md](environment-configuration-strategy.md) |
| ADR-11182 | Secrets Management | **PROPOSED** | [security-checklist.md](security-checklist.md) |
| ADR-11183 | Image Security Strategy | **PROPOSED** | [security-checklist.md](security-checklist.md) |
| ADR-11184 | Logging Strategy | **PROPOSED** | [containerization-architecture.md](containerization-architecture.md) |
| ADR-11185 | CI Container Build Strategy | **PROPOSED** | [ci-integration-proposal.md](ci-integration-proposal.md) |

### التوزيع والحوكمة

**PROPOSED ×15** — كل قرار بأقسامه الأحد عشر (السياق · المشكلة · المحددات · البدائل · القرار المقترح · العواقب · المخاطر · الأثر الأمني · التشغيلي · الاختبار · حالة الاعتماد) — السلسلة مستقلة عن سلاسل المراحل السابقة (1101..1120 · 11101..11115 · 11121..11136 · 1131..1139+1340..1350 · 1360..1379 · 1380..1399 · 1417..1436) — لا إعادة ترقيم ولا دمج — والتسوية المركزية: **C-38** و**D-51** ([repository-decisions.md](../../../architecture/repository/repository-decisions.md)).

## الاعتماديات

كل وثائق CON-001..014/016 · السجل المركزي · بوابة §24 (CON-016).

## معايير القبول

AC-19 (مراجعة ADRs) — الخمسة عشر بحالتهم الحرفية PROPOSED.

## المراجع

- [containerization-readiness-report.md](containerization-readiness-report.md) — CON-016 · [containerization-architecture.md](containerization-architecture.md) — CON-001.
