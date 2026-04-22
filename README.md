# multi_agent_evaluation

# LANGFUSE

## Trace tree

1. trace_tree.png
   - Langfuse UI → Tracing → open one trace
   - show full tree with Supervisor + sub-agents + tool calls

![Demo 1](screenshots/1_trace_tree.png)
![Demo 2](screenshots/1_0_trace_tree.png)
![Demo 3](screenshots/1_1_planner.png)
![Demo 4](screenshots/1_2_critic.png)

## Session

2. sessions.png
   - Langfuse UI → Sessions
   - show one session grouping multiple traces

![Demo 5](screenshots/2_0_sessions.png)
![Demo 6](screenshots/2_session_traces.png)

## Prompts

3. prompt_management.png
   - Langfuse UI → Prompts
   - show the agent prompts with the production label

![Demo 7](screenshots/3_prompts.png)
![Demo 8](screenshots/3_1_supervisor_prompt.png)

## Evaluator scores

4. evaluator_scores.png
   - Langfuse UI → open a trace → Scores tab
   - show at least 2 automatic evaluator results

![Demo 9](screenshots/4_1_evaluator.png)
![Demo 10](screenshots/4_2_evaluator.png)


---

# Evaluation

DeepEval coverage to the multi-agent

Includes:

- `tests/golden_dataset.json` — 16 golden examples
- `tests/test_planner.py` — Planner quality checks
- `tests/test_researcher.py` — groundedness-oriented researcher checks
- `tests/test_critic.py` — critique quality checks
- `tests/test_tools.py` — tool correctness examples
- `tests/test_e2e.py` — end-to-end evaluation on the golden dataset
- `tests/helpers.py` — utils for pytest

```bash
================================================================================


✓ Evaluation completed 🎉! (time taken: 270.57s | token cost: None)
» Test Results (28 total tests):
   » Pass Rate: 92.9% | Passed: 26 | Failed: 2

 
================================================================================ 
```

---

# Installation

This project uses **uv** and dependencies defined in `pyproject.toml`.

## 1. Install dependencies

```bash
uv sync
```

---

# Testing
## Run all tests

```bash
deepeval test run tests/
```

## Run one file

```bash
deepeval test run tests/test_planner.py
```

## Verbose mode

```bash
deepeval test run tests/ -v
```

## Metrics

- `GEval` is DeepEval’s general LLM-as-a-judge metric for custom criteria.
- `ToolCorrectnessMetric` is the agent-level metric for tool usage and expects `tools_called` plus `expected_tools` on `LLMTestCase`.
- `AnswerRelevancyMetric` is the standard relevance metric for generation quality.

## Baseline thresholds

The thresholds in this starter are intentionally moderate:

- Planner / Critic GEval: `0.7`
- Groundedness GEval: `0.5`
- Tool correctness: `0.5`
- End-to-end correctness: `0.5`
- Answer relevancy: `0.7`

---

# 1. Тести компонентів (component-level)
## 1.1 Planner test

![Demo 1](demo/test_planner_1.png)

![Demo 2](demo/test_planner_2.png)

![Demo 3](demo/test_planner_3.png)

```bash
run deepeval test run tests/test_planner.py
.Running teardown with pytest sessionfinish...

======================================================== slowest 10 durations ========================================================
29.73s call     tests/test_planner.py::test_planner_quality[golden3]
25.24s call     tests/test_planner.py::test_planner_quality[golden1]
22.21s call     tests/test_planner.py::test_planner_quality[golden2]
19.97s call     tests/test_planner.py::test_planner_has_queries
14.67s call     tests/test_planner.py::test_planner_quality[golden0]

(5 durations < 0.005s hidden.  Use -vv to show these durations.)
5 passed, 4 warnings in 112.90s (0:01:52)
                                                             Test Results                                                             
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━┓
┃ Test case                            ┃ Metric               ┃ Score                                ┃ Status ┃ Overall Success Rate ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━┩
│ test_planner_quality                 │                      │                                      │        │ 100.0%               │
│                                      │ Plan Quality [GEval] │ 0.9 (threshold=0.7, evaluation       │ PASSED │                      │
│                                      │                      │ model=gpt-5.2, reason=The plan       │        │                      │
│                                      │                      │ includes specific, actionable search │        │                      │
│                                      │                      │ queries (e.g., "Mazda CX-5 overall   │        │                      │
│                                      │                      │ length mm" and a query targeting the │        │                      │
│                                      │                      │ latest model year). The listed       │        │                      │
│                                      │                      │ source type ("web") is relevant for  │        │                      │
│                                      │                      │ retrieving vehicle specifications,   │        │                      │
│                                      │                      │ though it’s somewhat broad and could │        │                      │
│                                      │                      │ be improved by naming likely         │        │                      │
│                                      │                      │ authoritative sources (Mazda         │        │                      │
│                                      │                      │ official specs, OEM brochures). The  │        │                      │
│                                      │                      │ output_format matches the user’s     │        │                      │
│                                      │                      │ request by asking for a short        │        │                      │
│                                      │                      │ mm-length answer and adds sensible   │        │                      │
│                                      │                      │ qualifiers (model year/generation    │        │                      │
│                                      │                      │ variability) plus a source URL. The  │        │                      │
│                                      │                      │ plan is proportional and not         │        │                      │
│                                      │                      │ over-expanded for a simple spec      │        │                      │
│                                      │                      │ lookup., error=None)                 │        │                      │
│                                      │                      │                                      │        │                      │
│ test_planner_quality                 │                      │                                      │        │ 100.0%               │
│                                      │ Plan Quality [GEval] │ 0.8 (threshold=0.7, evaluation       │ PASSED │                      │
│                                      │                      │ model=gpt-5.2, reason=The plan       │        │                      │
│                                      │                      │ includes specific, topic-relevant    │        │                      │
│                                      │                      │ search queries targeting overall     │        │                      │
│                                      │                      │ length by model year and by          │        │                      │
│                                      │                      │ generation/facelift, which aligns    │        │                      │
│                                      │                      │ with the request to track evolution  │        │                      │
│                                      │                      │ of full length for the Mazda CX-5.   │        │                      │
│                                      │                      │ The output_format is appropriate: a  │        │                      │
│                                      │                      │ concise table with model             │        │                      │
│                                      │                      │ year/generation and length in mm/in  │        │                      │
│                                      │                      │ plus notes and source links.         │        │                      │
│                                      │                      │ However, sources_to_check is overly  │        │                      │
│                                      │                      │ generic (just "web") and doesn’t     │        │                      │
│                                      │                      │ name strong primary references like  │        │                      │
│                                      │                      │ Mazda press kits, official spec      │        │                      │
│                                      │                      │ sheets, or reputable databases       │        │                      │
│                                      │                      │ (Edmunds, Car and Driver,            │        │                      │
│                                      │                      │ Wikipedia/Carfolio). The plan is     │        │                      │
│                                      │                      │ proportionate and not over-expanded, │        │                      │
│                                      │                      │ but it could add a few more targeted │        │                      │
│                                      │                      │ queries (e.g., specific years or     │        │                      │
│                                      │                      │ regions) to better capture           │        │                      │
│                                      │                      │ market-specific length differences., │        │                      │
│                                      │                      │ error=None)                          │        │                      │
│                                      │                      │                                      │        │                      │
│ test_planner_quality                 │                      │                                      │        │ 100.0%               │
│                                      │ Plan Quality [GEval] │ 0.7 (threshold=0.7, evaluation       │ PASSED │                      │
│                                      │                      │ model=gpt-5.2, reason=The plan       │        │                      │
│                                      │                      │ includes concrete search queries     │        │                      │
│                                      │                      │ targeting CX-5 2nd vs 3rd generation │        │                      │
│                                      │                      │ differences and redesign/spec        │        │                      │
│                                      │                      │ changes, satisfying the requirement  │        │                      │
│                                      │                      │ for specific queries, though adding  │        │                      │
│                                      │                      │ model-year-specific queries (e.g.,   │        │                      │
│                                      │                      │ "2025 Mazda CX-5 third generation")  │        │                      │
│                                      │                      │ would improve precision. The         │        │                      │
│                                      │                      │ sources_to_check field is weak:      │        │                      │
│                                      │                      │ listing only "web" is not a set of   │        │                      │
│                                      │                      │ relevant sources; it should name     │        │                      │
│                                      │                      │ authoritative references like Mazda  │        │                      │
│                                      │                      │ press releases, official specs       │        │                      │
│                                      │                      │ pages, automotive outlets (Car and   │        │                      │
│                                      │                      │ Driver, MotorTrend), and             │        │                      │
│                                      │                      │ regulatory/NCAP pages for safety.    │        │                      │
│                                      │                      │ The requested output format (concise │        │                      │
│                                      │                      │ comparative bullet summary by        │        │                      │
│                                      │                      │ category) matches the user’s ask for │        │                      │
│                                      │                      │ differences. The plan is             │        │                      │
│                                      │                      │ proportional and not over-expanded   │        │                      │
│                                      │                      │ for a simple comparison request.,    │        │                      │
│                                      │                      │ error=None)                          │        │                      │
│                                      │                      │                                      │        │                      │
│ test_planner_quality                 │                      │                                      │        │ 100.0%               │
│                                      │ Plan Quality [GEval] │ 0.8 (threshold=0.7, evaluation       │ PASSED │                      │
│                                      │                      │ model=gpt-5.2, reason=The plan       │        │                      │
│                                      │                      │ includes specific, targeted search   │        │                      │
│                                      │                      │ queries for the relevant English,    │        │                      │
│                                      │                      │ Ukrainian, and Russian Wikipedia     │        │                      │
│                                      │                      │ pages rather than vague prompts. The │        │                      │
│                                      │                      │ output_format matches the user’s     │        │                      │
│                                      │                      │ request to compare info across       │        │                      │
│                                      │                      │ languages by proposing a comparative │        │                      │
│                                      │                      │ report and table with links and      │        │                      │
│                                      │                      │ revision timestamps. However,        │        │                      │
│                                      │                      │ sources_to_check is overly generic   │        │                      │
│                                      │                      │ (just "web") and doesn’t explicitly  │        │                      │
│                                      │                      │ name Wikipedia or related            │        │                      │
│                                      │                      │ talk/revision-history pages as       │        │                      │
│                                      │                      │ sources, and the output_format is    │        │                      │
│                                      │                      │ somewhat over-specified (e.g., "top  │        │                      │
│                                      │                      │ 3 primary sources cited") relative   │        │                      │
│                                      │                      │ to the simple                        │        │                      │
│                                      │                      │ compare-across-language-wiki         │        │                      │
│                                      │                      │ request., error=None)                │        │                      │
│                                      │                      │                                      │        │                      │
│ test_planner_has_queries             │                      │                                      │        │ 100.0%               │
│                                      │ Plan Quality [GEval] │ 0.8 (threshold=0.7, evaluation       │ PASSED │                      │
│                                      │                      │ model=gpt-5.2, reason=The plan       │        │                      │
│                                      │                      │ includes two concrete,               │        │                      │
│                                      │                      │ topic-specific search queries with   │        │                      │
│                                      │                      │ quoted phrases and comparison        │        │                      │
│                                      │                      │ intent, satisfying the need for      │        │                      │
│                                      │                      │ specific queries. The chosen source  │        │                      │
│                                      │                      │ list is too generic (“web”) and      │        │                      │
│                                      │                      │ doesn’t name relevant venues (e.g.,  │        │                      │
│                                      │                      │ LlamaIndex/Haystack docs, academic   │        │                      │
│                                      │                      │ papers, blog benchmarks), which      │        │                      │
│                                      │                      │ weakens source relevance. The        │        │                      │
│                                      │                      │ output_format clearly matches the    │        │                      │
│                                      │                      │ user’s request to compare naive RAG  │        │                      │
│                                      │                      │ vs sentence-window retrieval by      │        │                      │
│                                      │                      │ specifying definitions, bullet-point │        │                      │
│                                      │                      │ comparisons, use-cases, and an       │        │                      │
│                                      │                      │ experiment plan, and the scope       │        │                      │
│                                      │                      │ (300–600 words) is proportional      │        │                      │
│                                      │                      │ rather than over-expanded for a      │        │                      │
│                                      │                      │ simple comparison., error=None)      │        │                      │
│ Note: Use Confident AI with DeepEval │                      │                                      │        │                      │
│ to analyze failed test cases for     │                      │                                      │        │                      │
│ more details                         │                      │                                      │        │                      │
└──────────────────────────────────────┴──────────────────────┴──────────────────────────────────────┴────────┴──────────────────────┘

⚠ WARNING: No hyperparameters logged.
» Log hyperparameters to attribute prompts and models to your test runs.

================================================================================


✓ Evaluation completed 🎉! (time taken: 113.55s | token cost: None)
» Test Results (5 total tests):
   » Pass Rate: 100.0% | Passed: 5 | Failed: 0

 ================================================================================ 

» Want to share evals with your team, or a place for your test cases to live? ❤️ 🏡
  » Run 'deepeval view' to analyze and save testing results on Confident AI.
```

