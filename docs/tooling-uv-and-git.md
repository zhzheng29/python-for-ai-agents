# Tooling: uv, pyproject.toml and Git

The LangChain course is delivered as **Git branches** and runs through **uv**. This page covers the commands you need for both.

## Virtual environments and uv

Each project gets its own **virtual environment** (a `.venv` folder) with its own Python packages, so one project's LangChain version can't break another's. uv creates and manages it for you.

| Command | What it does |
| --- | --- |
| `uv sync` | reads `pyproject.toml` + `uv.lock`, creates `.venv`, installs exact versions |
| `uv run python main.py` | runs a script inside the project's environment (no manual activation needed) |
| `uv run pytest` | runs any installed tool inside the environment |
| `uv add langchain-openai` | installs a package and records it in `pyproject.toml` and `uv.lock` |
| `uv add --dev pytest` | adds a development-only dependency |
| `uv remove black` | uninstalls a package and removes it from `pyproject.toml` |
| `uv init my-agent` | starts a new project with a `pyproject.toml` |
| `uv python install 3.12` | installs a Python version |

### Reading a `pyproject.toml`

This is the `agent-middleware` branch's file:

```toml
[project]
name = "agent-middleware"
version = "0.1.0"
requires-python = ">=3.11"          # the minimum Python version
dependencies = [                    # packages, with minimum versions
    "langchain>=1.4.6",
    "langchain-openai>=1.0.0",
    "langgraph>=1.0.0",
    "python-dotenv>=1.0.0",
]

[dependency-groups]
dev = ["black>=25.1.0", "isort>=6.0.1"]   # tools only needed while developing
```

- `.python-version` (a one-line file) pins the exact Python version uv uses for the project.
- `uv.lock` records the exact version of every package (including sub-dependencies), so everyone gets an identical environment. Commit it.

## Git for following the course

The course's `main` branch holds only the README. **Each lesson is a branch**, and inside a branch **each commit is one step** of the lesson. Reading the commits in order replays the lesson.

### Clone and switch between lessons

```bash
git clone https://github.com/emarco177/langchain-course
cd langchain-course
git branch -a                         # list all branches, including remote ones
git checkout project/hello-world      # switch to a lesson
uv sync && uv run python main.py
git checkout project/search-agent     # the next lesson
```

### Replay a lesson step by step

```bash
git log --oneline                     # commits on this branch, newest first
git log --oneline --reverse           # oldest first: the lesson order
git show a1b2c3d                      # what changed in one commit
git checkout a1b2c3d                  # jump to that step ("detached HEAD" is normal here)
git diff a1b2c3d e4f5a6b -- main.py   # compare two steps of one file
git checkout project/search-agent     # back to the latest step
```

### Keep your own experiments on your own branch

Don't edit the course branches directly. Make your own branch so you can always get back to the original:

```bash
git checkout project/rag-gist
git switch -c my/rag-gist-experiments   # a new branch starting here
# ...edit files...
git status                              # see what changed
git add main.py
git commit -m "Try k=5 retrieval"
git switch project/rag-gist             # the original, untouched
```

### Keep secrets out of Git

```bash
cp .env.example .env       # then put your real keys in .env
git check-ignore .env      # prints ".env" if Git is ignoring it (it should be!)
```

## Pushing this repo to your GitHub

```bash
# create an empty repo named python-for-ai-agents on github.com first (no README), then:
git remote add origin https://github.com/<your-username>/python-for-ai-agents.git
git push -u origin main
```

Or, with the GitHub CLI: `gh repo create python-for-ai-agents --public --source . --push`.
