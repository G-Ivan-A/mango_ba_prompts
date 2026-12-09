---
status: draft
version: 0.34
updated: 2026-12-09
ai-generated: true
type: register
scope: governance
related_issues:
  - "https://github.com/G-Ivan-A/mango_ba_prompts/issues/101"
  - "https://github.com/G-Ivan-A/mango_ba_prompts/issues/107"
  - "https://github.com/G-Ivan-A/mango_ba_prompts/issues/109"
  - "https://github.com/G-Ivan-A/mango_ba_prompts/issues/387"
  - "https://github.com/G-Ivan-A/mango_ba_prompts/issues/409"
  - "https://github.com/G-Ivan-A/mango_ba_prompts/issues/413"
  - "https://github.com/G-Ivan-A/mango_ba_prompts/issues/411"
  - "https://github.com/G-Ivan-A/mango_ba_prompts/issues/415"
  - "https://github.com/G-Ivan-A/mango_ba_prompts/issues/417"
  - "https://github.com/G-Ivan-A/mango_ba_prompts/issues/420"
  - "https://github.com/G-Ivan-A/mango_ba_prompts/issues/434"
  - "https://github.com/G-Ivan-A/mango_ba_prompts/issues/454"
  - "https://github.com/G-Ivan-A/mango_ba_prompts/issues/505"
  - "https://github.com/G-Ivan-A/mango_ba_prompts/issues/458"
  - "https://github.com/G-Ivan-A/mango_ba_prompts/issues/466"
  - "https://github.com/G-Ivan-A/mango_ba_prompts/issues/470"
  - "https://github.com/G-Ivan-A/mango_ba_prompts/issues/490"
  - "https://github.com/G-Ivan-A/mango_ba_prompts/issues/492"
  - "https://github.com/G-Ivan-A/mango-ba-ai-runtime/issues/25"
  - "https://github.com/G-Ivan-A/mango_ba_prompts/issues/506"
related_artifacts:
  - "docs/rfc/2026-06-rfc-process.md"
  - "standards/prompt-debugging-process.md"
  - "pr-ops/sync-matrix-2026-06-17.md"
  - "docs/analysis/experiment-1027-analysis.md"
  - "docs/audit/audit-contracts-2026-06-17.md"
  - "runs/2026/RUN-0010/outputs/analysis-bcreq-1025-2026-06-17.md"
  - "docs/rfc/2026-06-prompt-improvement-bcreq-1025-proposal.md"
  - "docs/rfc/2026-06-prompt-improvement-multichannel-proposal.md"
  - "docs/rfc/2026-10-bcreq-meta-standards.md"
  - "docs/rfc/2026-10-repository-modernization.md"
  - "docs/rfc/2026-10-bcreq-run-lessons-pipeline.md"
  - "docs/rfc/2026-10-ba-automation-strategy.md"
  - "docs/analysis/2026-10-31-industry-practice-check.md"
  - "docs/rfc/2026-10-standards-page.md"
  - "docs/analysis/2026-10-31-standards-page-review.md"
  - "docs/rfc/2026-11-runtime-product-catalog-golden-set.md"
  - "docs/rfc/2026-11-bcreq-prompts-publication-roadmap.md"
  - "docs/rfc/2026-11-bcreq-machine-run-baseline.md"
  - "docs/rfc/2026-11-ttz-feasibility-flow.md"
  - "docs/rfc/2026-11-bcreq-step-format.md"
  - "docs/rfc/2026-11-runtime-universal-agent-context.md"
  - "docs/rfc/2026-11-runtime-ide-orchestrator.md"
  - "docs/adr/2026-11-adr-020-ide-orchestrator-runtime.md"
  - "docs/audit/2026-11-26-runtime-stage2-ide-readiness.md"
---

# Реестр RFC (живой документ)

> **Что это.** Единый список предложений изменить промпты или governance-контракты.
> Каждый RFC движется по статусам и **не удаляется** из реестра (rejected остаётся
> с причиной). Общий процесс — в [`docs/rfc/2026-06-rfc-process.md`](2026-06-rfc-process.md)
> (интеграция жизненного цикла знаний Хаба); детализация для промптов — в
> [`standards/prompt-debugging-process.md`](../../standards/prompt-debugging-process.md).

## Статусы

```
proposed → in-review → accepted  → implemented
                     ↘ rejected
```

| Статус | Значение | Кто переводит |
| --- | --- | --- |
| `proposed` | оформлен, ждёт рассмотрения | автор RFC |
| `in-review` | рассматривается пользователем | пользователь |
| `accepted` | принят к реализации | **только пользователь** |
| `rejected` | отклонён (с причиной) | **только пользователь** |
| `implemented` | внесён, связан с PR | исполнитель после merge |

## Открытые RFC по промптам (источник: эксперимент 1027, issue #101)

Все правки ниже — **предложения** из разбора
[`docs/analysis/experiment-1027-analysis.md`](../analysis/experiment-1027-analysis.md).
Промпты в PR #102 **не изменены** (остаются v0.1); записи ждут инициативы
пользователя (часть 3 процесса).

| RFC | Промпт(ы) | Суть предложения | Источник-сигнал | Тип версии | Статус | PR реализации |
| --- | --- | --- | --- | --- | --- | --- |
| RFC-1027-P1 | `glossary-context-understanding-stepwise.md`, `…-oneshot.md` | Явный запрос документации/БЗ + правило «документация = верификация As-Is, не источник скоупа» (H1) | анализ 1027 §H1; прогон 1027 | Minor | `proposed` | — |
| RFC-1027-P2 | `fr-documentation-stepwise.md`, `…-oneshot.md` | Читаемость 4.x.1 (анти-канцелярит с примером), явный субъект 4.x, явная реконструкция US/UC (H2 + позитив) | анализ 1027 §H2 | Minor | `proposed` | — |
| RFC-1027-P3 | `constraints-documentation-oneshot.md` | Канонический текст 6.1.1–6.1.3 (как в stepwise) (H3) | анализ 1027 §H3 | Minor | `proposed` | — |
| RFC-1027-P4 | `constraints-documentation-oneshot.md`, `…-stepwise.md` | Фильтр против ограничений, описывающих текущее поведение или дублирующих ФТ; смягчение квоты «4-6» (H4) | анализ 1027 §H4 | Minor | `proposed` | — |
| RFC-1027-P5 | `fr-documentation-stepwise.md` | Сверка каждого ФТ с фактами As-Is/документацией в Шаге 4 (доп. находка) | анализ 1027 §доп. находка | Minor | `proposed` | — |

## Открытые RFC по контрактам (источник: аудит контрактов 2026-06-17)

Правки в сами governance-контракты тоже идут через RFC — тот же порядок, что и
для промптов.

| RFC | Документ | Суть предложения | Источник-сигнал | Статус | PR реализации |
| --- | --- | --- | --- | --- | --- |
| RFC-GOV-D4 | `AI_GOVERNANCE.md` | В Capability Boundaries уточнить, что изменение существующего промпта идёт через процесс отладки (ссылка) | аудит контрактов §Д4 | `proposed` | — |
| RFC-GOV-D5 | `CONTRIBUTING.md` | Дополнить «Временный workflow промптов» разделом про изменение существующих (не только создание) | аудит контрактов §Д5 | `proposed` | — |
| RFC-GOV-D6 | `standards/experiment-log-standard.md` | Добавить оговорку «эксперимент ≠ право на правку без RFC» | аудит контрактов §Д6 | `proposed` | — |

## Открытые RFC синхронизации с Хабом (источник: issue #105, sync-matrix 2026-06-17)

Предложения сверить контракты спока с Хабом
([`sync-matrix-2026-06-17.md`](../../pr-ops/sync-matrix-2026-06-17.md)). Контракты спока в
PR #105 **не изменены** — сверка и правка идут только после решения пользователя.

| RFC | Контракт Mango | С чем сверять (Хаб, snapshot 6ddffdf) | Суть предложения | Статус | PR реализации |
| --- | --- | --- | --- | --- | --- |
| RFC-SYNC-004 | ADR #004 (таксономия операций) | PR #246 `methodology-research-and-proposals.md` | согласовать набор 13 операций ↔ Knowledge Areas BABOK Хаба | `proposed` | — |
| RFC-SYNC-005 | ADR #005 (нейминг) | `standards/file-naming.md` | совместить нейминг файлов-стандартов с правилом Хаба | `proposed` | — |
| RFC-SYNC-007 | ADR #007 (БЗ) | PR #242 `research-memory-source-intelligence.md` | ввести модель Knowledge Object (Tier 2) поверх формата цитирования | `proposed` | — |
| RFC-SYNC-008 | ADR #008 (отраслевые) | `external-knowledge-integration.md` | согласовать tier-модель и Base Registry / Local Extension | `proposed` | — |
| RFC-SYNC-PR | `standards/prompt-standard.md` | `executable-contract-standard.md` | маркировка `executable: true` для исполнимых промптов | `proposed` | — |
| RFC-SYNC-PT | `standards/pattern-standard.md` | `executable-documentation-standard.md` | атомизация практик (graph-of-practices) | `proposed` | — |
| RFC-SYNC-IW | issue-процесс | `standards/issue-workflow.md` | принять ли 7 статусов задач Хаба | `proposed` | — |

## Открытые RFC передачи знаний в Хаб (источник: issue #105, ФТ-5)

Уникальные практики Mango (нет аналогов в Хабе) — предложения к переносу по
обратному потоку спок → Хаб. Документы передачи — в
[`knowledge-transfer-to-hub/`](knowledge-transfer-to-hub/).