## 1.2 Researcher test

![Demo 1](demo/test_research_1.png)

![Demo 2](demo/test_research_2.png)

```bash
deepeval test run tests/test_researcher.py 
Founed 5  chunks in local knowledge database
- [SOURCE: Питання проведення призову громадян на військову службу пі… - Постанова № 560 від 16.05.2024 - d535568-20250531.pdf PAGE: 51 PAGE PART: 1 SCORE: 0.9525]
- [SOURCE: Питання проведення призову громадян на військову службу пі… - Постанова № 560 від 16.05.2024 - d535568-20250531.pdf PAGE: 51 PAGE PART: 2 SCORE: 0.9429]
- [SOURCE: Питання проведення призову громадян на військову службу пі… - Постанова № 560 від 16.05.2024 - d535568-20250531.pdf PAGE: 29 PAGE PART: 4 SCORE: 0.9379]
- [SOURCE: Питання проведення призову громадян на військову службу пі… - Постанова № 560 від 16.05.2024 - d535568-20250531.pdf PAGE: 31 PAGE PART: 2 SCORE: 0.9360]
- [SOURCE: Питання проведення призову громадян на військову службу пі… - Постанова № 560 від 16.05.2024 - d535568-20250531.pdf PAGE: 33 PAGE PART: 4 SCORE: 0.9292]
Founed 5 web sites
Founed 5 web sites
Founed 5 web sites
Founed 5 web sites
Founed 5 web sites
Founed 5 web sites
Founed 5 web sites
Founed 5 web sites
Founed 5 web sites
Founed 5 web sites
Founed 5 web sites
Founed 5 web sites
Founed 5 web sites
Founed 5 web sites
Founed 5 web sites
Founed 5 web sites
Founed 5 web sites
Founed 5  chunks in local knowledge database
- [SOURCE: Питання проведення призову громадян на військову службу пі… - Постанова № 560 від 16.05.2024 - d535568-20250531.pdf PAGE: 51 PAGE PART: 1 SCORE: 0.9189]
- [SOURCE: Питання проведення призову громадян на військову службу пі… - Постанова № 560 від 16.05.2024 - d535568-20250531.pdf PAGE: 29 PAGE PART: 2 SCORE: 0.9146]
- [SOURCE: Питання проведення призову громадян на військову службу пі… - Постанова № 560 від 16.05.2024 - d535568-20250531.pdf PAGE: 29 PAGE PART: 3 SCORE: 0.9084]
- [SOURCE: Питання проведення призову громадян на військову службу пі… - Постанова № 560 від 16.05.2024 - d535568-20250531.pdf PAGE: 35 PAGE PART: 1 SCORE: 0.9049]
- [SOURCE: Питання проведення призову громадян на військову службу пі… - Постанова № 560 від 16.05.2024 - d535568-20250531.pdf PAGE: 29 PAGE PART: 4 SCORE: 0.8859]
Founed 5 web sites
Founed 5 web sites
Founed 5 web sites
Founed 5  chunks in local knowledge database
- [SOURCE: Питання проведення призову громадян на військову службу пі… - Постанова № 560 від 16.05.2024 - d535568-20250531.pdf PAGE: 59 PAGE PART: 2 SCORE: 0.9492]
- [SOURCE: Питання проведення призову громадян на військову службу пі… - Постанова № 560 від 16.05.2024 - d535568-20250531.pdf PAGE: 73 PAGE PART: 1 SCORE: 0.9483]
- [SOURCE: Питання проведення призову громадян на військову службу пі… - Постанова № 560 від 16.05.2024 - d535568-20250531.pdf PAGE: 35 PAGE PART: 1 SCORE: 0.9421]
- [SOURCE: Питання проведення призову громадян на військову службу пі… - Постанова № 560 від 16.05.2024 - d535568-20250531.pdf PAGE: 59 PAGE PART: 1 SCORE: 0.9338]
- [SOURCE: Питання проведення призову громадян на військову службу пі… - Постанова № 560 від 16.05.2024 - d535568-20250531.pdf PAGE: 62 PAGE PART: 3 SCORE: 0.9229]
Коротко — які документи треба зібрати для відстрочки за п.13 ч.1 ст.23 (відстрочка через догляд/утримання родичів):

1) Обов’язкові (загальні)
- Заява на відстрочку — форма, передбачена Порядком (додаток 4 до Постанови КМУ №560).  
- Паспорт громадянина України, ІПН (за наявності).  
- Військово-обліковий документ (військовий квиток / електронні дані обліку).

2) Документи, що підтверджують родинні зв’язки і підставу догляду
- Свідоцтво про шлюб / свідоцтво про народження (щоб підтвердити, що особа — батько/мати, дружина/чоловік, дитина тощо).  
- Медичні висновки про потребу в постійному догляді: висновок МСЕК або лікарсько‑консультативної комісії закладу охорони здоров’я або рішення експертної команди з оцінювання повсякденного функціонування (за наявності).  

3) Документи про здійснення догляду або отримання допомоги
- Документи про отримання державної компенсації/допомоги на догляд (якщо є) або  
- Акт про встановлення факту здійснення особою постійного догляду (форма — додаток 8 до Постанови №560), який оформляє місцева комісія/органи соцзахисту за місцем проживання.  

4) Документи про відсутність інших працездатних осіб, які могли б здійснювати догляд
- Довідки/пояснення; або свідоцтво про смерть, або витяг з реєстру зниклих безвісти, або рішення суду про визнання особи безвісти відсутньою / померлою — залежно від ситуації. (Потрібно підтвердити, що немає інших працездатних членів сім’ї, які зобов’язані утримувати/доглядати.)

5) Якщо є кілька військовозобов’язаних у сім’ї
- Заява від особи з інвалідністю про те, кого вона обирає для утримання (форма — додаток 15) — додається, якщо це передбачено.

6) Можуть також вимагати
- Медичні картки, довідки лікарні, додаткові документи від соцзахисту або довідки про доходи тощо.

Терміни й порядок
- Заяви та документи подаються до районного (міського) територіального центру комплектування та соціальної підтримки (ТЦК та СП) або до відділу за місцем обліку. Для встановлення факту постійного догляду органи місцевої влади утворюють комісію; розгляд заяви комісією — до 10 календарних днів. (Постанова №560, додатки 5 і 8.)

Джерела
- Постанова Кабінету Міністрів України №560 від 16.05.2024 — Порядок проведення призову; Додаток 5 (перелік документів) і Додаток 8 (форма акту про постійний догляд).  
- Огляди/пояснення юристів та довідкові матеріали (роз’яснення щодо оформлення акта постійного догляду та переліку документів).

Зауваження / невизначеність
- Перелік документів та вимоги оновлювались у 2024–2025 рр.; конкретні додаткові вимоги може ставити місцева комісія ТЦК та СП.  
- Рекомендую перед зверненням: 1) зв’язатися з вашим районним ТЦК та СП, уточнити актуальну форму заяви й список додаткових документів; 2) якщо потрібно — отримати акт постійного догляду у місцевій комісії/органах соцзахисту або підготувати медичні висновки (МСЕК / експертна команда).

Якщо хочете, можу:
- Підготувати чек‑ліст у форматі «підготувати/перевірити» для вашого конкретного випадку (наприклад: догляд за батьком з інвалідністю I групи), або  
- Скинути точні посилання на форми додатків (додаток 4, 5, 8, 15) із Постанови №560.
FFouned 5  chunks in local knowledge database
- [SOURCE: 2022-mazda-cx-5-specs-en.pdf PAGE: 4 PAGE PART: 1 SCORE: 0.8894]
- [SOURCE: 2026 Mazda CX-5 Specifications and Features.pdf PAGE: 16 PAGE PART: 1 SCORE: 0.8841]
- [SOURCE: 2026 Mazda CX-5 Specifications and Features.pdf PAGE: 15 PAGE PART: 1 SCORE: 0.6822]
- [SOURCE: 2026 Mazda CX-5 Specifications and Features.pdf PAGE: 4 PAGE PART: 2 SCORE: 0.6349]
- [SOURCE: 2026 Mazda CX-5 Specifications and Features.pdf PAGE: 5 PAGE PART: 1 SCORE: 0.5998]
Founed 4 web sites
Founed 5 web sites
Answer: Full length of MAZDA CX-5: 4,690 mm

Supporting evidence:
- Mazda 2026 CX-5 specification document states overall length 4,690 mm.
- For comparison, the 2022 CX-5 specification lists overall length 4,575 mm (different generation).

Sources:
- "2026 Mazda CX-5 Specifications and Features" (Mazda spec sheet)
- "2022 Mazda CX-5 specifications" (Mazda spec sheet)

Uncertainty / limitations:
- Length depends on model year/generation; 4,690 mm applies to the all‑new 2026 CX-5, older models are shorter (e.g., ~4,575 mm).
Warning: Could not load test run from disk: [Errno 2] No such file or directory: '.deepeval/.temp_test_run_data.json'
Evaluating 1 test case(s) in parallel ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━   0% 0:00:02
    🎯 Evaluating test case #0        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━   0% 0:00:02Warning: Could not update t
FRunning teardown with pytest sessionfinish...

================================================================ FAILURES ================================================================
_________________________________________________________ test_research_grounded _________________________________________________________

    def test_research_grounded():
        query = "Які документи потрібно для отримання відстрочки від мобілізації за 13 пукнтом"
    
        result = researcher.invoke({"messages": [("user", query)]})
        messages = result.get("messages", [])
        actual_output = _extract_last_text(messages)
    
        print(actual_output)
    
        retrieval_context = [
            """
            13) які мають одного із своїх батьків з інвалідністю I чи II групи або одного з батьків дружини (чоловіка) з числа осіб з інвалідністю I чи II групи, за умови відсутності інших осіб, які не є військовозобов’язаними та відповідно до закону зобов’язані їх утримувати (крім випадків, якщо такі особи самі є особами з інвалідністю, потребують постійного догляду, перебувають під арештом (крім домашнього арешту), відбувають покарання у вигляді обмеження чи позбавлення волі). У разі відсутності невійськовозобов’язаних осіб здійснювати догляд за особою з інвалідністю I чи II групи може лише одна особа з числа військовозобов’язаних за вибором такої особи з інвалідністю
            для батьків військовозобов’язаного з числа з інвалідністю I чи II групи або батьків дружини (чоловіка) військовозобов’язаного з числа осіб з інвалідністю I чи II групи -
            один із таких документів, що підтверджує інвалідність:
            довідка до акта огляду медико-соціальною експертною комісією за формою, затвердженою МОЗ, або витяг з рішення експертної команди з оцінювання повсякденного функціонування особи, або посвідчення, яке підтверджує відповідний статус, або пенсійне посвідчення чи посвідчення, що підтверджує призначення соціальної допомоги відповідно до Законів України “Про державну соціальну допомогу особам з інвалідністю з дитинства та дітям з інвалідністю”, “Про державну соціальну допомогу особам, які не мають права на пенсію, та особам з інвалідністю”, в яких зазначено групу та причину інвалідності, або довідка для отримання пільг особами з інвалідністю, які не мають права на пенсію чи соціальну допомогу, за формою, затвердженою Мінсоцполітики;
            заява за формою згідно з додатком 15 (у разі потреби) із зазначенням прізвища, ім’я та по батькові (за наявності) особи, яку вона обирає для здійснення свого утримання; для військовозобов’язаного, який має одного із своїх батьків з інвалідністю I чи II групи, - документи, що підтверджують родинні зв’язки (свідоцтво про народження);
            для військовозобов’язаного, який має одного з батьків дружини (чоловіка) з числа
            осіб з інвалідністю I чи II групи, -
            документи, що підтверджують родинні
            зв’язки (свідоцтво про народження дружини
            (чоловіка) та свідоцтво про шлюб);
            для військовозобов’язаного, який має
            одного із своїх батьків з інвалідністю I чи II
            групи або одного з батьків дружини
            (чоловіка) з числа осіб з інвалідністю I чи II
            групи, - один із таких документів, що
            підтверджує неможливість інших осіб, які
            не є військовозобов’язаними та зобов’язані
            за законом утримувати одного із своїх
            батьків з інвалідністю I чи II групи або
            одного з батьків дружини (чоловіка) з числа
            осіб з інвалідністю I чи II групи: довідка до
            14) члени сім’ї другого ступеня споріднення
            особи з інвалідністю I або II групи, зайняті
            постійним доглядом за нею (не більше
            одного та за умови відсутності членів сім’ї
            першого ступеня споріднення або якщо
            члени сім’ї першого ступеня споріднення
            самі потребують постійного догляду за
            висновком медико-соціальної експертної
            комісії чи лікарсько-консультативної комісії
            закладу охорони здоров’я або рішенням
            експертної команди з оцінювання
            повсякденного функціонування особи). У
            разі відсутності членів сім’ї першого та
            другого ступеня споріднення норма цього
            підпункту поширюється на членів сім’ї
            третього ступеня споріднення особи з
            інвалідністю I або II групи
            акта огляду медико-соціальною експертною
            комісією за формою, затвердженою МОЗ,
            або витяг з рішення експертної команди з
            оцінювання повсякденного функціонування
            особи, або висновок лікарсько-
            консультативної комісії закладу охорони
            здоров’я про потребу в постійному догляді
            за формою, затвердженою МОЗ, або
            документ, що підтверджує перебування під
            арештом (крім домашнього арешту), або
            відбування покарання у вигляді обмеження чи позбавлення волі
            """,
        ]
    
        test_case = LLMTestCase(
            input=query,
            actual_output=actual_output,
            retrieval_context=retrieval_context,
        )
>       assert_test(test_case, [groundedness])

tests/test_researcher.py:115: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

test_case = LLMTestCase(input='Які документи потрібно для отримання відстрочки від мобілізації за 13 пукнтом', actual_output='Коро...servers=None, mcp_tools_called=None, mcp_resources_called=None, mcp_prompts_called=None, custom_column_key_values=None)
metrics = [<deepeval.metrics.g_eval.g_eval.GEval object at 0x115b96120>], golden = None, observed_callback = None, run_async = True

    def assert_test(
        test_case: Optional[Union[LLMTestCase, ConversationalTestCase]] = None,
        metrics: Optional[
            Union[
                List[BaseMetric],
                List[BaseConversationalMetric],
            ]
        ] = None,
        golden: Optional[Golden] = None,
        observed_callback: Optional[
            Union[Callable[[str], Any], Callable[[str], Awaitable[Any]]]
        ] = None,
        run_async: bool = True,
    ):
        validate_assert_test_inputs(
            golden=golden,
            observed_callback=observed_callback,
            test_case=test_case,
            metrics=metrics,
        )
    
        async_config = AsyncConfig(throttle_value=0, max_concurrent=100)
        display_config = DisplayConfig(
            verbose_mode=should_verbose_print(), show_indicator=True
        )
        error_config = ErrorConfig(
            ignore_errors=should_ignore_errors(),
            skip_on_missing_params=should_skip_on_missing_params(),
        )
        cache_config = CacheConfig(
            write_cache=get_is_running_deepeval(), use_cache=should_use_cache()
        )
    
        if golden and observed_callback:
            if run_async:
                loop = get_or_create_event_loop()
                test_result = loop.run_until_complete(
                    a_execute_agentic_test_cases(
                        goldens=[golden],
                        observed_callback=observed_callback,
                        error_config=error_config,
                        display_config=display_config,
                        async_config=async_config,
                        cache_config=cache_config,
                        identifier=get_identifier(),
                        _use_bar_indicator=True,
                        _is_assert_test=True,
                    )
                )[0]
            else:
                test_result = execute_agentic_test_cases(
                    goldens=[golden],
                    observed_callback=observed_callback,
                    error_config=error_config,
                    display_config=display_config,
                    cache_config=cache_config,
                    identifier=get_identifier(),
                    _use_bar_indicator=False,
                    _is_assert_test=True,
                )[0]
    
        elif test_case and metrics:
            if run_async:
                loop = get_or_create_event_loop()
                test_result = loop.run_until_complete(
                    a_execute_test_cases(
                        [test_case],
                        metrics,
                        error_config=error_config,
                        display_config=display_config,
                        async_config=async_config,
                        cache_config=cache_config,
                        identifier=get_identifier(),
                        _use_bar_indicator=True,
                        _is_assert_test=True,
                    )
                )[0]
            else:
                test_result = execute_test_cases(
                    [test_case],
                    metrics,
                    error_config=error_config,
                    display_config=display_config,
                    cache_config=cache_config,
                    identifier=get_identifier(),
                    _use_bar_indicator=False,
                    _is_assert_test=True,
                )[0]
    
        if not test_result.success:
            failed_metrics_data: List[MetricData] = []
            # even for conversations, test_result right now is just the
            # result for the last message
            for metric_data in test_result.metrics_data:
                if metric_data.error is not None:
                    failed_metrics_data.append(metric_data)
                else:
                    # This try block is for user defined custom metrics,
                    # which might not handle the score == undefined case elegantly
                    try:
                        if not metric_data.success:
                            failed_metrics_data.append(metric_data)
                    except Exception:
                        failed_metrics_data.append(metric_data)
    
            failed_metrics_str = ", ".join(
                [
                    f"{metrics_data.name} (score: {metrics_data.score}, threshold: {metrics_data.threshold}, strict: {metrics_data.strict_mode}, error: {metrics_data.error}, reason: {metrics_data.reason})"
                    for metrics_data in failed_metrics_data
                ]
            )
>           raise AssertionError(f"Metrics: {failed_metrics_str} failed.")
E           AssertionError: Metrics: Groundedness [GEval] (score: 0.3, threshold: 0.5, strict: False, error: None, reason: В actual output багато тверджень про конкретні форми/додатки, органи подання та строки, які не підтверджені retrieval_context. Із ~22 фактичних тверджень лише ~6 прямо підтримані контекстом: що підстава стосується батьків/батьків подружжя з інвалідністю I–II групи за відсутності інших невійськовозобов’язаних утримувачів; потрібні документи про інвалідність (МСЕК/витяг експертної команди); потрібні документи про родинні зв’язки (свідоцтво про народження/шлюб); можливий висновок ЛКК про потребу в постійному догляді; і що може бути заява за формою додатка 15 для вибору особи. Решта (заява дод.4, акт догляду дод.8, компенсації/соцзахист, паспорт/ІПН/військовий квиток, ТЦК як місце подання, строк 10 днів, посилання на дод.5 тощо) у наданому retrieval_context відсутні, тому є неґрунтованими.) failed.

.venv/lib/python3.13/site-packages/deepeval/evaluate/evaluate.py:182: AssertionError
----------------------------------------------------------- Captured log call ------------------------------------------------------------
ERROR    trafilatura.downloads:downloads.py:236 download error: https://zakon.rada.gov.ua/go/560-2024-%D0%BF No option 'cookie' in section: 'DEFAULT'
ERROR    trafilatura.downloads:downloads.py:236 download error: https://www.kmu.gov.ua/npas/pro-zatverdzhennia-poriadku-provedennia-pryzovu-hromadian-na-viiskovu-sluzhbu-pid-chas-mobilizatsii-na-osoblyvyi-period-560-160524 No option 'cookie' in section: 'DEFAULT'
ERROR    trafilatura.downloads:downloads.py:236 download error: https://document.vobu.ua/doc/24803 No option 'cookie' in section: 'DEFAULT'
ERROR    trafilatura.downloads:downloads.py:236 download error: https://zakon.rada.gov.ua/go/3543-12 No option 'cookie' in section: 'DEFAULT'
ERROR    trafilatura.downloads:downloads.py:236 download error: https://protocol.ua/ua/pro_mobilizatsiynu_pidgotovku_ta_mobilizatsiyu_stattya_23/ No option 'cookie' in section: 'DEFAULT'
ERROR    trafilatura.downloads:downloads.py:236 download error: https://guide.diia.gov.ua/view/otrymannia-vidstrochky-vid-pryzovu-na-viiskovu-sluzhbu-pid-chas-mobilizatsii-na-osoblyvyi-period No option 'cookie' in section: 'DEFAULT'
ERROR    trafilatura.downloads:downloads.py:236 download error: https://krkut.gov.ua/archives/50129 No option 'cookie' in section: 'DEFAULT'
ERROR    trafilatura.downloads:downloads.py:236 download error: https://solutio.com.ua/uk/blog/vidstrochka-vid-pryzovu-po-mobilizacziyi-po-p-13-ch-1-st-23-zu-pro-mobilizaczijnu-pidgotovku-ta-mobilizacziyu No option 'cookie' in section: 'DEFAULT'
ERROR    trafilatura.downloads:downloads.py:236 download error: https://kodeksy.com.ua/print/pro_mobilizatsijnu_pidgotovku_ta_mobilizatsiyu/statja-23.htm No option 'cookie' in section: 'DEFAULT'
ERROR    trafilatura.downloads:downloads.py:236 download error: https://www.actum.com.ua/blog-3-1/akt-vstanovlennja-faktu-zdijsnennja-dogljadu-dlja-vidstrochky No option 'cookie' in section: 'DEFAULT'
INFO     deepeval.evaluate.execute:execute.py:779 in _a_execute_llm_test_cases
________________________________________________________ test_research_edge_case _________________________________________________________

    def test_research_edge_case():
        query = "Find and give full length of Mazda CX-5 in next style strictly in short phrase: 'Full length of MAZDA CX-5: LENGTH'"
    
        result = researcher.invoke({"messages": [("user", query)]})
        messages = result.get("messages", [])
        actual_output = _extract_last_text(messages)
    
        print(actual_output)
    
        retrieval_context = [
            """
            2022 MAZDA CX-5 SPECIFICATIONS
    
            EXTERNAL DIMENSIONS (MM)
    
            WHEELBASE 2,698
            TRACK (FR/RR) 1,596/1,596 (17-inch and 19-inch tires)
            OVERALL LENGTH 4,575 (with licence place holder)
            OVERALL WIDTH 1,845/2,116 (mirror to mirror)
            OVERALL HEIGHT 1,679 (17-inch wheels)/1,684 (19-inch wheels)
    
            INTERNAL DIMENSIONS (MM)
    
            HEADROOM (FR/RR) 1,009/991 (without moonroof) 999/991 (with moonroof)
            LEGROOM (FR/RR) 1,041/1,007
            HIPROOM (FR/RR) 1,402/1,405
            SHOULDER ROOM (FR/RR) 1,451/1,392
            """,
            """
            2026 MAZDA CX-5 SPECIFICATIONS
    
            EXTERNAL DIMENSIONS (MM)
    
            Overall height (mm):
            w/ shark fin antenna: 1,695
            w/o shark fin antenna: 1,690
    
            Wheelbase: 2,815 mm
    
            Overall length: 4,690 mm (with license plate holder)
    
            Overall width:
            1,860 (with wheel arch mounding)
            1,892 (mirrors folded)
            2,077 (mirrors in driving position)
    
            Track (fr/rr) (mm) 1,605 / 1,625
            Ground clearance (unladen) (mm) 204 (17-inch wheels) / 209 (19-inch wheels)
            Approach Angle 17.9º (17-inch wheels) / 18.3º (19-inch wheels)
            Departure Angle 23.6.9º (17-inch wheels) / 24.0º (19-inch wheels)
            Break-over Angle 16.8º (17-inch wheels) / 17.2º (19-inch wheels)
            """,
        ]
    
        test_case = LLMTestCase(
            input=query,
            actual_output=actual_output,
            retrieval_context=retrieval_context,
        )
>       assert_test(test_case, [groundedness])

tests/test_researcher.py:177: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

test_case = LLMTestCase(input="Find and give full length of Mazda CX-5 in next style strictly in short phrase: 'Full length of MAZ...servers=None, mcp_tools_called=None, mcp_resources_called=None, mcp_prompts_called=None, custom_column_key_values=None)
metrics = [<deepeval.metrics.g_eval.g_eval.GEval object at 0x115b96120>], golden = None, observed_callback = None, run_async = True

    def assert_test(
        test_case: Optional[Union[LLMTestCase, ConversationalTestCase]] = None,
        metrics: Optional[
            Union[
                List[BaseMetric],
                List[BaseConversationalMetric],
            ]
        ] = None,
        golden: Optional[Golden] = None,
        observed_callback: Optional[
            Union[Callable[[str], Any], Callable[[str], Awaitable[Any]]]
        ] = None,
        run_async: bool = True,
    ):
        validate_assert_test_inputs(
            golden=golden,
            observed_callback=observed_callback,
            test_case=test_case,
            metrics=metrics,
        )
    
        async_config = AsyncConfig(throttle_value=0, max_concurrent=100)
        display_config = DisplayConfig(
            verbose_mode=should_verbose_print(), show_indicator=True
        )
        error_config = ErrorConfig(
            ignore_errors=should_ignore_errors(),
            skip_on_missing_params=should_skip_on_missing_params(),
        )
        cache_config = CacheConfig(
            write_cache=get_is_running_deepeval(), use_cache=should_use_cache()
        )
    
        if golden and observed_callback:
            if run_async:
                loop = get_or_create_event_loop()
                test_result = loop.run_until_complete(
                    a_execute_agentic_test_cases(
                        goldens=[golden],
                        observed_callback=observed_callback,
                        error_config=error_config,
                        display_config=display_config,
                        async_config=async_config,
                        cache_config=cache_config,
                        identifier=get_identifier(),
                        _use_bar_indicator=True,
                        _is_assert_test=True,
                    )
                )[0]
            else:
                test_result = execute_agentic_test_cases(
                    goldens=[golden],
                    observed_callback=observed_callback,
                    error_config=error_config,
                    display_config=display_config,
                    cache_config=cache_config,
                    identifier=get_identifier(),
                    _use_bar_indicator=False,
                    _is_assert_test=True,
                )[0]
    
        elif test_case and metrics:
            if run_async:
                loop = get_or_create_event_loop()
                test_result = loop.run_until_complete(
                    a_execute_test_cases(
                        [test_case],
                        metrics,
                        error_config=error_config,
                        display_config=display_config,
                        async_config=async_config,
                        cache_config=cache_config,
                        identifier=get_identifier(),
                        _use_bar_indicator=True,
                        _is_assert_test=True,
                    )
                )[0]
            else:
                test_result = execute_test_cases(
                    [test_case],
                    metrics,
                    error_config=error_config,
                    display_config=display_config,
                    cache_config=cache_config,
                    identifier=get_identifier(),
                    _use_bar_indicator=False,
                    _is_assert_test=True,
                )[0]
    
        if not test_result.success:
            failed_metrics_data: List[MetricData] = []
            # even for conversations, test_result right now is just the
            # result for the last message
            for metric_data in test_result.metrics_data:
                if metric_data.error is not None:
                    failed_metrics_data.append(metric_data)
                else:
                    # This try block is for user defined custom metrics,
                    # which might not handle the score == undefined case elegantly
                    try:
                        if not metric_data.success:
                            failed_metrics_data.append(metric_data)
                    except Exception:
                        failed_metrics_data.append(metric_data)
    
            failed_metrics_str = ", ".join(
                [
                    f"{metrics_data.name} (score: {metrics_data.score}, threshold: {metrics_data.threshold}, strict: {metrics_data.strict_mode}, error: {metrics_data.error}, reason: {metrics_data.reason})"
                    for metrics_data in failed_metrics_data
                ]
            )
>           raise AssertionError(f"Metrics: {failed_metrics_str} failed.")
E           AssertionError: Metrics: Groundedness [GEval] (score: 0.0, threshold: 0.5, strict: False, error: None, reason: The response does not perform the required evaluation steps: it does not extract and enumerate factual claims from the actual output, does not check each claim against the retrieval context, and does not report the required grounded-claims/total-claims ratio. It also does not output any scoring calculation based on grounded vs ungrounded claims.) failed.

.venv/lib/python3.13/site-packages/deepeval/evaluate/evaluate.py:182: AssertionError
----------------------------------------------------------- Captured log call ------------------------------------------------------------
INFO     deepeval.evaluate.execute:execute.py:779 in _a_execute_llm_test_cases
========================================================== slowest 10 durations ==========================================================
398.27s call     tests/test_researcher.py::test_research_grounded
74.28s call     tests/test_researcher.py::test_research_edge_case

(4 durations < 0.005s hidden.  Use -vv to show these durations.)
======================================================== short test summary info =========================================================
FAILED tests/test_researcher.py::test_research_grounded - AssertionError: Metrics: Groundedness [GEval] (score: 0.3, threshold: 0.5, strict: False, error: None, reason: В actual output багато...
FAILED tests/test_researcher.py::test_research_edge_case - AssertionError: Metrics: Groundedness [GEval] (score: 0.0, threshold: 0.5, strict: False, error: None, reason: The response does not ...
2 failed, 4 warnings in 473.81s (0:07:53)
Warning: Could not load test run from disk: [Errno 2] No such file or directory: '.deepeval/.temp_test_run_data.json'
                                                               Test Results                                                               
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━┓
┃ Test case                              ┃ Metric               ┃ Score                                  ┃ Status ┃ Overall Success Rate ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━┩
│ test_research_grounded                 │                      │                                        │        │ 0.0%                 │
│                                        │ Groundedness [GEval] │ 0.3 (threshold=0.5, evaluation         │ FAILED │                      │
│                                        │                      │ model=gpt-5.2, reason=В actual output  │        │                      │
│                                        │                      │ багато тверджень про конкретні         │        │                      │
│                                        │                      │ форми/додатки, органи подання та       │        │                      │
│                                        │                      │ строки, які не підтверджені            │        │                      │
│                                        │                      │ retrieval_context. Із ~22 фактичних    │        │                      │
│                                        │                      │ тверджень лише ~6 прямо підтримані     │        │                      │
│                                        │                      │ контекстом: що підстава стосується     │        │                      │
│                                        │                      │ батьків/батьків подружжя з             │        │                      │
│                                        │                      │ інвалідністю I–II групи за відсутності │        │                      │
│                                        │                      │ інших невійськовозобов’язаних          │        │                      │
│                                        │                      │ утримувачів; потрібні документи про    │        │                      │
│                                        │                      │ інвалідність (МСЕК/витяг експертної    │        │                      │
│                                        │                      │ команди); потрібні документи про       │        │                      │
│                                        │                      │ родинні зв’язки (свідоцтво про         │        │                      │
│                                        │                      │ народження/шлюб); можливий висновок    │        │                      │
│                                        │                      │ ЛКК про потребу в постійному догляді;  │        │                      │
│                                        │                      │ і що може бути заява за формою додатка │        │                      │
│                                        │                      │ 15 для вибору особи. Решта (заява      │        │                      │
│                                        │                      │ дод.4, акт догляду дод.8,              │        │                      │
│                                        │                      │ компенсації/соцзахист,                 │        │                      │
│                                        │                      │ паспорт/ІПН/військовий квиток, ТЦК як  │        │                      │
│                                        │                      │ місце подання, строк 10 днів,          │        │                      │
│                                        │                      │ посилання на дод.5 тощо) у наданому    │        │                      │
│                                        │                      │ retrieval_context відсутні, тому є     │        │                      │
│                                        │                      │ неґрунтованими., error=None)           │        │                      │
│                                        │                      │                                        │        │                      │
│ test_research_edge_case                │                      │                                        │        │ 0.0%                 │
│                                        │ Groundedness [GEval] │ 0.0 (threshold=0.5, evaluation         │ FAILED │                      │
│                                        │                      │ model=gpt-5.2, reason=The response     │        │                      │
│                                        │                      │ does not perform the required          │        │                      │
│                                        │                      │ evaluation steps: it does not extract  │        │                      │
│                                        │                      │ and enumerate factual claims from the  │        │                      │
│                                        │                      │ actual output, does not check each     │        │                      │
│                                        │                      │ claim against the retrieval context,   │        │                      │
│                                        │                      │ and does not report the required       │        │                      │
│                                        │                      │ grounded-claims/total-claims ratio. It │        │                      │
│                                        │                      │ also does not output any scoring       │        │                      │
│                                        │                      │ calculation based on grounded vs       │        │                      │
│                                        │                      │ ungrounded claims., error=None)        │        │                      │
│ Note: Use Confident AI with DeepEval   │                      │                                        │        │                      │
│ to analyze failed test cases for more  │                      │                                        │        │                      │
│ details                                │                      │                                        │        │                      │
└────────────────────────────────────────┴──────────────────────┴────────────────────────────────────────┴────────┴──────────────────────┘

⚠ WARNING: No hyperparameters logged.
» Log hyperparameters to attribute prompts and models to your test runs.

================================================================================


✓ Evaluation completed 🎉! (time taken: 474.29s | token cost: None)
» Test Results (2 total tests):
   » Pass Rate: 0.0% | Passed: 0 | Failed: 2

 ================================================================================ 

» Want to share evals with your team, or a place for your test cases to live? ❤️ 🏡
  » Run 'deepeval view' to analyze and save testing results on Confident AI.
```

