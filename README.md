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
| **Dictionary practice** | | *100 problems, simple to agent-level; do them alongside Tiers 1–3* |
| P1 | [The basics](notebooks/practice-dictionaries/P1_dict_basics.ipynb) | problems 1–20: create, read, add, change, remove, `.get`, `in`, loops, copies |
| P2 | [Building and transforming](notebooks/practice-dictionaries/P2_building_and_transforming.ipynb) | problems 21–40: counting, grouping, `Counter`/`defaultdict`, sorting by value, merging, indexing |
| P3 | [Nested data](notebooks/practice-dictionaries/P3_nested_data.ipynb) | problems 41–60: lists of dicts, dicts of dicts, agent results, tool schemas |
| P4 | [Dots vs brackets](notebooks/practice-dictionaries/P4_dots_vs_brackets.ipynb) | problems 61–80: dicts and objects in one structure, OpenAI responses, Pydantic/dataclass conversions |
| P5 | [Dicts in agent code](notebooks/practice-dictionaries/P5_dicts_in_agent_code.ipynb) | problems 81–100: JSON tool args, dispatch tables, graph state, validation, scoring, a full tool loop |
| **Tier 4: beyond LangChain** | | |
| 17 | [Calling LLM APIs directly](notebooks/tier4-beyond-langchain/17_calling_llm_apis.ipynb) | the OpenAI SDK, response objects, other providers via `base_url`, raw tool calls, streaming, `display(Markdown)` |
| 18 | [Chat UIs with Gradio](notebooks/tier4-beyond-langchain/18_chat_uis_with_gradio.ipynb) | `Interface`, `ChatInterface` and `chat(message, history)`, streaming with `yield`, `Blocks` layouts |
| 19 | [Scraping, pandas and SQLite](notebooks/tier4-beyond-langchain/19_scraping_pandas_sqlite.ipynb) | requests + BeautifulSoup, DataFrames and scoring an agent, NumPy basics, safe SQL |
| 20 | [Reliable code: OOP tools, tests, logging](notebooks/tier4-beyond-langchain/20_reliable_code_oop_tests_logging.ipynb) | `@classmethod`/`@staticmethod`/`@property`, `Enum`, `Decimal`, `logging`, `unittest` and `pytest` |
| 21 | [Projects, config and FastAPI](notebooks/tier4-beyond-langchain/21_projects_config_and_fastapi.ipynb) | packages and relative imports, `python -m`, `__future__`, YAML config, CrewAI's decorators, FastAPI + `TestClient` |

Plan on about 2 days for Tier 0, 3–4 days each for Tiers 1 and 3, 4–5 for Tier 2, and 3–4 for Tier 4.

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
