# Python for AI Agents

Interactive Jupyter notebooks that teach every Python feature you need for the
[LangChain & LangGraph course](https://github.com/emarco177/langchain-course), using examples taken from agent code.

Each notebook explains **how things work underneath** (what a decorator really is, what `await` actually does), with
code cells you run and change, and finishes with a **knowledge check**: quiz questions with hidden answers,
"predict the output" puzzles, and coding exercises that check themselves (✅ / ❌). Each exercise has a collapsible solution.

Everything runs offline and without API keys.

## Contents

| # | Notebook | You'll learn | Unlocks in the course |
| --- | --- | --- | --- |
| 00 | [Start here](notebooks/00_start_here.ipynb) | how notebooks and the knowledge checks work | |
| **Tier 1: core** | | | `project/hello-world` |
| 01 | [Strings and prompt templates](notebooks/tier1-core/01_strings_and_prompt_templates.ipynb) | indexing, immutability, f-strings vs templates, cleaning LLM output | |
| 02 | [Lists and dicts](notebooks/tier1-core/02_lists_and_dicts.ipynb) | mutability, references, hashing, nested agent results, tuples and sets | |
| 03 | [Control flow and the agent loop](notebooks/tier1-core/03_control_flow_and_the_agent_loop.ipynb) | truthiness, `or` defaults, iteration, `for ... else`, a working agent loop | |
| 04 | [Functions, docstrings, type hints](notebooks/tier1-core/04_functions_docstrings_type_hints.ipynb) | call scope, arguments, how `@tool` builds a schema, the mutable-default trap | |
| 05 | [Modules, imports, env vars](notebooks/tier1-core/05_modules_imports_env_vars.ipynb) | what `import` does, `__main__`, `.env` and `load_dotenv()` | |
| **Tier 2: intermediate** | | | `search-agent`, `agents-under-the-hood`, `ReAct-*`, `rag-gist` |
| 06 | [Classes and objects](notebooks/tier2-intermediate/06_classes_and_objects.ipynb) | `self`, attribute lookup, inheritance, `super()`, dunder methods, objects vs dicts | |
| 07 | [Type hints and Pydantic](notebooks/tier2-intermediate/07_type_hints_and_pydantic.ipynb) | `Literal`, `Optional`, validation, `Field`, JSON schemas, structured output | |
| 08 | [Decorators](notebooks/tier2-intermediate/08_decorators.ipynb) | functions as objects, closures, wrappers, `@` syntax, `wraps`, decorator arguments, `@tool` | |
| 09 | [Comprehensions and lambdas](notebooks/tier2-intermediate/09_comprehensions_and_lambdas.ipynb) | list/dict/set comprehensions, generators and `yield`, key functions, `any`/`next` | |
| 10 | [Unpacking, `*args`, `**kwargs`](notebooks/tier2-intermediate/10_unpacking_args_kwargs.ipynb) | how arguments are matched, `tool(**args)`, forwarding, merging dicts | |
| 11 | [Exceptions, operators, regex](notebooks/tier2-intermediate/11_exceptions_operators_regex.ipynb) | tracebacks, errors as observations, how `prompt \| llm` works, ReAct parsing | |
| **Tier 3: advanced** | | | `agent-middleware`, `mcp`, LangGraph |
| 12 | [async / await](notebooks/tier3-advanced/12_async_await.ipynb) | coroutines, the event loop, `gather`, blocking pitfalls, timeouts, `async with` / `async for` | |
| 13 | [Context managers and dataclasses](notebooks/tier3-advanced/13_context_managers_and_dataclasses.ipynb) | `__enter__`/`__exit__`, `@contextmanager`, what `@dataclass` generates | |
| 14 | [Closures and LangGraph state](notebooks/tier3-advanced/14_closures_and_langgraph_state.ipynb) | `nonlocal`, loop capture, reducers, `Annotated`, a mini `StateGraph` | |
| 15 | [Files, JSON and HTTP](notebooks/tier3-advanced/15_files_json_http.ipynb) | `pathlib`, JSON/JSONL, HTTP status codes, `httpx` sync and async, what an LLM call looks like | |
| **Capstone** | | | the whole course |
| 16 | [A mini agent using everything](notebooks/capstone/16_capstone_mini_agent.ipynb) | build an async tool-calling agent with structured output from scratch | |

Plan on about 3–4 days for Tier 1, 4–5 for Tier 2 and 3–4 for Tier 3.

## Setup

You need **[uv](https://docs.astral.sh/uv/)** (the same tool the LangChain course uses) and **[VS Code](https://code.visualstudio.com/)**.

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

## How to use each notebook

1. **Read** the explanation, then **run** the cell under it.
2. **Change** something, predict the result, and run it again.
3. Do the **knowledge check** at the end. Answer the quiz before opening the answer box, and make every exercise turn ✅.
4. Open **Show solution** only after you've tried.

Some notebooks write small files into a `practice_files/` folder next to them. That folder is git-ignored, so you can delete it at any time.

## Checking that everything runs

The repo includes a test that executes every notebook from top to bottom:

```bash
uv run pytest
```

The same test runs on GitHub Actions on every push (see `.github/workflows/notebooks.yml`).

## Also in this repo

- [`docs/tooling-uv-and-git.md`](docs/tooling-uv-and-git.md): uv commands, `pyproject.toml`, and the Git commands for following the course branch by branch.

## Keeping your work

Your edits and outputs are saved in the notebooks. Before committing, you may want to clear outputs (**Clear All Outputs** in the toolbar) so diffs stay small. Never commit a real `.env`: it's already in `.gitignore`, and `.env.example` shows the expected format.