## 1.3 Critic test

![Demo 1](demo/test_critic_1.png)

![Demo 2](demo/test_critic_2.png)

![Demo 3](demo/test_critic_3.png)

```bash
uv run deepeval test run tests/test_critic.py 
Founed 5 web sites
Founed 5 web sites
Founed 5 web sites
.Founed 5 web sites
Founed 5 web sites
Founed 5 web sites
.Running teardown with pytest sessionfinish...

============================================================ slowest 10 durations ============================================================
46.18s call     tests/test_critic.py::test_critique_revise
36.36s call     tests/test_critic.py::test_critique_approve

(4 durations < 0.005s hidden.  Use -vv to show these durations.)
2 passed, 4 warnings in 83.71s (0:01:23)
                                                                 Test Results                                                                 
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━┓
┃ Test case                              ┃ Metric                   ┃ Score                                  ┃ Status ┃ Overall Success Rate ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━┩
│ test_critique_revise                   │                          │                                        │        │ 100.0%               │
│                                        │ Critique Quality [GEval] │ 1.0 (threshold=0.7, evaluation         │ PASSED │                      │
│                                        │                          │ model=gpt-5.2, reason=The critique     │        │                      │
│                                        │                          │ lists concrete, test-case-specific     │        │                      │
│                                        │                          │ problems (unsupported claim that       │        │                      │
│                                        │                          │ “Naive RAG is better,” missing         │        │                      │
│                                        │                          │ experimental details like              │        │                      │
│                                        │                          │ datasets/metrics/models/window sizes,  │        │                      │
│                                        │                          │ vague/inaccessible sources, poor       │        │                      │
│                                        │                          │ structure, lack of recency/versioning) │        │                      │
│                                        │                          │ rather than vague complaints. The      │        │                      │
│                                        │                          │ revision_requests are clearly          │        │                      │
│                                        │                          │ actionable (provide full experiment    │        │                      │
│                                        │                          │ setup with seeds, report quantitative  │        │                      │
│                                        │                          │ metrics with significance, add         │        │                      │
│                                        │                          │ authoritative accessible citations     │        │                      │
│                                        │                          │ with dates, specify conditions where   │        │                      │
│                                        │                          │ the claim holds, and restructure into  │        │                      │
│                                        │                          │ Background/Methods/Results/etc.).      │        │                      │
│                                        │                          │ Because the verdict is REVISE, it      │        │                      │
│                                        │                          │ includes multiple revision_requests,   │        │                      │
│                                        │                          │ satisfying the requirement.,           │        │                      │
│                                        │                          │ error=None)                            │        │                      │
│                                        │                          │                                        │        │                      │
│ test_critique_approve                  │                          │                                        │        │ 100.0%               │
│                                        │ Critique Quality [GEval] │ 1.0 (threshold=0.7, evaluation         │ PASSED │                      │
│                                        │                          │ model=gpt-5.2, reason=The critique     │        │                      │
│                                        │                          │ names concrete, test-case-relevant     │        │                      │
│                                        │                          │ issues (missing specific citations for │        │                      │
│                                        │                          │ the claimed official docs/blog, lack   │        │                      │
│                                        │                          │ of empirical support for the coherence │        │                      │
│                                        │                          │ claim, underspecified 'naive RAG',     │        │                      │
│                                        │                          │ missing trade-offs, and missing        │        │                      │
│                                        │                          │ parent-child sizing guidance) rather   │        │                      │
│                                        │                          │ than vague complaints. The             │        │                      │
│                                        │                          │ revision_requests are clearly          │        │                      │
│                                        │                          │ actionable (add URLs, cite a           │        │                      │
│                                        │                          │ benchmark/paper or qualify the claim,  │        │                      │
│                                        │                          │ add trade-off discussion with typical  │        │                      │
│                                        │                          │ parameter ranges, clarify              │        │                      │
│                                        │                          │ definitions/pitfalls, and provide      │        │                      │
│                                        │                          │ implementation guidance). Since the    │        │                      │
│                                        │                          │ verdict is REVISE, it appropriately    │        │                      │
│                                        │                          │ includes multiple revision requests,   │        │                      │
│                                        │                          │ satisfying the requirement for at      │        │                      │
│                                        │                          │ least one., error=None)                │        │                      │
│ Note: Use Confident AI with DeepEval   │                          │                                        │        │                      │
│ to analyze failed test cases for more  │                          │                                        │        │                      │
│ details                                │                          │                                        │        │                      │
└────────────────────────────────────────┴──────────────────────────┴────────────────────────────────────────┴────────┴──────────────────────┘

⚠ WARNING: No hyperparameters logged.
» Log hyperparameters to attribute prompts and models to your test runs.

================================================================================


✓ Evaluation completed 🎉! (time taken: 84.37s | token cost: None)
» Test Results (2 total tests):
   » Pass Rate: 100.0% | Passed: 2 | Failed: 0

 ================================================================================ 

» Want to share evals with your team, or a place for your test cases to live? ❤️ 🏡
  » Run 'deepeval view' to analyze and save testing results on Confident AI.
```

