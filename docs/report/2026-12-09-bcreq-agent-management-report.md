---
status: draft
version: 0.1
updated: 2026-12-09
type: report
ai-generated: true
source: "https://github.com/G-Ivan-A/mango_ba_prompts/issues/518"
---

# Подготовка клиентского ИИ-агента BCREQ

Май — декабрь 2026 года, срез на 9 декабря. Бизнес-аналитик далее обозначен как БА.

## Что получила команда

**Насколько быстрее выполняются задачи? Нет инфо.** Подготовлен клиентский
слой для OpenCode, а размер текста полного маршрута в компактном варианте
комплекта 2.9.6 сократился на **63,65 %**. Это замер объёма промптов в
репозитории. Сопоставимых замеров трудозатрат БА при ручной работе,
в чате и с оркестратором пока нет.
[Замер комплекта](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/experiments/issue_509/measure.py) ·
[Разбор прогонов](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/analysis/2026-12-09-bcreq-a-in-opencode-run-review.md#4-ai-finops-по-экспортам) ·
[План пилота M6](https://github.com/G-Ivan-A/mango_ba_prompts/blob/main/pr-ops/backlog-repository.md#bl-245-тестовые-прогоны-процессов-этапа-1-в-ide-m6).

**Этап 1, чат.** БА вручную переносит промпты, материалы и результаты между
шагами и принимает решения в контрольных точках (гейтах). Так выполнен
1143. Этап дал рабочий маршрут BCREQ и примеры ошибок доступа, передачи
состояния и согласования, по которым уточнили требования к агенту.
[Маршрут этапа 1](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/ba-processes/bcreq-manual-process.md) ·
[Разбор 1143](https://github.com/G-Ivan-A/mango_ba_prompts/pull/507) ·
[Решение по IDE-слою](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/adr/2026-11-adr-020-ide-orchestrator-runtime.md).

**Этап 2, агент на рабочем месте БА.** Оркестратор ведёт маршрут,
передаёт состояние и выполняет технические шаги. БА принимает явные
решения на гейтах. Слой OpenCode и первая поставка нормативных материалов
готовы. Приёмочные сценарии без модели и с заглушкой подтверждают
работоспособность инфраструктуры. Сквозные модельные прогоны этого
слоя ждут M6. Создание методологии, маршрута, правил и проверок —
разовая инвестиция в тиражируемый клиентский комплект. Возможная экономия
относится к каждому последующему выполнению задачи за вычетом времени
согласований, доработок и сопровождения.
[Концепция](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/concept.md) ·
[Клиентский слой](https://github.com/G-Ivan-A/mango-ba-ai-runtime/pull/30) ·
[Приём нормативных материалов](https://github.com/G-Ivan-A/mango-ba-ai-runtime/pull/32).

## Хронология

СПЛИТ ведёт методологию и результаты прогонов в спице, а клиентское исполнение
и базу знаний — в runtime. ОПС даёт рамку управления и уровни L1–L4.
БИЛД указан в постановке как соседнее направление (GRA и быстрые деплои).
Оценка эффекта ниже относится к BCREQ в клиентском runtime.
[Спица](https://github.com/G-Ivan-A/mango_ba_prompts) ·
[Runtime](https://github.com/G-Ivan-A/mango-ba-ai-runtime) ·
[Видение ОПС / Хаба](https://github.com/G-Ivan-A/hybrid-Intelligence-lab/blob/8d2441914160470d95939254f6a877e076dd0ce2/docs/vision.md#связь-l1-l4) ·
[БИЛД / AetherOrbis](https://github.com/G-Ivan-A/aether-orbis) ·
[Границы #518](https://github.com/G-Ivan-A/mango_ba_prompts/issues/518).

| Когда | Что было сделано и где проверить |
| --- | --- |
| Май | В Хабе собрали ранние промпты (поколение v1) и сценарии самопроверки, началась подготовка выделения проекта Манго. [Манифест миграции](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/pr-ops/migration-manifest.md#L61-L70) · [Самопроверка от 26.05](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/runs/2026/RUN-0005/outputs/prompts-selftest-2026-05-26.md). |
| Июнь | В спице оформили библиотеку промптов, стандарт формирования BCREQ и контракт записи прогонов. [ADR-009](https://github.com/G-Ivan-A/mango_ba_prompts/blob/1885f7d57d993505e74077bfe632e2f4061fe01e/docs/adr/009-bcreq-formation-process.md) · [Постановка #123](https://github.com/G-Ivan-A/mango_ba_prompts/issues/123). |
| Июль | Проверяли промпты на бизнес-задачах. Например, довели требования задачи 1069 до артефакта RUN-0012. [PR #262](https://github.com/G-Ivan-A/mango_ba_prompts/pull/262) · [Хронология требований](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/analysis/2026-10-31-requirements-evolution.md). |
| Август | Накопили корпус прогонов, стандартизировали фиксацию и выделили репозиторий будущего runtime. [Аудит прогонов](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/analysis/2026-10-31-bcreq-pipeline-run-experience-review.md) · [Хронология требований](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/analysis/2026-10-31-requirements-evolution.md). |
| Сентябрь | По постановке #518 начался переход к поколению v2 и подготовка клиентского проекта. Артефакты подтверждают испытания новых подходов, перенос базы знаний в runtime и подготовку OpenCode в Хабе. Дата выпуска единого комплекта «v2» — нет инфо. [#518](https://github.com/G-Ivan-A/mango_ba_prompts/issues/518) · [A/B-разбор моделей #354](https://github.com/G-Ivan-A/mango_ba_prompts/pull/354) · [Перенос БЗ #362](https://github.com/G-Ivan-A/mango_ba_prompts/pull/362) · [Подготовка пакета OpenCode в Хабе](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/analysis/2026-10-31-requirements-evolution.md#L132-L142). |
| Октябрь | Перестроили работу вокруг фаз A-IN → A-CORE → A-WORK → A-RELEASE. Сайт стал рабочей инструкцией чат-этапа. Выбрали OpenCode как клиент этапа 2. [Эволюция требований](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/analysis/2026-10-31-requirements-evolution.md#хронология-фаз) · [Выбор клиента, PR #406](https://github.com/G-Ivan-A/mango_ba_prompts/pull/406) · [План этапов, PR #414](https://github.com/G-Ivan-A/mango_ba_prompts/pull/414). |
| Ноябрь, чат | Стандарт чистоты v1.4.5 убрал приватные ссылки, лексику кейсов и служебный балласт, аудит по итоговым правилам **4 724 → 0**. Согласованы «Каталог» и «Процессы», утверждён маршрут BL-230 v0.3. Навигацию проверили 13 сценариями маршрута и Playwright. [Стандарт](https://github.com/G-Ivan-A/mango_ba_prompts/blob/af5b34da80b9f7e08623c6af4bccf972a02150f6/standards/bcreq-prompt-purity.md) · [#495](https://github.com/G-Ivan-A/mango_ba_prompts/issues/495) / [PR #497](https://github.com/G-Ivan-A/mango_ba_prompts/pull/497) · [#500](https://github.com/G-Ivan-A/mango_ba_prompts/issues/500) / [PR #501](https://github.com/G-Ivan-A/mango_ba_prompts/pull/501) / [PR #504](https://github.com/G-Ivan-A/mango_ba_prompts/pull/504) · [#502](https://github.com/G-Ivan-A/mango_ba_prompts/issues/502) / [PR #503](https://github.com/G-Ivan-A/mango_ba_prompts/pull/503) · [Проверки 2.9.6](https://github.com/G-Ivan-A/mango_ba_prompts/pull/513). |
| Ноябрь, отладка | RUN-0096 дал 16 групп проблем промптов и RFC отладки. Отдельная классификация того же чата для IDE выделила 56 проблем шагов: 19 исправляются в среде (A), 16 в промптах (B), 21 требует обоих изменений (C). Критические П-1143-38 и П-1143-44 — ложные допуски AIN-21 и Г-IN. BL-194 подготовил пакет 2.9.6 и контракт A-IN 0.5. Повторяемый контракт с якорями **515 184 → 34 232 символа (−93,36 %)**, маршрут **755 729 → 274 729 (−63,65 %)**. [#505](https://github.com/G-Ivan-A/mango_ba_prompts/issues/505) / [PR #507](https://github.com/G-Ivan-A/mango_ba_prompts/pull/507) · [RFC отладки](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/rfc/2026-11-bcreq-prompt-debugging-1143.md) · [Аудит 56 проблем](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/audit/2026-11-26-runtime-stage2-ide-readiness.md) · [PR #513](https://github.com/G-Ivan-A/mango_ba_prompts/pull/513) · [Скрипт замера](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/experiments/issue_509/measure.py). |
| 26–28 ноября, IDE | Приняты RFC-RT-003 v0.2 (Р-RT-10…21) и ADR-020 с картой гейтов. M1 (BL-192 Э1/Э2/Э4) дал `AGENTS.md` 0.8, зеркало навыков и smoke OpenCode V1/V2. M3 (Э5) дал оркестратор, двух субагентов, четыре команды, права клиента и журнал решений. M2 принят 28.11 по Р-RT-22: манифест 0.2 на `40ef5edd` (SHA-256 `fa25616f…7ea8`), 135 артефактов, карта из 211 ссылок (26 файлов → 95 целей вне поставки). Сверка копии по SHA-256 и `test_map_matches_the_layer` прошли в runtime. [PR #514](https://github.com/G-Ivan-A/mango_ba_prompts/pull/514) · [PR #515](https://github.com/G-Ivan-A/mango_ba_prompts/pull/515) / [#516](https://github.com/G-Ivan-A/mango_ba_prompts/pull/516) · [Манифест](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/contracts/ssot-stage1-handoff-manifest.json) · [Карта ссылок](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/contracts/ssot-stage1-link-map.json) · [Runtime #29](https://github.com/G-Ivan-A/mango-ba-ai-runtime/pull/29) / [#30](https://github.com/G-Ivan-A/mango-ba-ai-runtime/pull/30) / [#31](https://github.com/G-Ivan-A/mango-ba-ai-runtime/issues/31) / [#32](https://github.com/G-Ivan-A/mango-ba-ai-runtime/pull/32). |
| 1–9 декабря | После приёма M2 открыта подготовка M4–M6. Разобраны три чат-прогона A-IN. Их ошибки легли в предложение RFC-RT-004 о раннем согласовании источников и проверке полноты. Решение владельца по предложению и сквозной пилот ещё впереди. [Бэклог](https://github.com/G-Ivan-A/mango_ba_prompts/blob/main/pr-ops/BACKLOG.md#ide-слой-runtime-для-этапа-2-issue-506) · [PR #519](https://github.com/G-Ivan-A/mango_ba_prompts/pull/519). |

## Метрики и проверка гипотез

| Прогон | Что есть в источниках | Что осталось неизвестным |
| --- | --- | --- |
| **1143 / RUN-0096** | 8 145 строк, 34 маркера завершения (один в рассуждении), 27 разных шагов по маркерам, шесть шагов с повторами по маркерам. 12 замечаний БА выделены для отладки. По оценке RFC, около 36 % ходов БА были без решения. Два ложных допуска. [Счётчики](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/runs/2026/RUN-0096/inputs/chat-1143-metrics.md) · [Метаданные](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/runs/2026/RUN-0096/metadata.yaml) · [Базовая линия RFC-RT-003](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/rfc/2026-11-runtime-ide-orchestrator.md#L612-L615). | Время, токены и стоимость — **нет инфо**. В стенограмме недостаточно данных для разбивки времени по видам работы. [Журнал](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/runs/2026/RUN-0096/logs/experiment-log.md). |
| **1135-2 / RUN-0095** | 66 реплик, календарное окно 11,6 ч, 3 105 194 входных и 84 486 выходных токенов. [Метаданные](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/runs/2026/RUN-0095/metadata.yaml). | Активное время БА, время отладки, стоимость — **нет инфо**. |
| **A/B/C из #517**, целые ветки | 121 / 67 / 136 ходов БА. Условные активные окна **16,2 / 7,4 / 12,2 ч**. Токены вход/выход **51,62 млн / 516,7 тыс.** (117 из 121 ответов), **14,48 млн / 300,5 тыс.** (66 из 67), **30,57 млн / 398,6 тыс.** (133 из 136). Эпизоды повторной проверки контекста и источников — как минимум 2 / 2 / 3. [Таблица и методика](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/analysis/2026-12-09-bcreq-a-in-opencode-run-review.md#4-ai-finops-по-экспортам). | Окно — сумма интервалов между сообщениями до 30 минут включительно, с паузами. Токены — суммы последних доступных `usage` на ход. Отдельное время БА и модели, детализация вызовов для сверки счёта, подтверждённая стоимость — **нет инфо**. |
| **1065 / RUN-0020**, июль | 78 реплик, 14 эпизодов, 15,52 млн входных / 130,4 тыс. выходных токенов. БА оценил работу в «полдня». [Журнал](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/runs/2026/RUN-0020/logs/experiment-log.md#метрики-прогона-из-экспорта). | «Полдня» — самооценка работы с чатом. Хронометраж ручной задачи, доля отладки и стоимость — **нет инфо**. |

1. **Отладка отняла больше времени, чем ручное выполнение.** Гипотеза остаётся
   открытой. Для 1143 нет хронометража, а данные других чатов относятся к
   другим кейсам и включают ожидание. Для проверки нужны время отладки
   отдельно и ручной замер сопоставимой задачи с теми же условиями приёмки.
   [Журнал RUN-0096](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/runs/2026/RUN-0096/logs/experiment-log.md) ·
   [Сравнимость исторических замеров](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/analysis/2026-12-09-bcreq-a-in-opencode-run-review.md#4-ai-finops-по-экспортам).
2. **Большая часть времени уходит на комментарии при досборе доказательств.**
   Возвраты к источникам видны во всех трёх чатах #517. Замечания 1143
   охватывают также формат, переходы и правки текста. Доля времени на
   каждый вид работы — **нет инфо**. Число возвратов и доля ходов без
   решения помогают выбрать, что измерять, но не дают долю времени.
   [Замечания 1143](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/analysis/2026-11-26-1143-chat-prompt-debugging-analysis.md#5-замечания-ба-для-отладки--куда-ушли) ·
   [Возвраты и гейты #517](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/analysis/2026-12-09-bcreq-a-in-opencode-run-review.md#4-ai-finops-по-экспортам).

## Прогноз эффекта агента

От OpenCode ожидаем **меньше ручных передач и повторных запросов к БА,
меньше ошибочных переходов и меньше активного времени БА на принятый
результат**. Оркестратор выполняет технические шаги, использует локальные
версии источников после M4/M5 и открывает следующий этап по
зарегистрированному решению. Ожидание согласования и стоимость повторных
вызовов могут поглотить выигрыш. M6 даст оценку времени и стоимости на
кейс. Для оценки окупаемости также понадобятся затраты на подготовку
клиентского комплекта и ожидаемое число задач. Целевой ноль для ходов
БА без решения, ложных допусков и остановок
`BLOCKED` без указания источника задан в бэклоге как условие проверки.
[RFC-RT-003](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/rfc/2026-11-runtime-ide-orchestrator.md) ·
[BL-245](https://github.com/G-Ivan-A/mango_ba_prompts/blob/main/pr-ops/backlog-repository.md#bl-245-тестовые-прогоны-процессов-этапа-1-в-ide-m6).

| Индустриальная практика | Что проверить у нас |
| --- | --- |
| **SemiAnalysis, AgentX v1.0, август.** Медианы длин входа и выхода запроса — 142 тыс. и 444 токена (отношение медиан около 320:1). Субагенты были в 175 из 393 сессий (около 44 %). | Раздельно измерять повторный контекст, кэш и вклад каждого субагента. [AgentX](https://inferencex.semianalysis.com/blog/agentx-inferencexv3-does-cuda-moat). |
| **DX, Q3 2026, 500+ компаний.** Сложностно-взвешенная пропускная способность TrueThroughput выросла на 75,5 % за четыре квартала. В выборке Q3 первое ревью при высокой генерации ИИ-кода ждут на 105 % дольше, чем при низкой. | Измерять ожидание гейтов и срок до окончательной приёмки отдельно от скорости подготовки. [DX Q3](https://getdx.com/report/state-of-ai-impact-in-engineering-q3-report/). |
| **Faros AI, сентябрь, 22 000 разработчиков в 4 000 командах.** Средний размер PR вырос на 71,8 %, время на этапе QA — на 300,6 % в наблюдаемой выборке. | Проверить, сколько работы после генерации переходит к БА и рецензенту, и удерживать критерии полноты на том же уровне. [Faros AI, The Speed Trap](https://www.faros.ai/blog/ai-speed-trap-takeaways). |
| **shady2k, Хабр, декабрь.** Практика автора связывает стоимость с принятым изменением, применяет каскад моделей по сложности и изолирует параллельные агентские сессии. | Запускать пилот в песочнице с бюджетом на кейс и отдельно сравнить влияние модели, повторов и дополнительного ревью на стоимость принятого результата. [Статья на Хабре](https://habr.com/ru/articles/1115646/). |

AgentX изучает нагрузку на модели, DX и Faros — процессы разработки.
Эти наблюдения задают вопросы для пилота. Числовые эффекты для BCREQ
появятся после замеров на собственных кейсах.
[Программа M6](https://github.com/G-Ivan-A/mango_ba_prompts/blob/main/pr-ops/backlog-repository.md#bl-245-тестовые-прогоны-процессов-этапа-1-в-ide-m6).

## План на ближайший месяц

| Направление | Действие и признак готовности |
| --- | --- |
| **M4 · ссылки** | Запустить работу по Р-RT-17 после M2. Слой сборки runtime должен разрешать закреплённые ссылки в локальные пути. Связанная BL-190 обновляет ссылки класса (б) в исходных промптах спицы и проходит эталонный набор. Приёмка слоя — ноль удалённых URL в собранных навыках. [M4 и Р-RT-17](https://github.com/G-Ivan-A/mango_ba_prompts/blob/main/docs/rfc/2026-11-runtime-ide-orchestrator.md#8-миграция-и-откат-фт-4) · [BL-190](https://github.com/G-Ivan-A/mango_ba_prompts/blob/main/pr-ops/backlog-ba-model.md#bl-190-замена-ссылок-б-в-текстах-промптов-на-runtime). |
| **M5 · закреплённые версии** | Параллельно закрепить SHA справочников И-11/И-12, снять З-5 и проверить комплект (BL-242). Подготовить поставку конституции по SHA и проверку доступа. Для запуска BL-243 нужна отдельная команда владельца. [Реестр](https://github.com/G-Ivan-A/mango_ba_prompts/blob/main/standards/bcreq-runtime-references.md#1-закреплённый-срез) · [BL-242](https://github.com/G-Ivan-A/mango_ba_prompts/blob/main/pr-ops/backlog-repository.md#bl-242-слияние-pr-runtime-и-закрепление-sha-справочников-и-11-и-12) · [BL-243](https://github.com/G-Ivan-A/mango_ba_prompts/blob/main/pr-ops/backlog-repository.md#bl-243-транспорт-конституции-для-шагов-a-in-ш-0-в-чате-или-контракт-runtime-по-sha). |
| **M6 · пилот в IDE** | Пока идут M4/M5, согласовать одинаковые критерии приёмки, кейсы, способ замера и лимит расходов. После выполнения M4/M5 и разрешения владельца прогнать A-IN…A-RELEASE на закреплённой версии OpenCode в песочнице на кейсах без клиентских данных. Сравнить агент, чат и полностью ручной вариант на одинаковых входах. Оценить допуски, возвраты, полноту и принятие результатов. [Кейсы runtime #28](https://github.com/G-Ivan-A/mango-ba-ai-runtime/pull/28) · [BL-245](https://github.com/G-Ivan-A/mango_ba_prompts/blob/main/pr-ops/backlog-repository.md#bl-245-тестовые-прогоны-процессов-этапа-1-в-ide-m6). |

**AI FinOps для M6.** До старта записать обезличенный ID кейса, режим,
редакции материалов, клиента и модели, критерии приёмки и бюджет.
В журнале прогона размечать отдельно активные минуты БА (включая транспорт,
досбор источников, отладку и решения), время модели, ожидание гейтов и
полное время до приёмки. Считать обращения к БА, возвраты с причинами и
принятые результаты. Для каждого вызова записывать его ID, поставщика, модель и роль агента,
входные, выходные и кэшированные токены. Для оплачиваемых вызовов
добавлять фактическую сумму и валюту из учёта поставщика. Сверять вызовы со счётом,
включать расходы неудачных попыток в стоимость принятого результата
и показывать покрытие измерений. Если счёта или хронометража нет,
ставить «нет инфо». Результаты публиковать в агрегатах.
[Контракт записи прогона](https://github.com/G-Ivan-A/mango_ba_prompts/blob/main/standards/runs-contract-standard.md) ·
[Ограничения экспортов](https://github.com/G-Ivan-A/mango_ba_prompts/blob/14a5b8b5c16b81995a13a17e64dceb06efbbd673/docs/analysis/2026-12-09-bcreq-a-in-opencode-run-review.md#4-ai-finops-по-экспортам) ·
[Бюджет и условия M6](https://github.com/G-Ivan-A/mango_ba_prompts/blob/main/pr-ops/backlog-repository.md#bl-245-тестовые-прогоны-процессов-этапа-1-в-ide-m6).

После M6 обновить отчёт фактическими трудозатратами, стоимостью принятого
результата и показателями качества, затем принять решение о переключении
канала (M7). В бэклоге задачи нет, будет создана карточка обновления отчёта
по итогам M6. [Бэклог](https://github.com/G-Ivan-A/mango_ba_prompts/blob/main/pr-ops/BACKLOG.md) ·
[Условие M7](https://github.com/G-Ivan-A/mango_ba_prompts/blob/main/docs/rfc/2026-11-runtime-ide-orchestrator.md#8-миграция-и-откат-фт-4).
