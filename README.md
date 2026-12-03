# Python for AI Agents

Interactive Jupyter notebooks that teach the Python you need for these AI-agent courses and their GitHub repos:

- **Eden Marco's** LangChain & LangGraph courses: [langchain-course](https://github.com/emarco177/langchain-course), [langgraph-course](https://github.com/emarco177/langgraph-course), [documentation-helper](https://github.com/emarco177/documentation-helper), [ice_breaker](https://github.com/emarco177/ice_breaker), [mcp-crash-course](https://github.com/emarco177/mcp-crash-course)
- **Ed Donner's** courses: [llm_engineering](https://github.com/ed-donner/llm_engineering), [agents](https://github.com/ed-donner/agents), [undercover](https://github.com/ed-donner/undercover)

Each notebook explains **how things work underneath** (what a decorator really is, what `await` actually does), with
code cells you run and change. Each one finishes with a **knowledge check**: quiz questions with hidden answers,
"predict the output" puzzles, and coding exercises that check themselves (✅ / ❌). Each exercise has a collapsible solution.

Everything runs offline and without API keys. Fake clients stand in for real LLMs, and the few cells that use the internet are optional.

## Contents

| # | Notebook | You'll learn |
| --- | --- | --- |
| 00 | [Start here](notebooks/00_start_here.ipynb) | how notebooks and the knowledge checks work |
| **Tier 0: reading Python syntax** | | *start here if lines like `_, _, x = s.partition(":")` look confusing* |
| 00a | [Values, names and calls](notebooks/tier0-syntax-basics/00a_values_names_and_calls.ipynb) | how Python reads a file, types, what `=` does, operators, calling functions, nested calls |
| 00b | [Methods, the dot, and chaining](notebooks/tier0-syntax-basics/00b_methods_and_chaining.ipynb) | attributes vs methods, new value vs changed in place, `a.b().c()` chains, dots and brackets together |
| 00c | [Tuples, unpacking and symbols](notebooks/tier0-syntax-basics/00c_tuples_unpacking_and_symbols.ipynb) | the comma makes a tuple, `a, b = ...`, `_`, `*rest`, what `()` `[]` `{}` `:` `*` mean where, escapes |
| 00d | [Reading real code line by line](notebooks/tier0-syntax-basics/00d_reading_real_code.ipynb) | a method for decoding any line, applied to 10 real lines from the course repos |
| **Tier 1: core** | | |
| 01 | [Strings and prompt templates](notebooks/tier1-core/01_strings_and_prompt_templates.ipynb) | indexing, immutability, f-strings vs templates, cleaning LLM output |
| 02 | [Lists and dicts](notebooks/tier1-core/02_lists_and_dicts.ipynb) | mutability, references, hashing, nested agent results, tuples and sets |
| 03 | [Control flow and the agent loop](notebooks/tier1-core/03_control_flow_and_the_agent_loop.ipynb) | truthiness, `or` defaults, iteration, `for ... else`, a working agent loop |
| 04 | [Functions, docstrings, type hints](notebooks/tier1-core/04_functions_docstrings_type_hints.ipynb) | call scope, arguments, how `@tool` builds a schema, the mutable-default trap |
| 05 | [Modules, imports, env vars](notebooks/tier1-core/05_modules_imports_env_vars.ipynb) | what `import` does, `__main__`, `.env` and `load_dotenv()` |
| **Tier 2: intermediate** | | |
| 06 | [Classes and objects](notebooks/tier2-intermediate/06_classes_and_objects.ipynb) | `self`, attribute lookup, inheritance, `super()`, dunder methods, objects vs dicts |
| 07 | [Type hints and Pydantic](notebooks/tier2-intermediate/07_type_hints_and_pydantic.ipynb) | `Literal`, `Optional`, validation, `Field`, JSON schemas, structured output |
| 08 | [Decorators](notebooks/tier2-intermediate/08_decorators.ipynb) | functions as objects, closures, wrappers, `@` syntax, `wraps`, decorator arguments, `@tool` |
| 09 | [Comprehensions and lambdas](notebooks/tier2-intermediate/09_comprehensions_and_lambdas.ipynb) | list/dict/set comprehensions, generators and `yield`, key functions, `any`/`next` |
| 10 | [Unpacking, `*args`, `**kwargs`](notebooks/tier2-intermediate/10_unpacking_args_kwargs.ipynb) | how arguments are matched, `tool(**args)`, forwarding, merging dicts |
| 11 | [Exceptions, operators, regex](notebooks/tier2-intermediate/11_exceptions_operators_regex.ipynb) | tracebacks, errors as observations, how `prompt \| llm` works, ReAct parsing |
| **Tier 3: advanced** | | |
| 12 | [async / await](notebooks/tier3-advanced/12_async_await.ipynb) | coroutines, the event loop, `gather`, blocking pitfalls, timeouts, `async with` / `async for` |
| 13 | [Context managers and dataclasses](notebooks/tier3-advanced/13_context_managers_and_dataclasses.ipynb) | `__enter__`/`__exit__`, `@contextmanager`, what `@dataclass` generates |
| 14 | [Closures and LangGraph state](notebooks/tier3-advanced/14_closures_and_langgraph_state.ipynb) | `nonlocal`, loop capture, reducers, `Annotated`, a mini `StateGraph` |
| 15 | [Files, JSON and HTTP](notebooks/tier3-advanced/15_files_json_http.ipynb) | `pathlib`, JSON/JSONL, HTTP status codes, `httpx` sync and async, what an LLM call looks like |
| 16 | [Capstone: a mini agent](notebooks/capstone/16_capstone_mini_agent.ipynb) | build an async tool-calling agent with structured output from scratch |
| **Practice sets** | | *1,600 extra problems in 16 topics; see [Practice sets](#practice-sets) below* |
| **Tier 4: beyond LangChain** | | |
| 17 | [Calling LLM APIs directly](notebooks/tier4-beyond-langchain/17_calling_llm_apis.ipynb) | the OpenAI SDK, response objects, other providers via `base_url`, raw tool calls, streaming, `display(Markdown)` |
| 18 | [Chat UIs with Gradio](notebooks/tier4-beyond-langchain/18_chat_uis_with_gradio.ipynb) | `Interface`, `ChatInterface` and `chat(message, history)`, streaming with `yield`, `Blocks` layouts |
| 19 | [Scraping, pandas and SQLite](notebooks/tier4-beyond-langchain/19_scraping_pandas_sqlite.ipynb) | requests + BeautifulSoup, DataFrames and scoring an agent, NumPy basics, safe SQL |
| 20 | [Reliable code: OOP tools, tests, logging](notebooks/tier4-beyond-langchain/20_reliable_code_oop_tests_logging.ipynb) | `@classmethod`/`@staticmethod`/`@property`, `Enum`, `Decimal`, `logging`, `unittest` and `pytest` |
| 21 | [Projects, config and FastAPI](notebooks/tier4-beyond-langchain/21_projects_config_and_fastapi.ipynb) | packages and relative imports, `python -m`, `__future__`, YAML config, CrewAI's decorators, FastAPI + `TestClient` |
| **Tier 5: from scripts to software** | | *how professional projects are organized, for anyone who has written scripts but not software* |
| 22 | [How professional projects are structured](notebooks/tier5-software-projects/22_how_professional_projects_are_structured.ipynb) | the 5 project shapes in the course repos (real trees), every root file and what it's for, `pyproject.toml` in depth (version ranges, dev groups, entry points, build system, `[tool.*]`), `__init__.py` re-exports, circular imports, import-time side effects, a checklist for reading any repo |
| 23 | [From script to software](notebooks/tier5-software-projects/23_from_script_to_software.ipynb) | refactor a one-file agent into a `src/`-layout package: pure functions and dependency injection, settings from env/`.env`, layered modules, editable installs and `.pth` files, pytest fixtures and fakes, logging, exceptions and exit codes, ruff/CI/Docker, team workflow |

## Practice sets

Each topic from Tiers 1–3 has its own practice set: **100 problems in five notebooks**, climbing the same way every time. P1 covers the basics, P2 and P3 build and combine them, P4 tackles the trickiest part of the topic, and P5 is code you'd write in a real agent project, ending with a capstone problem. Every problem says what it **practices**, has a ★ / ★★ / ★★★ difficulty, checks itself with ✅ / ❌, and has a solution with a **How it works** explanation. Do a set alongside (or after) the tier notebook it goes with.

| Topic | Notebooks (20 problems each) | Goes with | Highlights |
| --- | --- | --- | --- |
| Strings | [P1](notebooks/practice-strings/P1_string_basics.ipynb) · [P2](notebooks/practice-strings/P2_building_strings.ipynb) · [P3](notebooks/practice-strings/P3_parsing_text.ipynb) · [P4](notebooks/practice-strings/P4_prompt_templates.ipynb) · [P5](notebooks/practice-strings/P5_cleaning_llm_output.ipynb) | 01 | slicing, f-strings, parsing, prompt templates, cleaning LLM output |
| Lists, tuples, sets | [P1](notebooks/practice-lists/P1_list_basics.ipynb) · [P2](notebooks/practice-lists/P2_transforming_lists.ipynb) · [P3](notebooks/practice-lists/P3_references_and_mutability.ipynb) · [P4](notebooks/practice-lists/P4_tuples_and_sets.ipynb) · [P5](notebooks/practice-lists/P5_lists_in_agent_code.ipynb) | 02 | transforming, aliasing and copies, set operations, ranking and retrieval metrics |
| Dictionaries | [P1](notebooks/practice-dictionaries/P1_dict_basics.ipynb) · [P2](notebooks/practice-dictionaries/P2_building_and_transforming.ipynb) · [P3](notebooks/practice-dictionaries/P3_nested_data.ipynb) · [P4](notebooks/practice-dictionaries/P4_dots_vs_brackets.ipynb) · [P5](notebooks/practice-dictionaries/P5_dicts_in_agent_code.ipynb) | 02 | counting and grouping, nested data, dots vs brackets, a full tool loop |
| Control flow | [P1](notebooks/practice-control-flow/P1_if_and_loops.ipynb) · [P2](notebooks/practice-control-flow/P2_truthiness_and_defaults.ipynb) · [P3](notebooks/practice-control-flow/P3_loop_patterns.ipynb) · [P4](notebooks/practice-control-flow/P4_stateful_loops.ipynb) · [P5](notebooks/practice-control-flow/P5_the_agent_loop.ipynb) | 03 | truthiness, `match`, stateful loops, the agent loop with limits and loop detection |
| Functions | [P1](notebooks/practice-functions/P1_function_basics.ipynb) · [P2](notebooks/practice-functions/P2_hints_scope_defaults.ipynb) · [P3](notebooks/practice-functions/P3_functions_as_values.ipynb) · [P4](notebooks/practice-functions/P4_signatures_to_schemas.ipynb) · [P5](notebooks/practice-functions/P5_functions_in_agent_code.ipynb) | 04 | scope and defaults, functions as values, signatures to tool schemas, a mini agent |
| Modules, imports, env vars | [P1](notebooks/practice-modules/P1_import_basics.ipynb) · [P2](notebooks/practice-modules/P2_your_own_modules.ipynb) · [P3](notebooks/practice-modules/P3_packages_and_dynamic_imports.ipynb) · [P4](notebooks/practice-modules/P4_environment_variables.ipynb) · [P5](notebooks/practice-modules/P5_config_in_agent_code.ipynb) | 05 | your own modules and packages, `importlib`, `.env` files, config and plugin loading |
| Classes and objects | [P1](notebooks/practice-classes/P1_class_basics.ipynb) · [P2](notebooks/practice-classes/P2_objects_with_state.ipynb) · [P3](notebooks/practice-classes/P3_inheritance.ipynb) · [P4](notebooks/practice-classes/P4_dunder_methods.ipynb) · [P5](notebooks/practice-classes/P5_classes_in_agent_code.ipynb) | 06 | properties, inheritance, dunder methods, objects vs dicts, a mini agent framework |
| Type hints and Pydantic | [P1](notebooks/practice-pydantic/P1_first_models.ipynb) · [P2](notebooks/practice-pydantic/P2_validation_and_field.ipynb) · [P3](notebooks/practice-pydantic/P3_nested_models_and_json.ipynb) · [P4](notebooks/practice-pydantic/P4_validators_and_schemas.ipynb) · [P5](notebooks/practice-pydantic/P5_structured_output.ipynb) | 07 | `Field`, nested models, validators, JSON schemas, structured output with retries |
| Decorators | [P1](notebooks/practice-decorators/P1_functions_as_objects.ipynb) · [P2](notebooks/practice-decorators/P2_useful_wrappers.ipynb) · [P3](notebooks/practice-decorators/P3_arguments_and_stacking.ipynb) · [P4](notebooks/practice-decorators/P4_registering_and_metadata.ipynb) · [P5](notebooks/practice-decorators/P5_decorators_in_agent_code.ipynb) | 08 | wrappers, decorator factories, registries and `@tool`, retries, caching, guardrails |
| Comprehensions, lambdas, generators | [P1](notebooks/practice-comprehensions/P1_comprehension_basics.ipynb) · [P2](notebooks/practice-comprehensions/P2_nested_and_key_functions.ipynb) · [P3](notebooks/practice-comprehensions/P3_generators.ipynb) · [P4](notebooks/practice-comprehensions/P4_pipelines_and_streaming.ipynb) · [P5](notebooks/practice-comprehensions/P5_in_agent_code.ipynb) | 09 | key functions, generators, streaming pipelines, SSE parsing, event streams |
| Unpacking, `*args`, `**kwargs` | [P1](notebooks/practice-args-kwargs/P1_unpacking_basics.ipynb) · [P2](notebooks/practice-args-kwargs/P2_keyword_only_and_merging.ipynb) · [P3](notebooks/practice-args-kwargs/P3_forwarding_arguments.ipynb) · [P4](notebooks/practice-args-kwargs/P4_tool_calls_and_signatures.ipynb) · [P5](notebooks/practice-args-kwargs/P5_in_agent_code.ipynb) | 10 | keyword-only args, forwarding, `signature.bind`, validated tool dispatch |
| Exceptions, operators, regex | [P1](notebooks/practice-exceptions/P1_try_except_basics.ipynb) · [P2](notebooks/practice-exceptions/P2_custom_exceptions.ipynb) · [P3](notebooks/practice-exceptions/P3_regular_expressions.ipynb) · [P4](notebooks/practice-exceptions/P4_operators_and_pipes.ipynb) · [P5](notebooks/practice-exceptions/P5_errors_as_observations.ipynb) | 11 | custom exceptions, regex, a mini LCEL with `\|`, ReAct parsing, errors as observations |
| async / await | [P1](notebooks/practice-async/P1_async_basics.ipynb) · [P2](notebooks/practice-async/P2_gather_and_tasks.ipynb) · [P3](notebooks/practice-async/P3_timeouts_and_errors.ipynb) · [P4](notebooks/practice-async/P4_streams_and_queues.ipynb) · [P5](notebooks/practice-async/P5_async_agent_code.ipynb) | 12 | `gather`, semaphores, timeouts and retries, async streams and queues, an async agent |
| Context managers, dataclasses | [P1](notebooks/practice-context-dataclasses/P1_basics.ipynb) · [P2](notebooks/practice-context-dataclasses/P2_context_managers.ipynb) · [P3](notebooks/practice-context-dataclasses/P3_dataclass_features.ipynb) · [P4](notebooks/practice-context-dataclasses/P4_combining_both.ipynb) · [P5](notebooks/practice-context-dataclasses/P5_in_agent_code.ipynb) | 13 | `ExitStack`, transactions, dataclass options, spans, budgets, checkpoints |
| Closures and graph state | [P1](notebooks/practice-closures-state/P1_closure_basics.ipynb) · [P2](notebooks/practice-closures-state/P2_capture_and_factories.ipynb) · [P3](notebooks/practice-closures-state/P3_state_and_reducers.ipynb) · [P4](notebooks/practice-closures-state/P4_mini_state_graph.ipynb) · [P5](notebooks/practice-closures-state/P5_graphs_in_agent_code.ipynb) | 14 | `nonlocal`, the loop trap, reducers, a mini `StateGraph`, agent graphs |
| Files, JSON, HTTP | [P1](notebooks/practice-files-json-http/P1_paths_and_json.ipynb) · [P2](notebooks/practice-files-json-http/P2_json_and_jsonl_files.ipynb) · [P3](notebooks/practice-files-json-http/P3_csv_folders_and_safe_writes.ipynb) · [P4](notebooks/practice-files-json-http/P4_http_with_httpx.ipynb) · [P5](notebooks/practice-files-json-http/P5_llm_calls_over_http.ipynb) | 15 | JSONL, safe writes, path safety, `httpx`, retries, streaming, an agent over HTTP |

Plan on about 2 days for Tier 0, 3–4 days each for Tiers 1 and 3, 4–5 for Tier 2, 3–4 for Tier 4, and 2–3 for Tier 5.

**Stuck on a line?** Every exercise solution has a **How it works** box that explains it line by line (Tiers 0–2), and [`docs/python-syntax-cheatsheet.md`](docs/python-syntax-cheatsheet.md) lists every symbol, method pattern and common error on one page.

## Course map: which notebooks for which repo

The notebooks focus on the most important Python patterns each repo uses, not on every detail.

| Repo | What it's about | Python you'll meet | Notebooks |
| --- | --- | --- | --- |
| [emarco177/langchain-course](https://github.com/emarco177/langchain-course) | LangChain agents, RAG, middleware, MCP | prompts, agent loop, `@tool`, Pydantic, LCEL `\|`, async, `@dataclass`, `@contextmanager` | 01–16 |
| [emarco177/ice_breaker](https://github.com/emarco177/ice_breaker) | the LangChain course's projects plus a small web app | same as above, plus web routes | 01–16, 21 |
| [emarco177/langgraph-course](https://github.com/emarco177/langgraph-course) | reflection agents, agentic RAG with LangGraph | `TypedDict` state, nodes and edges, `with_structured_output` | 07, 13, 14 |
| [emarco177/documentation-helper](https://github.com/emarco177/documentation-helper) | crawl docs, index them, chat with Streamlit | `asyncio.gather` batches, crawling, vector stores, Streamlit | 09, 12, 15, 18, 19 |
| [emarco177/mcp-crash-course](https://github.com/emarco177/mcp-crash-course) | building and using MCP servers | `@mcp.tool` / `@mcp.resource`, async clients, logging | 08, 12, 20, 21 |
| [ed-donner/llm_engineering](https://github.com/ed-donner/llm_engineering) | 8 weeks of LLM apps: APIs, UIs, RAG, fine-tuning, agents | OpenAI SDK, streaming, Gradio, scraping, pandas/NumPy, classmethods, logging | 09, 12, 17–20 |
| [ed-donner/agents](https://github.com/ed-donner/agents) | OpenAI Agents SDK, CrewAI, LangGraph, MCP, autonomous traders | `await Runner.run`, `@function_tool`, Pydantic outputs, CrewAI projects + YAML, SQLite, `Decimal`, `unittest` | 07, 08, 12, 13, 17–21 |
| [ed-donner/undercover](https://github.com/ed-donner/undercover) | an enterprise claims agent, evaluated and deployed to AWS | LangGraph, pandas scoring, FastAPI + pytest, paths/JSON | 14, 15, 17, 19–21 |

## Setup

You need **[uv](https://docs.astral.sh/uv/)** (the same tool the courses use) and **[VS Code](https://code.visualstudio.com/)**.

```bash
git clone https://github.com/<your-username>/python-for-ai-agents.git
cd python-for-ai-agents
uv sync                 # creates .venv with Python 3.12 and installs everything
code .                  # opens the folder in VS Code
```

Then, in VS Code:

1. Install the extensions it recommends when you open the folder (**Python** and **Jupyter**).
2. Open `notebooks/00_start_here.ipynb`.
3. Click **Select Kernel** (top right) → **Python Environments** → choose the one in `.venv`.
4. Click a code cell and press **Shift+Enter** to run it.

> **Tip:** if a notebook gets into a confusing state, use **Restart** and then **Run All** from the toolbar.

Prefer the browser? `uv run --with jupyterlab jupyter lab` opens the same notebooks in JupyterLab.

**Optional real API calls:** copy `.env.example` to `.env` and add your `OPENAI_API_KEY`. Only the clearly-marked optional cell in notebook 17 uses it.

## How to use each notebook

1. **Read** the explanation, then **run** the cell under it.
2. **Change** something, predict the result, and run it again.
3. Do the **knowledge check** at the end. Answer the quiz before opening the answer box, and make every exercise turn ✅.
4. Open **Show solution** only after you've tried.

Some notebooks write small files into a `practice_files/` folder (or a `.db`, `.csv` or `demo.txt` file) next to them. These are git-ignored, so you can delete them at any time.

## Checking that everything runs

The repo includes a test that executes every notebook from top to bottom:

```bash
uv run pytest
```

The same test runs on GitHub Actions on every push (see `.github/workflows/notebooks.yml`).

## Also in this repo

- [`docs/python-syntax-cheatsheet.md`](docs/python-syntax-cheatsheet.md): every symbol, bracket and common error on one page.
- [`docs/tooling-uv-and-git.md`](docs/tooling-uv-and-git.md): uv commands, `pyproject.toml`, and the Git commands for following a course branch by branch.

## Keeping your work

Your edits and outputs are saved in the notebooks. Before committing, you may want to clear outputs (**Clear All Outputs** in the toolbar) so diffs stay small. Never commit a real `.env`: it's already in `.gitignore`, and `.env.example` shows the expected format.