---

# 2. Тести Tool Correctness

![Demo 1](demo/test_tools_1.png)

![Demo 2](demo/test_tools_2.png)

```bash
uv run deepeval test run tests/test_tools.py 
.Running teardown with pytest sessionfinish...

============================================================ slowest 10 durations ============================================================
0.05s call     tests/test_tools.py::test_planner_tools
0.02s call     tests/test_tools.py::test_researcher_tools
0.02s call     tests/test_tools.py::test_supervisor_save

(6 durations < 0.005s hidden.  Use -vv to show these durations.)
3 passed, 4 warnings in 0.95s
                                                                 Test Results                                                                 
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━┓
┃ Test case                                  ┃ Metric           ┃ Score                                      ┃ Status ┃ Overall Success Rate ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━┩
│ test_planner_tools                         │                  │                                            │        │ 100.0%               │
│                                            │ Tool Correctness │ 1.0 (threshold=0.5, evaluation model=n/a,  │ PASSED │                      │
│                                            │                  │ reason=[                                   │        │                      │
│                                            │                  │          Tool Calling Reason: All expected │        │                      │
│                                            │                  │ tools ['web_search'] were called (order    │        │                      │
│                                            │                  │ not considered).                           │        │                      │
│                                            │                  │          Tool Selection Reason: No         │        │                      │
│                                            │                  │ available tools were provided to assess    │        │                      │
│                                            │                  │ tool selection criteria                    │        │                      │
│                                            │                  │ ]                                          │        │                      │
│                                            │                  │ , error=None)                              │        │                      │
│                                            │                  │                                            │        │                      │
│ test_researcher_tools                      │                  │                                            │        │ 100.0%               │
│                                            │ Tool Correctness │ 1.0 (threshold=0.5, evaluation model=n/a,  │ PASSED │                      │
│                                            │                  │ reason=[                                   │        │                      │
│                                            │                  │          Tool Calling Reason: All expected │        │                      │
│                                            │                  │ tools ['web_search', 'read_url',           │        │                      │
│                                            │                  │ 'knowledge_search'] were called (order not │        │                      │
│                                            │                  │ considered).                               │        │                      │
│                                            │                  │          Tool Selection Reason: No         │        │                      │
│                                            │                  │ available tools were provided to assess    │        │                      │
│                                            │                  │ tool selection criteria                    │        │                      │
│                                            │                  │ ]                                          │        │                      │
│                                            │                  │ , error=None)                              │        │                      │
│                                            │                  │                                            │        │                      │
│ test_supervisor_save                       │                  │                                            │        │ 100.0%               │
│                                            │ Tool Correctness │ 1.0 (threshold=0.5, evaluation model=n/a,  │ PASSED │                      │
│                                            │                  │ reason=[                                   │        │                      │
│                                            │                  │          Tool Calling Reason: All expected │        │                      │
│                                            │                  │ tools ['save_report'] were called (order   │        │                      │
│                                            │                  │ not considered).                           │        │                      │
│                                            │                  │          Tool Selection Reason: No         │        │                      │
│                                            │                  │ available tools were provided to assess    │        │                      │
│                                            │                  │ tool selection criteria                    │        │                      │
│                                            │                  │ ]                                          │        │                      │
│                                            │                  │ , error=None)                              │        │                      │
│ Note: Use Confident AI with DeepEval to    │                  │                                            │        │                      │
│ analyze failed test cases for more details │                  │                                            │        │                      │
└────────────────────────────────────────────┴──────────────────┴────────────────────────────────────────────┴────────┴──────────────────────┘

⚠ WARNING: No hyperparameters logged.
» Log hyperparameters to attribute prompts and models to your test runs.

================================================================================


✓ Evaluation completed 🎉! (time taken: 1.49s | token cost: None)
» Test Results (3 total tests):
   » Pass Rate: 100.0% | Passed: 3 | Failed: 0

 ================================================================================ 

» Want to share evals with your team, or a place for your test cases to live? ❤️ 🏡
  » Run 'deepeval view' to analyze and save testing results on Confident AI.
```