| RFC | Практика Mango | Документ / RFC в Хаб | Статус | Реализация |
| --- | --- | --- | --- | --- |
| RFC-HUB-001 | Онтология БА (#003), таксономия (#004), BCREQ (#009), Pages UX (#010) | [`2026-06-rfc-to-hub-001-knowledge-transfer.md`](2026-06-rfc-to-hub-001-knowledge-transfer.md) | `proposed` | — |
| RFC-HUB-002 | Процесс отладки промптов | [`2026-06-rfc-to-hub-002-prompt-debugging-process.md`](2026-06-rfc-to-hub-002-prompt-debugging-process.md) | `proposed` | — |

## Открытые RFC по промптам (источник: эксперимент BCREQ-1025, issue #107)

Правки ниже — **предложения** из разбора
[`runs/2026/RUN-0010/outputs/analysis-bcreq-1025-2026-06-17.md`](../../runs/2026/RUN-0010/outputs/analysis-bcreq-1025-2026-06-17.md).
Промпты **не изменены** (остаются v0.1); записи ждут инициативы пользователя.
Полный RFC: [`docs/rfc/2026-06-prompt-improvement-bcreq-1025-proposal.md`](2026-06-prompt-improvement-bcreq-1025-proposal.md).

| RFC | Промпт(ы) | Суть предложения | Источник-сигнал | Тип версии | Статус | PR реализации |
| --- | --- | --- | --- | --- | --- | --- |
| RFC-1025-P1 | `glossary-context-understanding-stepwise.md` | Явный запрос архитектурных компонентов/связок на Шаге 0 (паттерн Б5). **#413:** фиксированная пара продуктов не отражает 7 доменов и 43 Capability таксономии; обобщить до паттерна «слой настройки и слой исполнения по каждой затронутой Capability» (C05), передано в [#411](https://github.com/G-Ivan-A/mango_ba_prompts/issues/411) | анализ BCREQ-1025 §2.2 Б5 | Minor | `proposed` | — |
| RFC-1025-P2 | `fr-documentation-stepwise.md` | Явная матрица ролей + фиксация архитектурных границ в суммаризации Шага 1 (паттерны Б1+Б4) | анализ BCREQ-1025 §2.2 Б4, §2.3 Б1 | Minor | `proposed` | — |
| RFC-1025-P3 | `fr-documentation-stepwise.md` | Пример-эталон стиля 4.x.1 (анти-канцелярит); усиление RFC-1027-P2 (паттерн Б3) | анализ BCREQ-1025 §2.1 Б3 | Minor | `proposed` | — |
| RFC-1025-P4 | `fr-documentation-stepwise.md` | Явный запрет на 4-й уровень иерархии + правило раскладки многоусловных требований (паттерн Б2) | анализ BCREQ-1025 §2.1 Б2 | Minor | `proposed` | — |
| RFC-1025-P5 | `constraints-documentation-stepwise.md` | Явный запрос архитектурных связок и границ между компонентами на Шаге 1 (паттерн Б5) | анализ BCREQ-1025 §2.2 Б5 | Minor | `proposed` | — |

## Открытые RFC по промптам (источник: эксперимент «Многоканальная нагрузка агента», issue #109)

Правки ниже — **предложения** из разбора
[`runs/2026/RUN-0011/logs/experiment-log.md`](../../runs/2026/RUN-0011/logs/experiment-log.md).
Промпты **не изменены** (остаются v0.1); записи ждут инициативы пользователя.
Полный RFC: [`docs/rfc/2026-06-prompt-improvement-multichannel-proposal.md`](2026-06-prompt-improvement-multichannel-proposal.md).

| RFC | Промпт(ы) | Суть предложения | Источник-сигнал | Тип версии | Статус | PR реализации |
| --- | --- | --- | --- | --- | --- | --- |
| RFC-MCH-P1 | `glossary-context-understanding-stepwise.md` | Явная фиксация архитектурного слоя (ЛК ВАТС vs КЦ) в ШАГ 0 (повтор Б1/Б5). **#413:** фиксированная пара продуктов не отражает 7 доменов и 43 Capability таксономии; обобщить до паттерна «слой настройки и слой исполнения по каждой затронутой Capability» (C05), передано в [#411](https://github.com/G-Ivan-A/mango_ba_prompts/issues/411) | эксперимент #109 §М1 | Minor | `proposed` | — |
| RFC-MCH-P2 | цепочка `understanding` (glossary↔questions) | Под-шаг/промпт «нормализация требования» (атомы + боль/решение + первичный gap) | эксперимент #109 §М2 | Minor | `proposed` | — |
| RFC-MCH-P3 | `technical-details-solution-design-stepwise.md` (+ новый `options-*`) | Отдельный промпт «early-options» (варианты доработки, Раздел 3) отдельно от Раздела 7 | эксперимент #109 §М3 | Major | `proposed` | — |

## Инициированные изменения мета-стандартов BCREQ (источник: issue #387)

Изменения применены в новых draft-артефактах PR #389 (карт-бланш Creative-режима
issue #387). Существующие стандарты и контракты **не изменены**: правки к ним ждут
решения пользователя. Путь отката каждого RFC — в RFC-документе
[`2026-10-bcreq-meta-standards.md`](2026-10-bcreq-meta-standards.md).

| RFC | Документ | Суть предложения | Источник-сигнал | Статус | PR реализации |
| --- | --- | --- | --- | --- | --- |
| [RFC-387-01](2026-10-bcreq-meta-standards.md#rfc-387-01) | `standards/prompt-standard.md` | Семантика режимов stepwise / oneshot; режимонезависимый промпт помечается `oneshot`; напоминание конституции в каждом промпте кроме Промпта 0 | issue #387, чат р. 796 (Ч-44…Ч-47) | `proposed` | — |
| [RFC-387-02](2026-10-bcreq-meta-standards.md#rfc-387-02) | структура 2.1–2.14 (предложение БА) | Пространство шагов `Ш-`, слияния файлов М1–М4, шаг Ш-В «валидация второй ролью» | аудит Задачи 1 Н7, Н8; чат р. 778 (Ч-35) | `proposed` | — |
| [RFC-387-03](2026-10-bcreq-meta-standards.md#rfc-387-03) | `docs/analysis/2026-10-20-bcreq-fr-section-prompts.md` (О8, О10) | Индустриальная практика — отдельным блоком «Рекомендация — на решение БА»; исключение О10 для 5 L2 | issue #387; чат р. 748, 796 (Ч-08, Ч-38) | `proposed` | — |
| [RFC-387-04](2026-10-bcreq-meta-standards.md#rfc-387-04) | `standards/bcreq-process-standard.md` | Ссылка на контракт стадий и гейтов; таблица «П1–П6 ↔ стадия» | чат р. 746 (Ч-01…Ч-03, Ч-51…Ч-53) | `proposed` | — |
| [RFC-387-05](2026-10-bcreq-meta-standards.md#rfc-387-05) | состав разделов 2 и 8 (issue #387) | Подразделы ＋2.5 «Продукты и стейкхолдеры», ＋8.4 «Реестр вопросов Заказчику», ＋8.5 «Журнал решений» | чат р. 746, 748 (Ч-08, Ч-55) | `proposed` | — |
| [RFC-387-06](2026-10-bcreq-meta-standards.md#rfc-387-06) | стили разделов (issue #387) | Раздел 4 — бюрократический стиль; короткий — 2, 5 L1, 6 (канон issue, расхождение с чатом) | чат р. 764 (Ч-29, Ч-30) | `proposed` | — |
| [RFC-387-07](2026-10-bcreq-meta-standards.md#rfc-387-07) | `docs/analysis/2026-10-20-bcreq-fr-section-prompts.md` (А2.4) | Ограничения платформы и версий — в 2.4.2 для новых задач; 6.2 — внешние ограничения решения | чат р. 760 (Ч-27) | `proposed` | — |

## Модернизация репозитория (источник: issue #409)

RFC [`2026-10-repository-modernization.md`](2026-10-repository-modernization.md)
v0.3 выносит на согласование десять решений. После решений владельца
изменения выполняются задачами T-01…T-09 из
[реестра задач](../analysis/2026-10-31-follow-up-tasks.md). В v0.4 (#413)
владелец принял DEC-05; DEC-02, DEC-05 и DEC-08 реализованы в PR #414.

| RFC | Документ | Суть предложения | Источник-сигнал | Статус | PR реализации |
| --- | --- | --- | --- | --- | --- |
| [RFC-409-DEC-01](2026-10-repository-modernization.md#dec-01-статус-репозитория-в-экосистеме-f-01-f-11) | Статус в экосистеме Хаба | Гибрид: спица — практика этапа 1 и сайт, `mango-ba-ai-runtime` — исполнение этапов 2–4 | [аудит #409](../audit/2026-10-31-repository-audit.md#реестр-находок) F-01, F-11 | `proposed` | — |
| [RFC-409-DEC-02](2026-10-repository-modernization.md#dec-02-замена-границ-263-f-03-f-14) | Границы #263, валидатор #263 | [ADR-017](../adr/2026-10-adr-017-four-stages-n8n-orchestration.md) заменяет границы #263; валидатор изменён в том же PR | [аудит #409](../audit/2026-10-31-repository-audit.md#реестр-находок) F-03, F-14 | `implemented` | [#414](https://github.com/G-Ivan-A/mango_ba_prompts/pull/414) |
| [RFC-409-DEC-03](2026-10-repository-modernization.md#dec-03-видимость-f-05) | Видимость репозитория | Public до решения по ADR-009 Хаба | [аудит #409](../audit/2026-10-31-repository-audit.md#реестр-находок) F-05 | `proposed` | — |
| [RFC-409-DEC-04](2026-10-repository-modernization.md#dec-04-роль-mango-ba-ai-runtime-f-04) | Роль runtime | Runtime — исполнение и KB; спица — практика и сайт | [аудит #409](../audit/2026-10-31-repository-audit.md#реестр-находок) F-04 | `proposed` | — |
| [RFC-409-DEC-05](2026-10-repository-modernization.md#dec-05-роль-n8n-на-этапе-3-f-07) | Этап 3 | n8n — оркестратор этапа 3; риски Хаба — требования к потокам ([ADR-017](../adr/2026-10-adr-017-four-stages-n8n-orchestration.md), решение владельца в #413) | [аудит #409](../audit/2026-10-31-repository-audit.md#реестр-находок) F-07 | `implemented` | [#414](https://github.com/G-Ivan-A/mango_ba_prompts/pull/414) |
| [RFC-409-DEC-06](2026-10-repository-modernization.md#dec-06-ssot-пакета-этапа-2-f-06) | ADR-016, пакет этапа 2 | Пакет Хаба — источник сборки, runtime — место установки, ADR-016 — профиль применения | [аудит #409](../audit/2026-10-31-repository-audit.md#реестр-находок) F-06 | `proposed` | — |
| [RFC-409-DEC-07](2026-10-repository-modernization.md#dec-07-архетип-и-среда-f-08) | `AGENTS.md`, `.hub-profile.json` | `archetype: B`, `environment: local` | [аудит #409](../audit/2026-10-31-repository-audit.md#реестр-находок) F-08 | `proposed` | — |
| [RFC-409-DEC-08](2026-10-repository-modernization.md#dec-08-размещение-четырёх-документов-f-02) | Четыре стратегических документа | `docs/vision.md`, `docs/concept.md`, `docs/architecture.md`, `docs/roadmap.md` (на сайте — после принятия DEC-11, отдельной задачей) | [аудит #409](../audit/2026-10-31-repository-audit.md#реестр-находок) F-02 | `implemented` | [#414](https://github.com/G-Ivan-A/mango_ba_prompts/pull/414) |
| [RFC-409-DEC-09](2026-10-repository-modernization.md#dec-09-политика-разметки-истории-f-10-f-16) | Разметка истории | Правило каталога и блок перехода; `.archive/` — только `superseded` с преемником | [аудит #409](../audit/2026-10-31-repository-audit.md#реестр-находок) F-10, F-16 | `proposed` | — |
| [RFC-409-DEC-10](2026-10-repository-modernization.md#dec-10-вывод-локального-kb-конвейера-f-12) | KB-конвейер | Депрекация после проверки потребителей; `kb/` остаётся на месте | [аудит #409](../audit/2026-10-31-repository-audit.md#реестр-находок) F-12 | `proposed` | — |
| [RFC-409-DEC-11](2026-10-repository-modernization.md#dec-11-структура-сайта-413) | Структура сайта | О проекте (видение, концепция, архитектура, roadmap), Каталог (только промпты), Стандарты (структура документа BCREQ), Процессы и Дашборд без изменений; правки сайта — отдельными задачами после принятия | указание владельца в PR #414 | `proposed` | — |

## Уроки прогонов в конвейере промптов (источник: issue #411)

RFC [`2026-10-bcreq-run-lessons-pipeline.md`](2026-10-bcreq-run-lessons-pipeline.md) v0.1 выносит на согласование двенадцать решений. Этап 1
(реестр уроков, генератор, golden set, рубрика, прогон RUN-0079) реализован в
PR #412; промпты, классы, сайт и процесс БА не изменены и меняются отдельными задачами после принятия RFC/ADR, по [ADR-017](../adr/2026-10-adr-017-run-lessons-ssot.md) и ждёт
утверждения DEC-411-01. Изменения замороженных контрактов (DEC-411-02,
-08, -10) не выполнены.

| RFC | Документ | Суть предложения | Источник-сигнал | Статус | PR реализации |
| --- | --- | --- | --- | --- | --- |
| [RFC-411-DEC-01](2026-10-bcreq-run-lessons-pipeline.md#dec-411-01-утвердить-adr-017-реестр-уроков--ssot) | ADR-017, `standards/bcreq-lessons/` | Реестр уроков — единственный источник правил «как делать и как не делать»; блоки промптов генерируются | [отчёт #411](../analysis/2026-10-31-bcreq-pipeline-run-experience-review.md) | `proposed` | PR #412 (реализация этапа 1) |
| [RFC-411-DEC-02](2026-10-bcreq-run-lessons-pipeline.md#dec-411-02-четыре-поля-контракта-прогона) | `standards/runs-contract-standard.md` | Поля `prompt_ref`, `lessons[]`, `golden_promotion`, `ba_reviewed` для новых прогонов | [отчёт #411](../analysis/2026-10-31-bcreq-pipeline-run-experience-review.md) | `proposed` | — |
| [RFC-411-DEC-03](2026-10-bcreq-run-lessons-pipeline.md#dec-411-03-единый-словарь-кодов-ошибок) | Реестры ошибок новых прогонов | Коды ошибок — ID уроков; локальные коды только с колонкой «урок» | [отчёт #411](../analysis/2026-10-31-bcreq-pipeline-run-experience-review.md) | `proposed` | — |
| [RFC-411-DEC-04](2026-10-bcreq-run-lessons-pipeline.md#dec-411-04-порог-приёмки-по-golden-set) | Рубрика этапа 1 | Порог: ядро 11 из 11; полный набор не ниже 90% по K1–K3; K5 без исключений | [отчёт #411](../analysis/2026-10-31-bcreq-pipeline-run-experience-review.md) | `proposed` | — |
| [RFC-411-DEC-05](2026-10-bcreq-run-lessons-pipeline.md#dec-411-05-урок-l-42-канонические-пункты-раздела-6) | Стандарт раздела 6 | Вернуть или отклонить канонические пункты раздела 6 | [отчёт #411](../analysis/2026-10-31-bcreq-pipeline-run-experience-review.md) | `proposed` | — |
| [RFC-411-DEC-06](2026-10-bcreq-run-lessons-pipeline.md#dec-411-06-бюджет-токенов-промптов-этапа-1) | `prompts/bcreq-*.md` | Полные блоки уроков на этапе 1; сокращение только по данным прогонов | [отчёт #411](../analysis/2026-10-31-bcreq-pipeline-run-experience-review.md) | `proposed` | — |
| [RFC-411-DEC-07](2026-10-bcreq-run-lessons-pipeline.md#dec-411-07-39-классов--цель-этапов-23) | `standards/bcreq-manual-classes/` | Общий шаблон в один файл, переименование ID классов, явные правила 17 ослабленных уроков | [отчёт #411](../analysis/2026-10-31-bcreq-pipeline-run-experience-review.md) | `proposed` | — |
| [RFC-411-DEC-08](2026-10-bcreq-run-lessons-pipeline.md#dec-411-08-восстановить-контракт-жизненного-цикла-эталонов) | Контракт эталонов | Восстановить утраченный контракт Golden Examples и сверить с контрактом evals | [отчёт #411](../analysis/2026-10-31-bcreq-pipeline-run-experience-review.md) | `proposed` | — |
| [RFC-411-DEC-09](2026-10-bcreq-run-lessons-pipeline.md#dec-411-09-правило-сессии-п-9-и-его-проверка) | Клиент этапа 2 | Клиент сам подставляет правила сессии из 8.5 в каждый запрос | [отчёт #411](../analysis/2026-10-31-bcreq-pipeline-run-experience-review.md) | `proposed` | — |
| [RFC-411-DEC-10](2026-10-bcreq-run-lessons-pipeline.md#dec-411-10-навигация-readme-промптов-и-стандартов) | `prompts/README.md`, `standards/README.md` | Ссылки на реестр уроков при обновлении базового снимка | [отчёт #411](../analysis/2026-10-31-bcreq-pipeline-run-experience-review.md) | `proposed` | — |
| [RFC-411-DEC-11](2026-10-bcreq-run-lessons-pipeline.md#dec-411-11-поправки-к-rfc-модернизации-репозитория) | RFC модернизации | Цикл качества промптов в критериях выхода этапов, исправления путей и DoD | [отчёт #411](../analysis/2026-10-31-bcreq-pipeline-run-experience-review.md) | `proposed` | — |
| [RFC-411-DEC-12](2026-10-bcreq-run-lessons-pipeline.md#dec-411-12-метаданные-adr-015) | ADR-015 | Исправить `decision-type` | [отчёт #411](../analysis/2026-10-31-bcreq-pipeline-run-experience-review.md) | `proposed` | — |

## Стратегия автоматизации БА команды крупных клиентов (источник: issue #415)

RFC [`2026-10-ba-automation-strategy.md`](2026-10-ba-automation-strategy.md) собирает видение, концепцию, архитектуру и
дорожную карту в одном документе для руководителей разработки и маркетинга.
Версия 0.1 (PR #416) вынесла на согласование восемь решений. Владелец принял
документ в [#417](https://github.com/G-Ivan-A/mango_ba_prompts/issues/417)
с исправлениями: видение и концепция — предварительно, архитектура и
дорожная карта — с исправлениями. Версия 0.2 добавила решения
DEC-415-09…12. Контрольная проверка на соответствие индустриальным
практикам ([отчёт](../analysis/2026-10-31-industry-practice-check.md))
критичных отклонений не нашла и подтвердила статус `accepted`. Её
рекомендации REC-417-01…06 — `proposed` и в RFC не внесены. Канонические
документы `docs/` меняются отдельной задачей переноса.

| RFC | Документ | Суть предложения | Источник-сигнал | Статус | PR реализации |
| --- | --- | --- | --- | --- | --- |
| [RFC-415-DEC-01](2026-10-ba-automation-strategy.md#dec-415-01) | Форма документа | RFC с четырьмя разделами; перенос в `docs/` отдельной задачей после принятия | [постановка #415](https://github.com/G-Ivan-A/mango_ba_prompts/issues/415) | `accepted` (#417) | — |
| [RFC-415-DEC-02](2026-10-ba-automation-strategy.md#dec-415-02) | Область этапов 1–4 | Команда БА крупных клиентов (КК); остальные команды — этап 5 | [постановка #415](https://github.com/G-Ivan-A/mango_ba_prompts/issues/415) | `accepted` (#417) | — |
| [RFC-415-DEC-03](2026-10-ba-automation-strategy.md#dec-415-03) | Этап 2 | Агентный клиент + оценка исполнимости ТЗ заказчика; RUN-0077 — пример, не эталон | [постановка #415](https://github.com/G-Ivan-A/mango_ba_prompts/issues/415) | `accepted` (#417) | — |
| [RFC-415-DEC-04](2026-10-ba-automation-strategy.md#dec-415-04) | Этап 5 | Масштабирование на продуктовые команды и аналитиков после ворот 3, параллельно этапу 4 | [постановка #415](https://github.com/G-Ivan-A/mango_ba_prompts/issues/415) | `accepted` (#417) | — |
| [RFC-415-DEC-05](2026-10-ba-automation-strategy.md#dec-415-05) | `docs/roadmap.md` | Stage-gate + Now/Next/Later + карточка «что — зачем — как — сколько»; оценки — гипотезы | [постановка #415](https://github.com/G-Ivan-A/mango_ba_prompts/issues/415) | `accepted` (#417) | — |
| [RFC-415-DEC-06](2026-10-ba-automation-strategy.md#dec-415-06) | `docs/vision.md` | Метрики для руководства с базовой линией этапа 1 | [постановка #415](https://github.com/G-Ivan-A/mango_ba_prompts/issues/415) | `accepted` (#417) | — |
| [RFC-415-DEC-07](2026-10-ba-automation-strategy.md#dec-415-07) | Агентный клиент этапа 2 | OpenCode выбран владельцем (вариант Б, #417); квалификация ADR-016 проверяет закреплённую версию; CH-1 — переносимость правил | [постановка #415](https://github.com/G-Ivan-A/mango_ba_prompts/issues/415), [решение владельца #417](https://github.com/G-Ivan-A/mango_ba_prompts/issues/417) | `accepted` (#417) | — |
| [RFC-415-DEC-08](2026-10-ba-automation-strategy.md#dec-415-08) | Сайт, «О проекте» | Показ четырёх разделов после принятия DEC-11 | [постановка #415](https://github.com/G-Ivan-A/mango_ba_prompts/issues/415) | `accepted` (#417) | — |
| [RFC-415-DEC-09](2026-10-ba-automation-strategy.md#dec-415-09) | Этап 3 | Потоки n8n на выделенном сервере — испытательный стенд машинной оркестрации: отладка контрактов, накопление golden set | [решение владельца #417](https://github.com/G-Ivan-A/mango_ba_prompts/issues/417) | `accepted` (#417) | — |
| [RFC-415-DEC-10](2026-10-ba-automation-strategy.md#dec-415-10) | Этап 4 | Промышленное решение без n8n: процессы в коде на Python под управлением исполнителя процессов (runner); способ разработки — в начале этапа 4 | [решение владельца #417](https://github.com/G-Ivan-A/mango_ba_prompts/issues/417) | `accepted` (#417) | — |
| [RFC-415-DEC-11](2026-10-ba-automation-strategy.md#dec-415-11) | Витрина | Сайт GitHub Pages на этапах 1–3; решение о портале для БА — параллельно на этапе 3 | [решение владельца #417](https://github.com/G-Ivan-A/mango_ba_prompts/issues/417) | `accepted` (#417) | — |
| [RFC-415-DEC-12](2026-10-ba-automation-strategy.md#dec-415-12) | Пересмотр решений | Пересмотр по итогам промышленной или тестовой эксплуатации при переходе этапа или по требованию владельца | [решение владельца #417](https://github.com/G-Ivan-A/mango_ba_prompts/issues/417) | `accepted` (#417) | — |

### Рекомендации контрольной проверки (источник: issue #417)

Отчёт — [`docs/analysis/2026-10-31-industry-practice-check.md`](../analysis/2026-10-31-industry-practice-check.md).
Рекомендации некритичны, в RFC не внесены и ждут решения владельца.

| RFC | Документ | Суть предложения | Источник-сигнал | Статус | PR реализации |
| --- | --- | --- | --- | --- | --- |
| [REC-417-01](../analysis/2026-10-31-industry-practice-check.md#rec-417-01) | Этап 4 | Исполнитель на зрелом движке устойчивого исполнения или библиотеке оркестрации; «строить или взять» — критерий входа этапа 4 | Temporal, 12-Factor Agents | `proposed` | — |
| [REC-417-02](../analysis/2026-10-31-industry-practice-check.md#rec-417-02) | Этап 3 | Контракты процессов и прогон golden set — вне n8n | Spec-driven development | `proposed` | — |
| [REC-417-03](../analysis/2026-10-31-industry-practice-check.md#rec-417-03) | Этап 2, оценка ТЗ | Защита от prompt injection через документы заказчика; кейсы-ловушки в golden set | OWASP LLM01:2025 | `proposed` | — |
| [REC-417-04](../analysis/2026-10-31-industry-practice-check.md#rec-417-04) | Этапы 3–4 | Трассировка вызовов модели по OpenTelemetry GenAI вместе с `runs/` | OpenTelemetry GenAI | `proposed` | — |
| [REC-417-05](../analysis/2026-10-31-industry-practice-check.md#rec-417-05) | Контур качества | Калибровка оценщика-модели по оценкам человека | Anthropic: evals | `proposed` | — |
| [REC-417-06](../analysis/2026-10-31-industry-practice-check.md#rec-417-06) | Этап 2 | Пакет правил в открытых форматах `SKILL.md` и `AGENTS.md` | OpenCode Agent Skills, AGENTS.md | `proposed` | — |

## Стандарт документа на сайте: страница «Стандарты» (источник: issue #420)

RFC [`2026-10-standards-page.md`](2026-10-standards-page.md) v0.2 предлагает
структуру страницы «Стандарты» и зон сайта по итогам ревью владельца: введение
со структурой документа, единый шаблон карточки, основания глоссария со
справочником D0, практику прогонов для разделов 3–5. Доказательства —
[анализ #420](../analysis/2026-10-31-standards-page-review.md) и
[ревью 13 рисков](../analysis/2026-11-01-standards-page-risk-review.md). Сайт и
стандарты меняются отдельной задачей после принятия. Варианты, отозванные
автором в v0.2, остаются в строках со статусом `proposed`: отклонять их может
только владелец.

| RFC | Документ | Суть предложения | Источник-сигнал | Статус | PR реализации |
| --- | --- | --- | --- | --- | --- |
| [RFC-420-DEC-01](2026-10-standards-page.md#dec-420-01) | Страница «Стандарты», верх (v0.2) | H1 «BCREQ — стандарт бизнес-спецификации на доработку системы», одна вводная фраза, «Введение. Структура документа» — перечень разделов и подразделов с коротким комментарием. Вариант v0.1 («Коротко», «Заказчику: что вы подписываете») отозван автором в v0.2, ждёт решения владельца | [постановка #420](https://github.com/G-Ivan-A/mango_ba_prompts/issues/420); [комментарий владельца](https://github.com/G-Ivan-A/mango_ba_prompts/pull/422#issuecomment-6560476938) | `proposed` | — |
| [RFC-420-DEC-02](2026-10-standards-page.md#dec-420-02) | Шаблон карточки (v0.2) | Семь блоков в одном порядке во всех карточках. Вариант v0.1 (девять блоков) отозван автором в v0.2, ждёт решения владельца | [постановка #420](https://github.com/G-Ivan-A/mango_ba_prompts/issues/420); [комментарий владельца](https://github.com/G-Ivan-A/mango_ba_prompts/pull/422#issuecomment-6560476938) | `proposed` | — |
| [RFC-420-DEC-03](2026-10-standards-page.md#dec-420-03) | Подразделы | Один подраздел — одна строка в «Составе»; в чек-листе один пункт — один подраздел | [постановка #420](https://github.com/G-Ivan-A/mango_ba_prompts/issues/420) | `proposed` | — |
| [RFC-420-DEC-04](2026-10-standards-page.md#dec-420-04) | Основания глоссария | Шесть оснований; D0 «Справочник согласованных терминов Манго» на втором месте как заглушка; меняет стандарт раздела 1 | [постановка #420](https://github.com/G-Ivan-A/mango_ba_prompts/issues/420) | `proposed` | — |
| [RFC-420-DEC-05](2026-10-standards-page.md#dec-420-05) | Правило 5±2 | Рекомендация v0.2 — правило стандарта без изменений (3–7 ФТ верхнего уровня или обоснование). Вариант v0.1 (3–7 пунктов на каждом уровне) отозван автором в v0.2, ждёт решения владельца | [постановка #420](https://github.com/G-Ivan-A/mango_ba_prompts/issues/420); [комментарий владельца](https://github.com/G-Ivan-A/mango_ba_prompts/pull/422#issuecomment-6560476938) | `proposed` | — |
| [RFC-420-DEC-06](2026-10-standards-page.md#dec-420-06) | Необходимо / достаточно | «Необходимо» по элементу, «Достаточно» по набору (ISO/IEC/IEEE 29148 §5.2.5/§5.2.6) | [постановка #420](https://github.com/G-Ivan-A/mango_ba_prompts/issues/420) | `proposed` | — |
| [RFC-420-DEC-07](2026-10-standards-page.md#dec-420-07) | Классы расхождения | На странице С0–С4, как в стандарте раздела 1, вместо S1–S3 | [постановка #420](https://github.com/G-Ivan-A/mango_ba_prompts/issues/420) | `proposed` | — |
| [RFC-420-DEC-08](2026-10-standards-page.md#dec-420-08) | Структура раздела 3 (v0.2) | Как в практике прогонов: ФТ-01, ФТ-02 … в смысловых блоках, формула BABOK; пункты раздела 5 — «5.N Название (ФТ-NN)»; НФТ — 4.1, 4.2 …. Черновики стандартов выравниваются по практике отдельной задачей | [постановка #420](https://github.com/G-Ivan-A/mango_ba_prompts/issues/420); [комментарий владельца](https://github.com/G-Ivan-A/mango_ba_prompts/pull/422#issuecomment-6560476938) | `proposed` | — |
| [RFC-420-DEC-09](2026-10-standards-page.md#dec-420-09) | Аудитории | Рекомендация v0.2 — без мета-текста; адресат назван только там, где он часть стандарта. Вариант v0.1 (пометки адресата, «Кому что читать») отозван автором в v0.2, ждёт решения владельца | [постановка #420](https://github.com/G-Ivan-A/mango_ba_prompts/issues/420); [комментарий владельца](https://github.com/G-Ivan-A/mango_ba_prompts/pull/422#issuecomment-6560476938) | `proposed` | — |
| [RFC-420-DEC-10](2026-10-standards-page.md#dec-420-10) | Внедрение | Правка `site/` и тестов сайта отдельной задачей после принятия, по прототипу site-v2 ([BL-206](../../pr-ops/backlog-repository.md#bl-206-страницы-сайта-по-rfc-420-прототип-site-v2)) | [постановка #420](https://github.com/G-Ivan-A/mango_ba_prompts/issues/420); [комментарий владельца](https://github.com/G-Ivan-A/mango_ba_prompts/pull/422#issuecomment-6560476938) | `proposed` | — |
| [RFC-420-DEC-11](2026-10-standards-page.md#dec-420-11) | Решение на Г-W | Рекомендация v0.2 — не уточнять в рамках #420. Вариант v0.1 (единогласно по зонам; меняет контракт гейтов) отозван автором в v0.2, ждёт решения владельца | [постановка #420](https://github.com/G-Ivan-A/mango_ba_prompts/issues/420); [комментарий владельца](https://github.com/G-Ivan-A/mango_ba_prompts/pull/422#issuecomment-6560476938) | `proposed` | — |
| [RFC-420-DEC-12](2026-10-standards-page.md#dec-420-12) | Измеримые критерии Г-W | Рекомендация v0.2 — как в контракте. Вариант v0.1 (пороги Г-W.2–Г-W.4) отозван автором в v0.2, ждёт решения владельца | [постановка #420](https://github.com/G-Ivan-A/mango_ba_prompts/issues/420); [комментарий владельца](https://github.com/G-Ivan-A/mango_ba_prompts/pull/422#issuecomment-6560476938) | `proposed` | — |
| [RFC-420-DEC-13](2026-10-standards-page.md#dec-420-13) | Зоны сайта и Справочник | Шесть зон: О проекте, Каталог, Стандарты, Процессы (два сворачиваемых потока), Дашборд (только цифры), Справочник терминов со ссылками со всех страниц; без мета-текста | [комментарий владельца](https://github.com/G-Ivan-A/mango_ba_prompts/pull/422#issuecomment-6560476938) | `proposed` | — |
| [RFC-420-DEC-14](2026-10-standards-page.md#dec-420-14) | Полные названия разделов | ОРР — описание разрабатываемого решения; ФДР — функциональный дизайн решения; ТС — техническая спецификация; расхождения аббревиатур и расшифровок исправляются с меткой | [комментарий владельца](https://github.com/G-Ivan-A/mango_ba_prompts/pull/422#issuecomment-6560476938) | `proposed` | — |
| [RFC-420-DEC-15](2026-10-standards-page.md#dec-420-15) | ТТЗ и ТЗ | Тендерное ТЗ принимается как есть и оценивается на исполнимость; ТЗ — результат BCREQ; стандарт ТТЗ — позже на странице «Стандарты» | [комментарий владельца](https://github.com/G-Ivan-A/mango_ba_prompts/pull/422#issuecomment-6560476938) | `proposed` | — |


## Поток BCREQ: процессы, стандарты, промпты (источник: issue #427)

RFC [`2026-11-bcreq-flow-processes-prompts.md`](2026-11-bcreq-flow-processes-prompts.md) v0.1 предлагает термин «поток» для сложносоставного
процесса получения BCREQ, процессы потока без новых процессов, набор
стандартов «по тесту» (базовый + восемь профилей), исключения для ссылок на
mango-ba-ai-runtime с заглушками, промпты по шагам потока и раздел сайта
«Процессы» в форме до 2.0.0. SSOT —
[проверка #425](../analysis/2026-11-02-bcreq-prompts-classes-standards-check.md).
Реализация — Спринт 9 бэклога
([`pr-ops/BACKLOG.md`](../../pr-ops/BACKLOG.md#спринт-9-поток-bcreq-стандарты-и-промпты-по-тесту)),
решения владельца Р-13…Р-15. Статус RFC — `accepted` (v0.3) по
[«Р-13 да»](https://github.com/G-Ivan-A/mango_ba_prompts/pull/428#issuecomment-6579261813);
DEC-427-04, 07, 08, 12 ждут Р-14 и Р-15. Поправка 0.4
([issue #430](https://github.com/G-Ivan-A/mango_ba_prompts/issues/430), PR #431) —
редакционная: определение гейта с типами `человек`, `гибрид`, `llm`, `код`
и ключевыми гейтами; статусы решений не меняются. Поправка 0.5
([issue #432](https://github.com/G-Ivan-A/mango_ba_prompts/issues/432), PR #435):
Р-14 принято — DEC-427-07, 08 → `accepted`; цель «машинные гейты, кроме
ключевых» отнесена к этапам 3–4 дорожной карты. Поправка 0.6
([issue #438](https://github.com/G-Ivan-A/mango_ba_prompts/issues/438), PR #439) —
проект, ждёт Р-15: DEC-427-04, 12 остаются `proposed`; черновики промптов
шагов (BL-156) и проект комплекта прогона (BL-157) — заготовка до ответа.

| RFC | Документ | Суть предложения | Источник-сигнал | Статус | PR реализации |
| --- | --- | --- | --- | --- | --- |
| [RFC-427-DEC-01](2026-11-bcreq-flow-processes-prompts.md#dec-427-01-термин-поток-и-цепочка-элементов) | Термин «Поток» и цепочка элементов | «Поток» (поток создания ценности, value stream) — процесс верхнего уровня, дающий один сложносоставной продукт; цепочка Поток → Процесс (подпроцессы) → Операция → Артефакт; шаг и гейт — элементы процесса, стадия — состояние артефакта; иерархия v0.1 отклонена владельцем ([ревью PR #428](https://github.com/G-Ivan-A/mango_ba_prompts/pull/428#issuecomment-6576047799)) | [постановка #427](https://github.com/G-Ivan-A/mango_ba_prompts/issues/427); [проверка #425](../analysis/2026-11-02-bcreq-prompts-classes-standards-check.md#recommendations) | `accepted` ([Р-13](https://github.com/G-Ivan-A/mango_ba_prompts/pull/428#issuecomment-6579261813)) | [PR #431](https://github.com/G-Ivan-A/mango_ba_prompts/pull/431): BL-150, поправка 0.4 (гейт) |
| [RFC-427-DEC-02](2026-11-bcreq-flow-processes-prompts.md#dec-427-02-мета-модель-не-меняется) | Мета-модель | Не меняется: поток — локальное имя процесса верхнего уровня, процессы сопоставлены L2, подпроцессы — L3-навыкам; передача в Хаб — только BL-122 по Р-12 | [постановка #427](https://github.com/G-Ivan-A/mango_ba_prompts/issues/427); [проверка #425](../analysis/2026-11-02-bcreq-prompts-classes-standards-check.md#recommendations) | `accepted` ([Р-13](https://github.com/G-Ivan-A/mango_ba_prompts/pull/428#issuecomment-6579261813)) | — |
| [RFC-427-DEC-03](2026-11-bcreq-flow-processes-prompts.md#dec-427-03-девять-процессов-потока-bcreq) | Процессы потока BCREQ | ПБ-0…ПБ-7 и ПБ-С — актуализация шагов v0.1, операций каталога и L2, без новых процессов | [постановка #427](https://github.com/G-Ivan-A/mango_ba_prompts/issues/427); [проверка #425](../analysis/2026-11-02-bcreq-prompts-classes-standards-check.md#recommendations) | `accepted` ([Р-13](https://github.com/G-Ivan-A/mango_ba_prompts/pull/428#issuecomment-6579261813)) | — |
| [RFC-427-DEC-04](2026-11-bcreq-flow-processes-prompts.md#dec-427-04-основная-линия-этапа-1--шаги-v01) | Основная линия этапа 1 | Шаги Ш-0…Ш-Р и Ш-С; 39 классов — пилот и контракты операций до BL-134 (REC-425-01) | [постановка #427](https://github.com/G-Ivan-A/mango_ba_prompts/issues/427); [проверка #425](../analysis/2026-11-02-bcreq-prompts-classes-standards-check.md#recommendations) | `accepted` ([Р-15](https://github.com/G-Ivan-A/mango_ba_prompts/pull/439#issuecomment-6630337995)) | — |
| [RFC-427-DEC-05](2026-11-bcreq-flow-processes-prompts.md#dec-427-05-набор-стандартов-базовый--восемь-профилей) | Набор стандартов | Один базовый стандарт ручного промпта BCREQ и восемь профилей; операции — сигнатуры с префиксом К-; правило #403 «классов = стандартов» заменяется | [постановка #427](https://github.com/G-Ivan-A/mango_ba_prompts/issues/427); [проверка #425](../analysis/2026-11-02-bcreq-prompts-classes-standards-check.md#recommendations) | `accepted` ([Р-13](https://github.com/G-Ivan-A/mango_ba_prompts/pull/428#issuecomment-6579261813)) | [PR #431](https://github.com/G-Ivan-A/mango_ba_prompts/pull/431): BL-153 — префикс К-, `flow_step`; [PR #435](https://github.com/G-Ivan-A/mango_ba_prompts/pull/435): BL-151, BL-152 |
| [RFC-427-DEC-06](2026-11-bcreq-flow-processes-prompts.md#dec-427-06-слово-промпт-и-словарь) | Словарь | «Промпт» — копируемый текст шага; «контракт» — сигнатура операции и контракты состояния и гейтов; «стандарт» — правила сборки и проверки | [постановка #427](https://github.com/G-Ivan-A/mango_ba_prompts/issues/427); [проверка #425](../analysis/2026-11-02-bcreq-prompts-classes-standards-check.md#recommendations) | `accepted` ([Р-13](https://github.com/G-Ivan-A/mango_ba_prompts/pull/428#issuecomment-6579261813)) | — |
| [RFC-427-DEC-07](2026-11-bcreq-flow-processes-prompts.md#dec-427-07-режим-по-тесту) | Режим «по тесту» | Стандарты и промпты Спринта 9 — пробная редакция до ADR; golden set RUN-0079 — нижняя граница | [постановка #427](https://github.com/G-Ivan-A/mango_ba_prompts/issues/427); [проверка #425](../analysis/2026-11-02-bcreq-prompts-classes-standards-check.md#recommendations) | `accepted` ([Р-14](https://github.com/G-Ivan-A/mango_ba_prompts/issues/432)) | [PR #435](https://github.com/G-Ivan-A/mango_ba_prompts/pull/435): BL-151, BL-152 — [базовый стандарт](../../standards/bcreq-prompt-base-standard.md) и [профили](../../standards/bcreq-prompt-profiles.md) «по тесту» |
| [RFC-427-DEC-08](2026-11-bcreq-flow-processes-prompts.md#dec-427-08-техдолг-обратного-согласования) | Техдолг обратного согласования | S-009 и BL-158: один ADR принимает стандарты «по тесту» по итогам прогонов | [постановка #427](https://github.com/G-Ivan-A/mango_ba_prompts/issues/427); [проверка #425](../analysis/2026-11-02-bcreq-prompts-classes-standards-check.md#recommendations) | `accepted` ([Р-14](https://github.com/G-Ivan-A/mango_ba_prompts/issues/432)) | — (BL-158 ждёт триггера) |
| [RFC-427-DEC-09](2026-11-bcreq-flow-processes-prompts.md#dec-427-09-исключения-ссылки-на-runtime) | Ссылки на runtime | Только по перечню И-1…И-8 и требованиям ТС-1…ТС-7; база знаний обязательна; ссылки по SHA | [постановка #427](https://github.com/G-Ivan-A/mango_ba_prompts/issues/427); [проверка #425](../analysis/2026-11-02-bcreq-prompts-classes-standards-check.md#recommendations) | `accepted` ([Р-13](https://github.com/G-Ivan-A/mango_ba_prompts/pull/428#issuecomment-6579261813)) | [PR #431](https://github.com/G-Ivan-A/mango_ba_prompts/pull/431): BL-154 — [реестр справочников](../../standards/bcreq-runtime-references.md) |
| [RFC-427-DEC-10](2026-11-bcreq-flow-processes-prompts.md#dec-427-10-заглушки-и-задачи-на-недостающие-справочники) | Заглушки | Где справочника runtime нет — блок заглушки и задача BL-155 | [постановка #427](https://github.com/G-Ivan-A/mango_ba_prompts/issues/427); [проверка #425](../analysis/2026-11-02-bcreq-prompts-classes-standards-check.md#recommendations) | `accepted` ([Р-13](https://github.com/G-Ivan-A/mango_ba_prompts/pull/428#issuecomment-6579261813)) | [PR #431](https://github.com/G-Ivan-A/mango_ba_prompts/pull/431): BL-155 — заглушки З-1…З-4, задачи РТ-1…РТ-4 |
| [RFC-427-DEC-11](2026-11-bcreq-flow-processes-prompts.md#dec-427-11-промпты-по-процессам) | Промпты по процессам | 11 файлов промптов на 12 шагов и Ш-С из стандартов «по тесту»; в `prompts/` — только не хуже базовой линии golden set | [постановка #427](https://github.com/G-Ivan-A/mango_ba_prompts/issues/427); [проверка #425](../analysis/2026-11-02-bcreq-prompts-classes-standards-check.md#recommendations) | `accepted` ([Р-13](https://github.com/G-Ivan-A/mango_ba_prompts/pull/428#issuecomment-6579261813)) | — |
| [RFC-427-DEC-12](2026-11-bcreq-flow-processes-prompts.md#dec-427-12-раздел-процессы-в-форме-до-200) | Раздел «Процессы» | Шаги потока по порядку с копированием промпта, «Зачем шаг» и «Варианты дальше»; не заменяет сайт 2.0.0; классы — блок «пилот» | [постановка #427](https://github.com/G-Ivan-A/mango_ba_prompts/issues/427); [проверка #425](../analysis/2026-11-02-bcreq-prompts-classes-standards-check.md#recommendations) | `accepted` ([Р-15](https://github.com/G-Ivan-A/mango_ba_prompts/pull/439#issuecomment-6630337995)) | — |
| [RFC-427-DEC-13](2026-11-bcreq-flow-processes-prompts.md#dec-427-13-уровни-таксономии-операций--техдолг-не-правка-сейчас) | Уровни таксономии операций | «Операция» означает три уровня (13 типов работы, 39 контрактов C, 31 `OP-*`); таксономию сейчас не менять — техдолг S-010 и задача BL-125 после BL-121 | [ревью владельца PR #428](https://github.com/G-Ivan-A/mango_ba_prompts/pull/428#issuecomment-6576047799); [ADR-003](../adr/003-ba-ontology.md) | `accepted` ([Р-13](https://github.com/G-Ivan-A/mango_ba_prompts/pull/428#issuecomment-6579261813)) | — |

## Задачи для runtime: каталог продуктов и golden set (источник: issue #434)

RFC [`2026-11-runtime-product-catalog-golden-set.md`](2026-11-runtime-product-catalog-golden-set.md)
v0.1 — готовые к копированию тела задач РТ-1 и РТ-3 для
`mango-ba-ai-runtime` и задачи Хаба ХАБ-1. Он описывает механизм снятия
заглушки таксономии З-1: М-1…М-6, от файла каталога до отказа на `c-in`.
Решения в RFC:

- ССОТ значений — каталог спицы `docs/taxonomy/products.json`;
- ССОТ формы — Хаб;
- новые ID: Р-17, BL-163 и BL-164.

v0.2 по комментарию владельца к PR #437 проверяет происхождение
таксономии: каталог спицы построен из классификации Хаба
`2026-05-22-classification.md` v3.0. Там же лежит индустриальный слой
(TM Forum, UNSPSC, ОКПД 2, ГОСТ/НПА). Для него заведена только задача
BL-164, `deferred (triggered)` до оценки тендерного ТЗ.

Задачи в runtime и Хабе создаёт владелец (A-08 RFC #427). Носитель
строк РТ-1…РТ-4 —
[реестр справочников](../../standards/bcreq-runtime-references.md#6-задачи-для-репозитория-runtime).

| RFC | Документ | Суть предложения | Источник-сигнал | Статус | PR реализации |
| --- | --- | --- | --- | --- | --- |
| [RFC-RT-001](2026-11-runtime-product-catalog-golden-set.md) | Каталог продуктов и golden set по классам для runtime | РТ-1: `taxonomy/mango-products.yaml` (353 узла, классы runtime у узлов, проверка smoke); ХАБ-1: `atomic_function` — id каталога, каталог в `G-mach`; РТ-3: `golden/cases-<класс>.yaml`, у случая `product_class` и `atomic_function`; решение Р-17 о каталоге в статусе `review`; поправка 0.3 — исполнение BL-163 и РТ-6 (обновление копии каталога); поправка 0.4 — исполнение BL-156а на runtime `f31dcde3`, решение по PR #17 (строгий вариант PR #21), задачи BL-165, BL-166; поправка 0.5 — исполнение BL-157б (RUN-0083, A-IN `by-test`), пробелы runtime Р-1…Р-3, тело задачи РТ-7 (компактное оглавление БЗ); поправка 0.6 — RUN-0084 и Ш-В v0.2 (BL-156б, BL-156в), разбор чатов BL-157в, РТ-7 создана (runtime #22) | [постановка #434](https://github.com/G-Ivan-A/mango_ba_prompts/issues/434); [PR #431, шаг 3](https://github.com/G-Ivan-A/mango_ba_prompts/pull/431); [issue #442](https://github.com/G-Ivan-A/mango_ba_prompts/issues/442); [issue #444](https://github.com/G-Ivan-A/mango_ba_prompts/issues/444); [issue #446](https://github.com/G-Ivan-A/mango_ba_prompts/issues/446); [issue #448](https://github.com/G-Ivan-A/mango_ba_prompts/issues/448) | `accepted` | [PR #437](https://github.com/G-Ivan-A/mango_ba_prompts/pull/437), [PR #443](https://github.com/G-Ivan-A/mango_ba_prompts/pull/443), [PR #445](https://github.com/G-Ivan-A/mango_ba_prompts/pull/445), [PR #447](https://github.com/G-Ivan-A/mango_ba_prompts/pull/447), [PR #449](https://github.com/G-Ivan-A/mango_ba_prompts/pull/449) |
| [RFC-MR-001](2026-11-bcreq-machine-run-baseline.md) | Машинная база сравнения для прогона БА по задачам 1135 и 1137 | RUN-0090 и RUN-0091 — база сравнения, а не приёмка (`partial-success`, гейты `pending`, `ba_reviewed: false`); протокол сравнения с BL-157в с защитой от якоря; решения Р-МР-1…Р-МР-4; BL-170 — расхождение маршрута каталог ↔ БЗ; BL-171 — пакет правок после данных БА | [Issue #458](https://github.com/G-Ivan-A/mango_ba_prompts/issues/458) | proposed | [PR #459](https://github.com/G-Ivan-A/mango_ba_prompts/pull/459) |
| [RFC-RT-002](2026-11-runtime-universal-agent-context.md) | Универсальный агентный контекст runtime (OpenCode-first) | Аудит As-Is скриптом в runtime: Г1 подтверждена и исполнена (`a4b1377`), Г2 частично (плоский `skills/` не находит ни один клиент), Г3 подтверждена; матрица клиентов (12 строк); `AGENTS.md` — `ACCESS_GAP` и навигация БЗ каналом компиляции; зеркало `.agents/skills/<имя>/SKILL.md`; без `agents/` и адаптеров; приём SSOT #492 одной передачей с картой 334 ссылок вне передачи; решения Р-RT-1…Р-RT-9; BL-184 `DONE`, BL-191, BL-192 | [runtime #25](https://github.com/G-Ivan-A/mango-ba-ai-runtime/issues/25), [манифест #492](../contracts/ssot-stage1-handoff-manifest.md) | proposed | [PR runtime #26](https://github.com/G-Ivan-A/mango-ba-ai-runtime/pull/26): скрипт аудита, лог и сторожа в `tests/` |
| [RFC-RT-003](2026-11-runtime-ide-orchestrator.md) | IDE-слой runtime для этапа 2: оркестратор, гейты, MCP | Аудит готовности runtime к IDE (16 проверок RT на `main` `fe623c6b` и PR runtime #29): нет оркестратора, команд `/a-*`, карты гейтов, MCP, маршрута этапа 1 (исполняется RG-BCREQ-v1); ревизия #492, RFC-RT-002 (Р-RT-5 пересмотрена), BL-192, ADR-016, RFC-BCREQ-STEP-FORMAT-001 §6; разбор прогона 1143 — 56 проблем (A 19, B 16, C 21), критичны ложные допуски AIN-21 и Г-IN; оркестратор — агент OpenCode с субагентами, автономны только 14 технических шагов, журнал решений вне контекста, MCP только на чтение, песочница `work/`, миграция M0…M7 с откатом; решения Р-RT-10…Р-RT-21; [ADR-020](../adr/2026-11-adr-020-ide-orchestrator-runtime.md) `accepted`; BL-244; поправка 0.2 — решение владельца, карта гейтов `bcreq-ide-gates.json` с генератором, постановка BL-192 Э5 (раздел 11), BL-245 (M6); поправка 0.3 — постановка M2 «приём SSOT этапа 1» (раздел 12), манифест 0.2, карта ссылок (Р-RT-7 = 7а), Р-RT-22 на решении владельца, BL-246, BL-247 | [#506](https://github.com/G-Ivan-A/mango_ba_prompts/issues/506), прогон 1143 ([#505](https://github.com/G-Ivan-A/mango_ba_prompts/issues/505)); [решение владельца](https://github.com/G-Ivan-A/mango_ba_prompts/pull/508#issuecomment-7196820484) | `accepted` | [PR #508](https://github.com/G-Ivan-A/mango_ba_prompts/pull/508) (закрыт, инцидент репозитория), [PR #514](https://github.com/G-Ivan-A/mango_ba_prompts/pull/514): RFC, ADR, аудит, карта гейтов, `experiments/issue_506/`; Э5 — [PR runtime #30](https://github.com/G-Ivan-A/mango-ba-ai-runtime/pull/30); M2 — [PR #515](https://github.com/G-Ivan-A/mango_ba_prompts/pull/515), задача [runtime #31](https://github.com/G-Ivan-A/mango-ba-ai-runtime/issues/31) |

## Запуск A-IN в OpenCode (issue #517)

| RFC | Предложение | Основание | Статус | Постановка |
| --- | --- | --- | --- | --- |
| [RFC-RT-004](2026-12-runtime-a-in-source-and-completeness.md) | Ранний план источников, проверка полноты обоих маршрутов A-IN и AI FinOps в Stage 2 (Р-RT-23…26) | [Три прогона и сравнение стиля](../analysis/2026-12-09-bcreq-a-in-opencode-run-review.md), [#517](https://github.com/G-Ivan-A/mango_ba_prompts/issues/517), [решение владельца](https://github.com/G-Ivan-A/mango_ba_prompts/pull/519#issuecomment-7558068183) | `accepted`, для Р-RT-25 требуется квалификация BL-132 | [ADR-021](../adr/2026-12-adr-021-runtime-a-in-evidence-gates.md#постановка-для-runtime), [PR #519](https://github.com/G-Ivan-A/mango_ba_prompts/pull/519) |

## Публикация промптов потока BCREQ (источник: issue #454)

Роадмэп цели «промпт на сайте для каждого шага потока». Решения DEC-454-01…04
ждут ответа владельца как Р-19.

| ID | Предложение | Суть | Статус | Артефакт | Дата |
| --- | --- | --- | --- | --- | --- |
| [RFC-PUB-001](2026-11-bcreq-prompts-publication-roadmap.md) | Роадмэп закрытия потока BCREQ промптами и контрактами | Подтверждение по стадиям и 8 разделам, план закрытия, вердикт готовности от ФТ до ТЗ, параллельный трек; прод 2.5.0: относительно ветки актуальны 4 шага из 13. BL-232, BL-233, BL-234, BL-174, BL-173, Р-19, Р-20 | proposed | [Аудит покрытия](../../experiments/issue_454/audit_flow_coverage.log) | 2026-11-05 |

## Журнал изменений реестра

- **2026-06-16** — реестр создан; внесены RFC-1027-P1…P5 (промпты) и
  RFC-GOV-D4…D6 (контракты) в статусе `proposed` по итогам issue #101 / PR #102.
- **2026-06-17** — добавлены RFC-SYNC-004…IW (сверка с Хабом) и RFC-HUB-001/002
  (передача знаний в Хаб) в статусе `proposed` по итогам issue #105 (синхронизация
  контрактов с Хабом). Реестр привязан к общему [`2026-06-rfc-process.md`](2026-06-rfc-process.md).
- **2026-06-17** — добавлены RFC-1025-P1…P5 (промпты) в статусе `proposed` по
  итогам эксперимента BCREQ-1025 (issue #107). Полный анализ —
  [`runs/2026/RUN-0010/outputs/analysis-bcreq-1025-2026-06-17.md`](../../runs/2026/RUN-0010/outputs/analysis-bcreq-1025-2026-06-17.md);
  RFC-документ — [`docs/rfc/2026-06-prompt-improvement-bcreq-1025-proposal.md`](2026-06-prompt-improvement-bcreq-1025-proposal.md).
- **2026-06-18** — добавлены RFC-MCH-P1…P3 (промпты) в статусе `proposed` по
  итогам эксперимента «Многоканальная нагрузка агента» (issue #109). RFC-документ —
  [`docs/rfc/2026-06-prompt-improvement-multichannel-proposal.md`](2026-06-prompt-improvement-multichannel-proposal.md).
  P1 — повтор паттернов Б1/Б5 из BCREQ-1025 (рекомендация объединить с RFC-1025-P1).
- **2026-10-23** — добавлены RFC-387-01…07 в статусе `proposed` по итогам issue #387
  (мета-стандарты разделов BCREQ, PR #389). RFC-документ —
  [`docs/rfc/2026-10-bcreq-meta-standards.md`](2026-10-bcreq-meta-standards.md);
  решение — [ADR-012](../adr/2026-10-adr-012-bcreq-meta-standards.md).
- **2026-10-31** — добавлены RFC-409-DEC-01…10 в статусе `proposed` по итогам
  аудита issue #409 (PR #410). RFC-документ —
  [`docs/rfc/2026-10-repository-modernization.md`](2026-10-repository-modernization.md) v0.3.
- **2026-10-31** — по решению владельца в issue #413 (PR #414): RFC модернизации
  v0.4; RFC-409-DEC-02, DEC-05 (n8n — оркестратор этапа 3,
  [ADR-017](../adr/2026-10-adr-017-four-stages-n8n-orchestration.md)) и DEC-08 →
  `implemented`. RFC-MCH-P1 и RFC-1025-P1 получили пометку #413: пара
  «ЛК ВАТС / КЦ» обобщается до паттерна по Domain→Capability и передана в
  трек промптов #411; статусы не изменены. Предложения следующего шага —
  [отчёт #413](../report/2026-10-31-repository-action-plan.md).
- **2026-10-31** — добавлены RFC-411-DEC-01…12 в статусе `proposed` по итогам
  issue #411 (PR #412). RFC-документ —
  [`docs/rfc/2026-10-bcreq-run-lessons-pipeline.md`](2026-10-bcreq-run-lessons-pipeline.md) v0.1; решение —
  [ADR-017](../adr/2026-10-adr-017-run-lessons-ssot.md).
- **2026-10-31** — добавлены RFC-415-DEC-01…08 в статусе `proposed` по итогам
  issue #415 (PR #416). RFC-документ —
  [`docs/rfc/2026-10-ba-automation-strategy.md`](2026-10-ba-automation-strategy.md) v0.1.
- **2026-10-31** — по решению владельца в issue #417: RFC стратегии v0.2,
  RFC-415-DEC-01…08 → `accepted` (DEC-07 — вариант Б, OpenCode), добавлены
  RFC-415-DEC-09…12 в статусе `accepted`. Контрольная проверка на
  соответствие индустриальным практикам —
  [`docs/analysis/2026-10-31-industry-practice-check.md`](../analysis/2026-10-31-industry-practice-check.md);
  рекомендации REC-417-01…06 добавлены в статусе `proposed`.
- **2026-10-31** — добавлены RFC-420-DEC-01…12 в статусе `proposed` по итогам
  issue #420 (PR #422). RFC-документ —
  [`docs/rfc/2026-10-standards-page.md`](2026-10-standards-page.md) v0.1; анализ —
  [`docs/analysis/2026-10-31-standards-page-review.md`](../analysis/2026-10-31-standards-page-review.md).
- **2026-11-01** — по ревью владельца в PR #422: RFC #420 v0.2; строки
  RFC-420-DEC-01…12 переписаны под v0.2 (отозванные автором варианты v0.1
  сохранены в строках и ждут решения владельца), добавлены RFC-420-DEC-13…15 в
  статусе `proposed`. Ревью рисков —
  [`docs/analysis/2026-11-01-standards-page-risk-review.md`](../analysis/2026-11-01-standards-page-risk-review.md).
- **2026-11-02** — добавлены RFC-427-DEC-01…12 в статусе `proposed` по итогам
  issue #427 (PR #428). RFC-документ —
  [`docs/rfc/2026-11-bcreq-flow-processes-prompts.md`](2026-11-bcreq-flow-processes-prompts.md) v0.1; SSOT —
  [`docs/analysis/2026-11-02-bcreq-prompts-classes-standards-check.md`](../analysis/2026-11-02-bcreq-prompts-classes-standards-check.md).
- **2026-11-02** — по ревью владельца в PR #428: RFC #427 v0.2; строки
  RFC-427-DEC-01 и RFC-427-DEC-02 переписаны под цепочку Поток → Процесс →
  Операция → Артефакт (иерархия v0.1 отклонена), добавлена RFC-427-DEC-13 в
  статусе `proposed` (техдолг S-010 → BL-125).
- **2026-11-02** — по решению владельца [«Р-13 да»](https://github.com/G-Ivan-A/mango_ba_prompts/pull/428#issuecomment-6579261813)
  в PR #428: RFC #427 → `accepted` (v0.3); RFC-427-DEC-01…03, 05, 06, 09…11,
  13 → `accepted`. RFC-427-DEC-07, 08 ждут Р-14, RFC-427-DEC-04, 12 — Р-15 и
  остаются `proposed`.
- **2026-11-02** — issue #430 (PR #431): поправка 0.4 RFC #427 — гейт —
  точка решения с типом `человек` / `гибрид` / `llm` / `код`, ключевые
  гейты — человеческие ([словарь потока](../../standards/bcreq-flow-glossary.md#3-гейт-определение-типы-ключевые-гейты));
  статусы RFC-427-DEC не меняются. Перенос типов в остальные документы — BL-159.
- **2026-11-03** — PR #431 в колонке реализации RFC-427-DEC-05 (BL-153:
  ID операций `К-01…К-39`, поле `flow_step`), RFC-427-DEC-09 (BL-154: реестр
  справочников runtime по SHA) и RFC-427-DEC-10 (BL-155: заглушки и задачи для
  runtime; вставка в промпты — BL-156). Статусы не меняются до слияния.
- **2026-11-03** — issue #432 (PR #435): решение Р-14 (поручение владельца
  «решение Р-14 → BL-151 …, затем BL-152») — RFC-427-DEC-07, 08 → `accepted`;
  поправка 0.5 RFC #427. В колонке реализации RFC-427-DEC-05 и 07 — PR #435:
  базовый стандарт (BL-151) и профили (BL-152) «по тесту». Уточнение словаря:
  типы гейтов и валидаторы по этапам дорожной карты (разделы 3.7, 3.8).
- **2026-11-03** — issue #434 (PR #437): добавлен RFC-RT-001 в статусе
  `proposed` — тела задач РТ-1, РТ-3 для runtime и ХАБ-1 для Хаба, механизм
  снятия заглушки З-1. Строки РТ-1 и РТ-3 реестра справочников расширены
  (v0.2); решение Р-17 и задача BL-163 — в бэклоге.
- **2026-11-03** — issue #434 (PR #437), комментарий владельца: RFC-RT-001
  v0.2 — подраздел 3.1 «Происхождение таксономии и индустриальный слой»,
  факты Ф-16…Ф-20, риски R-9…R-11, шаги 9–10 раздела 11; задача BL-164
  (индустриальная таксономия для оценки тендерного ТЗ). Статус `proposed`.
- **2026-11-04** — issue #438 (PR #439): поправка 0.6 RFC #427 — проект,
  ждёт Р-15. Первая редакция PR записывала Р-15 как принятое по поручению
  #438; проверка готовности (`docs/analysis/2026-11-04-bl-156-157-readiness-check.md`)
  явного ответа владельца не нашла, запись возвращена. RFC-427-DEC-04, 12 —
  `proposed`; колонки реализации не меняются.
- **2026-11-04** — issue #438 (PR #439): Р-15 принято ([комментарий](https://github.com/G-Ivan-A/mango_ba_prompts/pull/439#issuecomment-6630337995)) —
  поправка 0.6 RFC #427 принята, RFC v0.6; RFC-427-DEC-04, 12 → `accepted`.
- **2026-11-04** — issue #442 (PR #443): RFC-RT-001 → `accepted` (PR #437
  слит), поправка 0.3 — раздел 12: проверка готовности, исполнение BL-163
  (реестр справочников на runtime `2db0ef51`, И-2 «Да», З-1 снята) и тело
  задачи РТ-6 — обновить копию каталога до решения Р-17.
- **2026-11-04** — issue #446 (PR #447): RFC-RT-001 v0.5, поправка 0.5 —
  раздел 14: тестовый набор A-IN по RUN-0083 (черновики «по тесту» —
  `by-test` в run kit v0.3), пробелы runtime Р-1…Р-3 и тело задачи РТ-7 —
  компактное оглавление разделов БЗ для чтения за одно обращение.
  Статус `accepted` не меняется.
- **2026-11-04** — issue #448 (PR #449): RFC-RT-001 v0.6, поправка 0.6 —
  раздел 15: замер Ш-В с одновременным контролем RUN-0084 (Р-03 принято),
  Ш-В v0.2 опубликован (BL-156б, BL-156в — `review`), BL-156г открыт;
  разбор шести выгрузок чатов БА (BL-157в), задачи BL-167, BL-168 и
  решение Р-18; РТ-7 создана владельцем (runtime #22). Статус `accepted`
  не меняется.
- **2026-11-05** — issue #450 (PR #451): RFC-RT-001 v0.7, поправка 0.7 —
  раздел 16: РТ-7 слита, Р-1 снят; BL-156г, BL-167, BL-168 по RUN-0085…0087.
  Статус `accepted` не меняется.
- **2026-11-05** — issue #464 (PR #465): RFC #427 v0.7, поправка 0.7 — шаг Ш-А, порядок сбора
  на A-IN, выход в поток CS; [ADR-019](../adr/2026-11-adr-019-bcreq-a-in-collection.md) в статусе
  `proposed`; RFC-PUB-001 v0.5 — Ш-А и новые версии в таблице покрытия.
- **2026-11-05** — issue #454 (PR #455): добавлен RFC-PUB-001 в статусе
  `proposed` — роадмэп публикации промптов, решения DEC-454-01…04 (Р-19).
  RFC-RT-001 v0.8, поправка 0.8 — раздел 17, ссылка на новый RFC. Статус
  `accepted` не меняется.
- **2026-11-05** — issue #454 (PR #455): RFC-PUB-001 v0.3 — машинная база RFC-MR-001, сверка
  текстов с комплектом 0.7, DEC-454-09; RFC-MR-001 v0.2 — ссылка на эту сверку.
- **2026-11-05** — issue #454 (PR #455): RFC-PUB-001 v0.2 по комментарию владельца —
  разделы 12–15: параллельный трек, подтверждение по стадиям, план закрытия, вердикт
  готовности; решения DEC-454-05…08 (Р-20). Статус `proposed` не меняется.
- **2026-11-05** — issue #458 (PR #459): RFC-MR-001 v0.1 `proposed` — машинная
  база сравнения RUN-0090, RUN-0091 и протокол сравнения с BL-157в. RFC-RT-001
  получает только ссылку, статус `accepted` не меняется.
- **2026-11-18** — issue #490 (PR #491): RFC-BCREQ-STEP-FORMAT-001 v0.1 `proposed` —
  цель шага, «Итог шага» и два формата шагов по разбору чата 1135-2; раздел 6 —
  перенос практики на этап 2 (OpenCode). RFC-AIN-001 v0.7 получает поправку о
  параллельном системном формате, статус `accepted` не меняется.
- **2026-11-19** — runtime issue #25 (PR runtime #26, PR #494): RFC-RT-002 v0.1
  `proposed` — аудит агентного контекста runtime, матрица клиентов, целевая
  раскладка, план приёма SSOT #492, вывод legacy и миграция с откатом; решения
  Р-RT-1…Р-RT-9. Строки RFC-RT-001 и манифеста #492 не меняются.
- **2026-11-26** — issue #505 (PR #507): RFC-BCREQ-PROMPT-DEBUG-001 v0.1
  `proposed` — отладка промптов BCREQ по прогону 1143; исполнение — BL-194
  (issue #509). Остальные строки реестра не меняются.
- **2026-11-26** — issue #506 (PR #508): RFC-RT-003 v0.1 `proposed` — аудит
  готовности runtime к IDE этапа 2, ревизия предшествующих задач, разбор
  прогона 1143 по указателю sha256, целевая структура `.opencode/`, карта
  автономных шагов и гейтов, контракт оркестратора и журнал решений, MCP
  только на чтение, миграция M0…M7; решения Р-RT-10…Р-RT-21; ADR-020
  `proposed`. Строка RFC-RT-002 не меняется; её Р-RT-5 пересматривает
  Р-RT-11.
- **2026-11-27** — issue #506 (PR #514, взамен закрытого PR #508): RFC-RT-003
  v0.2 и ADR-020 `accepted` по [решению владельца](https://github.com/G-Ivan-A/mango_ba_prompts/pull/508#issuecomment-7196820484) от 26.11;
  уточнения Р-RT-11, Р-RT-13, Р-RT-15, Р-RT-19. Добавлены карта гейтов
  `docs/ba-processes/bcreq-ide-gates.json` с генератором и постановка
  BL-192 Э5 (раздел 11); реализация — PR runtime #30. Тестовые прогоны M6 —
  BL-245. Остальные строки реестра не меняются.
- **2026-11-27** — issue #506 (PR #515): RFC-RT-003 v0.3 — раздел 12,
  постановка M2 (приём SSOT этапа 1) по комментарию владельца к PR #514.
  Манифест 0.2 (135 артефактов на `40ef5edd`), карта ссылок (Р-RT-7 = 7а),
  пробная передача без публикации; Р-RT-22 (публикация) ждёт владельца.
  Задача — [runtime #31](https://github.com/G-Ivan-A/mango-ba-ai-runtime/issues/31). Остальные строки реестра не меняются.
- **2026-11-28** — RFC-RT-003 v0.4 фиксирует приём SSOT этапа 1 (M2)
  в разделе 12.10. [PR runtime #32](https://github.com/G-Ivan-A/mango-ba-ai-runtime/pull/32)
  слит, сторож и проверка карты гейтов прошли в CI runtime.

## Поток ТТЗ (issue #466)

| RFC | Документ | Суть предложения | Источник-сигнал | Статус | PR реализации |
| --- | --- | --- | --- | --- | --- |
| [RFC-TTZ-001](2026-11-ttz-feasibility-flow.md) | ТТЗ — оценка исполнимости тендерных ТЗ | v0.2 (#470): LT-01…LT-10, оценка пробы, Р-ТТЗ-4/5. Полная постановка, 8 RUN и 4 PDF (только форма/явные комментарии БА), many-to-many внешних понятий и продуктов, мета-модель без изменения, отчётность, F1+F2, ручной пилот → автоматизация; BL-133/BL-164 и BL-176…BL-178 | [#466](https://github.com/G-Ivan-A/mango_ba_prompts/issues/466), каркас #427 | `proposed` | [PR #467](https://github.com/G-Ivan-A/mango_ba_prompts/pull/467): проект и три подраздела сайта 2.8.0; деплой ручной, не выполнен |

## Декомпозиция A-IN (issue #468)

| RFC | Суть | Статус | Реализация |
| --- | --- | --- | --- |
| [RFC-AIN-001](2026-11-a-in-decomposition.md) | 24 отдельных шага, evidence/вопросы/гипотезы до раздела 2; P01…20, S01…27, LE-01…20; v0.5 — принятие и draft реализация | `accepted` (#474) | [PR #475](https://github.com/G-Ivan-A/mango_ba_prompts/pull/475): полные контракты, адаптеры, процессы и сайт 2.8.4; BL-180 review, измерение BL-175 и деплой BL-232 открыты |
| [RFC-PROV-001](2026-11-ba-evidence-provenance.md) | Историческое предложение локального профиля provenance/evidence/feasibility; критический анализ двух aether-репозиториев | `deferred` | [Решение владельца 08.11 в PR #475](https://github.com/G-Ivan-A/mango_ba_prompts/pull/475#issuecomment-6723485929); только исследование BL-182 |

## Формат шагов и итог шага (issue #490)

| RFC | Суть | Статус | Реализация |
| --- | --- | --- | --- |
| [RFC-BCREQ-STEP-FORMAT-001](2026-11-bcreq-step-format.md) | ВП чата 1135-2 и гипотезы Г1…Г6: «Цель» в карточках, блок «Итог шага» в 38 шагах, «На согласование БА», системный формат Ш-А/Ш-1/Ш-2 параллельно AIN, «Формат шагов» вместо stepwise/oneshot; перенос на этап 2 | `proposed` | [PR #491](https://github.com/G-Ivan-A/mango_ba_prompts/pull/491): SSOT `bcreq-step-handoff.md`, черновики и сайт 2.9.0; деплой BL-232 и прогон БА открыты |

## Отладка промптов по прогону 1143 (issue #505)

| RFC | Суть | Статус | Реализация |
| --- | --- | --- | --- |
| [RFC-BCREQ-PROMPT-DEBUG-001](2026-11-bcreq-prompt-debugging-1143.md) | 16 проблем чата 1143 ([анализ](../analysis/2026-11-26-1143-chat-prompt-debugging-analysis.md)); правки 2.1–2.12: веб-доступ без ложного `ACCESS_GAP`, одна квитанция на ответ, интеграционные роли, allow гейта; общий контракт A-IN — 17 132 символа в каждой из 24 карточек, вставка контракта один раз сокращает маршрут на 67,7 %; две формы карточки и оба формата шагов; сайт, инструкции, этап 2 (OpenCode); RG-01…RG-10; решения Р-ОТЛ-1…6 | `proposed` | [PR #507](https://github.com/G-Ivan-A/mango_ba_prompts/pull/507): RUN-0096, анализ, замеры; правки промптов — BL-194 ([#509](https://github.com/G-Ivan-A/mango_ba_prompts/issues/509)) |

## Журнал переименований `docs/rfc` (issue #470)

Имена приведены к правилу `YYYY-MM-name.md`, реестр — к исключению `*-registry.md`.
Месяц взят из даты создания файла в git. Содержание файлов при переименовании не
менялось. Старые адреса со страницы `blob/main/...` и внешние ссылки на них теперь
ведут в никуда: ищите новый путь в этой таблице. Ссылки с закреплённым SHA работают
и остаются как есть.

| Старый путь | Новый путь |
| --- | --- |
| `docs/rfc/rfc-register.md` | [`docs/rfc/rfc-registry.md`](rfc-registry.md) |
| `docs/rfc/rfc-process.md` | [`docs/rfc/2026-06-rfc-process.md`](2026-06-rfc-process.md) |
| `docs/rfc/rfc-to-hub-001-knowledge-transfer.md` | [`docs/rfc/2026-06-rfc-to-hub-001-knowledge-transfer.md`](2026-06-rfc-to-hub-001-knowledge-transfer.md) |
| `docs/rfc/rfc-to-hub-002-prompt-debugging-process.md` | [`docs/rfc/2026-06-rfc-to-hub-002-prompt-debugging-process.md`](2026-06-rfc-to-hub-002-prompt-debugging-process.md) |
| `docs/rfc/prompt-improvement-bcreq-1025-proposal.md` | [`docs/rfc/2026-06-prompt-improvement-bcreq-1025-proposal.md`](2026-06-prompt-improvement-bcreq-1025-proposal.md) |
| `docs/rfc/prompt-improvement-multichannel-proposal.md` | [`docs/rfc/2026-06-prompt-improvement-multichannel-proposal.md`](2026-06-prompt-improvement-multichannel-proposal.md) |
| `docs/rfc/2026-10-bcreq-meta-standards-rfc.md` | [`docs/rfc/2026-10-bcreq-meta-standards.md`](2026-10-bcreq-meta-standards.md) |
| `docs/rfc/2026-10-standards-page-rfc.md` | [`docs/rfc/2026-10-standards-page.md`](2026-10-standards-page.md) |
| `docs/rfc/knowledge-transfer-to-hub/ba-ontology.md` | [`docs/rfc/knowledge-transfer-to-hub/2026-06-ba-ontology.md`](knowledge-transfer-to-hub/2026-06-ba-ontology.md) |
| `docs/rfc/knowledge-transfer-to-hub/bcreq-process.md` | [`docs/rfc/knowledge-transfer-to-hub/2026-06-bcreq-process.md`](knowledge-transfer-to-hub/2026-06-bcreq-process.md) |
| `docs/rfc/knowledge-transfer-to-hub/operations-taxonomy.md` | [`docs/rfc/knowledge-transfer-to-hub/2026-06-operations-taxonomy.md`](knowledge-transfer-to-hub/2026-06-operations-taxonomy.md) |
| `docs/rfc/knowledge-transfer-to-hub/pages-ux.md` | [`docs/rfc/knowledge-transfer-to-hub/2026-06-pages-ux.md`](knowledge-transfer-to-hub/2026-06-pages-ux.md) |