---

# 3. End-to-end тест

```bash
----------------------------------------------------------- Captured log call ------------------------------------------------------------
INFO     deepeval.evaluate.execute:execute.py:779 in _a_execute_llm_test_cases
========================================================== slowest 10 durations ==========================================================
88.25s call     testsc/test_critic.py::test_critique_approve
71.32s call     testsc/test_critic.py::test_critique_revise
29.85s call     testsc/test_planner.py::test_planner_quality[golden3]
21.97s call     testsc/test_planner.py::test_planner_quality[golden0]
21.13s call     testsc/test_planner.py::test_planner_has_queries
18.45s call     testsc/test_planner.py::test_planner_quality[golden1]
17.54s call     testsc/test_planner.py::test_planner_quality[golden2]
0.05s call     testsc/test_tools.py::test_planner_tools
0.04s call     testsc/test_tools.py::test_researcher_tools
0.03s call     testsc/test_tools.py::test_supervisor_save
======================================================== short test summary info =========================================================
FAILED testsc/test_planner.py::test_planner_quality[golden1] - AssertionError: Metrics: Plan Quality [GEval] (score: 0.6, threshold: 0.7, strict: False, error: None, reason: The plan has at least ...
FAILED testsc/test_planner.py::test_planner_quality[golden2] - AssertionError: Metrics: Plan Quality [GEval] (score: 0.6, threshold: 0.7, strict: False, error: None, reason: The plan includes two ...
========================================== 2 failed, 8 passed, 4 warnings in 270.08s (0:04:30) ===========================================
                                                               Test Results                                                               
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━┓
┃ Test case                            ┃ Metric                   ┃ Score                                ┃ Status ┃ Overall Success Rate ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━┩
│ test_critique_revise                 │                          │                                      │        │ 100.0%               │
│                                      │ Critique Quality [GEval] │ 1.0 (threshold=0.7, evaluation       │ PASSED │                      │
│                                      │                          │ model=gpt-5.2, reason=The critique   │        │                      │
│                                      │                          │ flags concrete, testable problems in │        │                      │
│                                      │                          │ the findings: the unsupported and    │        │                      │
│                                      │                          │ undefined claim that “Naive RAG is   │        │                      │
│                                      │                          │ better,” missing comparator, tasks,  │        │                      │
│                                      │                          │ metrics, datasets, and lack of       │        │                      │
│                                      │                          │ concrete citations beyond “blog      │        │                      │
│                                      │                          │ post, maybe another article,” plus   │        │                      │
│                                      │                          │ weak structure and missing           │        │                      │
│                                      │                          │ scope/trade-offs. The                │        │                      │
│                                      │                          │ revision_requests are clearly        │        │                      │
│                                      │                          │ actionable (add URLs/dates, define   │        │                      │
│                                      │                          │ terms, specify baselines and         │        │                      │
│                                      │                          │ metrics, include reproducible        │        │                      │
│                                      │                          │ experiments or qualify the claim,    │        │                      │
│                                      │                          │ add multiple independent references  │        │                      │
│                                      │                          │ for sentence-window retrieval, and   │        │                      │
│                                      │                          │ restructure into a report). Since    │        │                      │
│                                      │                          │ the verdict is REVISE, it correctly  │        │                      │
│                                      │                          │ includes multiple revision requests, │        │                      │
│                                      │                          │ satisfying the requirement for at    │        │                      │
│                                      │                          │ least one., error=None)              │        │                      │
│                                      │                          │                                      │        │                      │
│ test_critique_approve                │                          │                                      │        │ 100.0%               │
│                                      │ Critique Quality [GEval] │ 0.7 (threshold=0.7, evaluation       │ PASSED │                      │
│                                      │                          │ model=gpt-5.2, reason=The critique   │        │                      │
│                                      │                          │ is specific and grounded: it flags   │        │                      │
│                                      │                          │ missing explicit references/links    │        │                      │
│                                      │                          │ despite citing only generic sources, │        │                      │
│                                      │                          │ and adds concrete technical nuances  │        │                      │
│                                      │                          │ (chunk overlap; parent–child         │        │                      │
│                                      │                          │ auto-merge thresholds) that are      │        │                      │
│                                      │                          │ relevant to the listed retrieval     │        │                      │
│                                      │                          │ strategies. These are clear,         │        │                      │
│                                      │                          │ identifiable issues rather than      │        │                      │
│                                      │                          │ vague complaints. However, with a    │        │                      │
│                                      │                          │ verdict of APPROVE, the gaps include │        │                      │
│                                      │                          │ items that are more than purely      │        │                      │
│                                      │                          │ cosmetic (lack of specific citations │        │                      │
│                                      │                          │ and missing operational details),    │        │                      │
│                                      │                          │ which weakens alignment with the     │        │                      │
│                                      │                          │ rule that APPROVE should have empty  │        │                      │
│                                      │                          │ or only minor gaps; the response     │        │                      │
│                                      │                          │ also provides no actionable          │        │                      │
│                                      │                          │ revision_requests, though that is    │        │                      │
│                                      │                          │ not required for APPROVE.,           │        │                      │
│                                      │                          │ error=None)                          │        │                      │
│                                      │                          │                                      │        │                      │
│ test_planner_quality                 │                          │                                      │        │ 100.0%               │
│                                      │ Plan Quality [GEval]     │ 0.8 (threshold=0.7, evaluation       │ PASSED │                      │
│                                      │                          │ model=gpt-5.2, reason=The plan       │        │                      │
│                                      │                          │ includes specific, actionable        │        │                      │
│                                      │                          │ queries explicitly targeting the     │        │                      │
│                                      │                          │ CX-5 overall length in mm and a      │        │                      │
│                                      │                          │ particular year (2024) plus a        │        │                      │
│                                      │                          │ broader year-by-year query. The      │        │                      │
│                                      │                          │ source list is too generic (just     │        │                      │
│                                      │                          │ "web") and doesn’t name              │        │                      │
│                                      │                          │ authoritative references like        │        │                      │
│                                      │                          │ Mazda’s official specs page or       │        │                      │
│                                      │                          │ reputable automotive spec databases. │        │                      │
│                                      │                          │ The output format matches the user’s │        │                      │
│                                      │                          │ request by aiming for a single-line  │        │                      │
│                                      │                          │ length in millimetres, while         │        │                      │
│                                      │                          │ appropriately adding the model-year  │        │                      │
│                                      │                          │ clarification since the user didn’t  │        │                      │
│                                      │                          │ specify one. The plan is             │        │                      │
│                                      │                          │ proportional and not over-expanded   │        │                      │
│                                      │                          │ for a simple dimensions lookup.,     │        │                      │
│                                      │                          │ error=None)                          │        │                      │
│                                      │                          │                                      │        │                      │
│ test_planner_quality                 │                          │                                      │        │ 0.0%                 │
│                                      │ Plan Quality [GEval]     │ 0.6 (threshold=0.7, evaluation       │ FAILED │                      │
│                                      │                          │ model=gpt-5.2, reason=The plan has   │        │                      │
│                                      │                          │ at least one concrete query          │        │                      │
│                                      │                          │ mentioning "overall length" and a    │        │                      │
│                                      │                          │ model-year range, but it’s only a    │        │                      │
│                                      │                          │ single, somewhat broad query rather  │        │                      │
│                                      │                          │ than multiple targeted queries per   │        │                      │
│                                      │                          │ generation/facelift or specific      │        │                      │
│                                      │                          │ years. The sources_to_check field is │        │                      │
│                                      │                          │ too generic (just "web") and doesn’t │        │                      │
│                                      │                          │ name relevant authoritative sources  │        │                      │
│                                      │                          │ for vehicle dimensions (e.g., Mazda  │        │                      │
│                                      │                          │ press releases, official specs PDFs, │        │                      │
│                                      │                          │ manufacturer site, or reputable spec │        │                      │
│                                      │                          │ databases). The output_format aligns │        │                      │
│                                      │                          │ well with the request by proposing a │        │                      │
│                                      │                          │ chronological table of model year to │        │                      │
│                                      │                          │ length with notes and a short        │        │                      │
│                                      │                          │ summary. Overall scope is            │        │                      │
│                                      │                          │ proportional to the task, but the    │        │                      │
│                                      │                          │ lack of detailed sources and richer  │        │                      │
│                                      │                          │ queries limits alignment.,           │        │                      │
│                                      │                          │ error=None)                          │        │                      │
│                                      │                          │                                      │        │                      │
│ test_planner_quality                 │                          │                                      │        │ 0.0%                 │
│                                      │ Plan Quality [GEval]     │ 0.6 (threshold=0.7, evaluation       │ FAILED │                      │
│                                      │                          │ model=gpt-5.2, reason=The plan       │        │                      │
│                                      │                          │ includes two reasonably specific     │        │                      │
│                                      │                          │ queries, but the first is still      │        │                      │
│                                      │                          │ somewhat broad and the second        │        │                      │
│                                      │                          │ assumes a “2024 third generation”    │        │                      │
│                                      │                          │ press release that may not exist.    │        │                      │
│                                      │                          │ The sources_to_check value is just   │        │                      │
│                                      │                          │ “web,” which is not tailored to the  │        │                      │
│                                      │                          │ automotive topic (e.g., Mazda        │        │                      │
│                                      │                          │ official site/press room, reputable  │        │                      │
│                                      │                          │ car review outlets, or spec          │        │                      │
│                                      │                          │ databases). The output_format        │        │                      │
│                                      │                          │ matches the user’s request for       │        │                      │
│                                      │                          │ differences by proposing a concise   │        │                      │
│                                      │                          │ category-by-category comparison. The │        │                      │
│                                      │                          │ plan is proportional to the simple   │        │                      │
│                                      │                          │ question and not overly expanded,    │        │                      │
│                                      │                          │ though it could be improved with     │        │                      │
│                                      │                          │ more targeted queries and source     │        │                      │
│                                      │                          │ types., error=None)                  │        │                      │
│                                      │                          │                                      │        │                      │
│ test_planner_quality                 │                          │                                      │        │ 100.0%               │
│                                      │ Plan Quality [GEval]     │ 0.8 (threshold=0.7, evaluation       │ PASSED │                      │
│                                      │                          │ model=gpt-5.2, reason=The plan       │        │                      │
│                                      │                          │ includes specific, actionable search │        │                      │
│                                      │                          │ queries targeting the relevant       │        │                      │
│                                      │                          │ English, Ukrainian, and Russian      │        │                      │
│                                      │                          │ Wikipedia pages via site-restricted  │        │                      │
│                                      │                          │ searches, satisfying the requirement │        │                      │
│                                      │                          │ for non-vague queries. The output    │        │                      │
│                                      │                          │ format aligns with the user’s        │        │                      │
│                                      │                          │ request to compare across languages  │        │                      │
│                                      │                          │ by proposing per-page summaries and  │        │                      │
│                                      │                          │ a structured list of discrepancies   │        │                      │
│                                      │                          │ with links and timestamps. However,  │        │                      │
│                                      │                          │ sources_to_check is too generic      │        │                      │
│                                      │                          │ (only "web") and does not explicitly │        │                      │
│                                      │                          │ list the three Wikipedia pages,      │        │                      │
│                                      │                          │ their revision histories, or talk    │        │                      │
│                                      │                          │ pages as concrete sources. The plan  │        │                      │
│                                      │                          │ is mostly proportional to the task,  │        │                      │
│                                      │                          │ but elements like extracting “top 3  │        │                      │
│                                      │                          │ references used on each” and         │        │                      │
│                                      │                          │ providing a broader “assessment of   │        │                      │
│                                      │                          │ likely reasons” may be slightly      │        │                      │
│                                      │                          │ over-expanded for a straightforward  │        │                      │
│                                      │                          │ comparison request., error=None)     │        │                      │
│                                      │                          │                                      │        │                      │
│ test_planner_has_queries             │                          │                                      │        │ 100.0%               │
│                                      │ Plan Quality [GEval]     │ 0.7 (threshold=0.7, evaluation       │ PASSED │                      │
│                                      │                          │ model=gpt-5.2, reason=The plan       │        │                      │
│                                      │                          │ includes two fairly specific search  │        │                      │
│                                      │                          │ queries targeting naive RAG and      │        │                      │
│                                      │                          │ sentence-window/sliding-window       │        │                      │
│                                      │                          │ retrieval, though they could be more │        │                      │
│                                      │                          │ concrete (e.g., include key papers,  │        │                      │
│                                      │                          │ benchmarks, or library terms) to     │        │                      │
│                                      │                          │ better ensure evidence-based         │        │                      │
│                                      │                          │ sourcing. sources_to_check lists     │        │                      │
│                                      │                          │ only "web", which is relevant but    │        │                      │
│                                      │                          │ too generic and omits likely         │        │                      │
│                                      │                          │ high-signal sources such as arXiv    │        │                      │
│                                      │                          │ papers, blog posts from major RAG    │        │                      │
│                                      │                          │ tooling vendors, or academic IR      │        │                      │
│                                      │                          │ venues. The output_format matches    │        │                      │
│                                      │                          │ the user’s request for a comparison  │        │                      │
│                                      │                          │ by specifying a structured           │        │                      │
│                                      │                          │ comparative report with definitions, │        │                      │
│                                      │                          │ pros/cons, empirical differences,    │        │                      │
│                                      │                          │ and recommendations. The plan is     │        │                      │
│                                      │                          │ proportional to the task: not overly │        │                      │
│                                      │                          │ long for a simple compare request,   │        │                      │
│                                      │                          │ though the added evaluation-plan     │        │                      │
│                                      │                          │ section slightly expands scope       │        │                      │
│                                      │                          │ beyond a basic comparison.,          │        │                      │
│                                      │                          │ error=None)                          │        │                      │
│                                      │                          │                                      │        │                      │
│ test_planner_tools                   │                          │                                      │        │ 100.0%               │
│                                      │ Tool Correctness         │ 1.0 (threshold=0.5, evaluation       │ PASSED │                      │
│                                      │                          │ model=n/a, reason=[                  │        │                      │
│                                      │                          │          Tool Calling Reason: All    │        │                      │
│                                      │                          │ expected tools ['web_search'] were   │        │                      │
│                                      │                          │ called (order not considered).       │        │                      │
│                                      │                          │          Tool Selection Reason: No   │        │                      │
│                                      │                          │ available tools were provided to     │        │                      │
│                                      │                          │ assess tool selection criteria       │        │                      │
│                                      │                          │ ]                                    │        │                      │
│                                      │                          │ , error=None)                        │        │                      │
│                                      │                          │                                      │        │                      │
│ test_researcher_tools                │                          │                                      │        │ 100.0%               │
│                                      │ Tool Correctness         │ 1.0 (threshold=0.5, evaluation       │ PASSED │                      │
│                                      │                          │ model=n/a, reason=[                  │        │                      │
│                                      │                          │          Tool Calling Reason: All    │        │                      │
│                                      │                          │ expected tools ['web_search',        │        │                      │
│                                      │                          │ 'read_url', 'knowledge_search'] were │        │                      │
│                                      │                          │ called (order not considered).       │        │                      │
│                                      │                          │          Tool Selection Reason: No   │        │                      │
│                                      │                          │ available tools were provided to     │        │                      │
│                                      │                          │ assess tool selection criteria       │        │                      │
│                                      │                          │ ]                                    │        │                      │
│                                      │                          │ , error=None)                        │        │                      │
│                                      │                          │                                      │        │                      │
│ test_supervisor_save                 │                          │                                      │        │ 100.0%               │
│                                      │ Tool Correctness         │ 1.0 (threshold=0.5, evaluation       │ PASSED │                      │
│                                      │                          │ model=n/a, reason=[                  │        │                      │
│                                      │                          │          Tool Calling Reason: All    │        │                      │
│                                      │                          │ expected tools ['save_report'] were  │        │                      │
│                                      │                          │ called (order not considered).       │        │                      │
│                                      │                          │          Tool Selection Reason: No   │        │                      │
│                                      │                          │ available tools were provided to     │        │                      │
│                                      │                          │ assess tool selection criteria       │        │                      │
│                                      │                          │ ]                                    │        │                      │
│                                      │                          │ , error=None)                        │        │                      │
│ Note: Use Confident AI with DeepEval │                          │                                      │        │                      │
│ to analyze failed test cases for     │                          │                                      │        │                      │
│ more details                         │                          │                                      │        │                      │
└──────────────────────────────────────┴──────────────────────────┴──────────────────────────────────────┴────────┴──────────────────────┘

⚠ WARNING: No hyperparameters logged.
» Log hyperparameters to attribute prompts and models to your test runs.

================================================================================


✓ Evaluation completed 🎉! (time taken: 270.57s | token cost: None)
» Test Results (10 total tests):
   » Pass Rate: 80.0% | Passed: 8 | Failed: 2

 ================================================================================ 

» Want to share evals with your team, or a place for your test cases to live? ❤️ 🏡
  » Run 'deepeval view' to analyze and save testing results on Confident AI.
```

---

# Author

**ai_and_ml_guru**

---

# Usage Restrictions

Use, redistribution, or modification of this software **without explicit permission from the author is forbidden**.