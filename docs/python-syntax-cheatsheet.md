# Python syntax cheat sheet

A one-page reference for reading Python. Notebooks 00a–00d explain each item with runnable examples.

## How to decode a confusing line

1. **What kind of line is it?** An assignment (`name = ...`), a call on its own, a block starter (`for`/`if`/`with`/`def`/`class`, ending in `:`), or a `return`?
2. **Find the pieces:** names, calls `()`, picks `[]`, dots `.`, operators, literals.
3. **Work out the order:** nested calls from the **inside out**; chains of `.`, `()` and `[]` from **left to right**; the right side of `=` before the assignment.
4. **Rewrite it as small steps** and `print()` each step with `type()`.

```python
answer = line.partition(":")[2].strip().lower()
# step by step:
parts = line.partition(":")     # a tuple of 3 strings
after = parts[2]                # the third one
clean = after.strip()           # without surrounding spaces
answer = clean.lower()          # lowercased
```

## Values and types

| Written like | Type | Notes |
| --- | --- | --- |
| `"hi"`, `'hi'`, `"""multi-line"""` | `str` | text; quotes make it text even if it holds digits |
| `42`, `10_000` | `int` | whole number (`_` is ignored, for readability) |
| `3.14`, `1e-3` | `float` | decimal number |
| `True`, `False` | `bool` | |
| `None` | `NoneType` | "nothing"; functions with no `return` give `None` |
| `[1, 2]` | `list` | ordered, changeable |
| `(1, 2)` or `1, 2` | `tuple` | ordered, unchangeable; **the comma makes it** |
| `{"k": "v"}` | `dict` | key → value |
| `{1, 2}` | `set` | unique items (`{}` alone is an empty **dict**) |

## Names, calls, the dot

| Code | Read as |
| --- | --- |
| `x = 5` | "`x` is now a name for 5" (right side first) |
| `x == 5` | "is `x` equal to 5?" → `True`/`False` |
| `x += 1` | `x = x + 1` |
| `f(a, b)` | call `f` with two arguments; the call **returns a value** |
| `f(a, key=1)` | positional argument, then keyword argument |
| `f` (no parentheses) | the function itself, not called |
| `obj.attr` | an attribute: a value stored on the object |
| `obj.method(...)` | a method: a function that belongs to the object, called on it |
| `module.name` | a function or value inside a module (`json.dumps`, `os.environ`) |
| `a.b().c[0]` | left to right: `a`, then `.b()` on it, then `.c` on the result, then `[0]` on that |

**Strings never change:** `s.strip()` returns a new string, so keep it with `s = s.strip()`.
**Lists and dicts change in place:** `lst.append(x)` changes `lst` and returns `None`, so don't write `lst = lst.append(x)`.

## Picking things out

| Code | Meaning |
| --- | --- |
| `lst[0]`, `lst[-1]` | first item, last item (counting starts at 0; negatives count from the end) |
| `s[1:4]`, `s[:3]`, `s[-2:]` | slices: from start (included) to stop (excluded) |
| `d["key"]` | the value for a key (`KeyError` if missing) |
| `d.get("key", default)` | the value, or `default` if missing |
| `result["messages"][-1].content` | dict → list → last item → attribute |

**Brackets for dicts and lists, dots for objects.**

## Tuples and unpacking

| Code | Meaning |
| --- | --- |
| `return a, b` | return one tuple holding two values |
| `x, y = (1, 2)` | unpack: `x = 1`, `y = 2` (counts must match) |
| `_, _, c = "a:b".partition(":")` | `partition` returns 3 values; `_` means "ignored" |
| `first, *rest = [1, 2, 3]` | `first = 1`, `rest = [2, 3]` |
| `a, b = b, a` | swap |
| `for k, v in d.items():` | unpack each `(key, value)` pair |
| `for i, x in enumerate(lst):` | unpack each `(index, item)` pair |
| `for a, b in zip(list1, list2):` | pair items from two lists |

## Same symbol, different jobs

| Symbol | Jobs |
| --- | --- |
| `( )` | call `f(x)` · tuple `(1, 2)` · grouping `(a + b) * 2` · parameters `def f(x):` · parent class `class A(B):` · generator `(x for x in y)` |
| `[ ]` | list `[1, 2]` · pick `lst[0]`, `d["k"]` · slice `s[1:3]` · list comprehension `[x for x in y]` · type hint `list[str]` |
| `{ }` | dict `{"k": 1}` · set `{1, 2}` · f-string value `f"{x}"` · template placeholder `"{name}".format(name=...)` · `{{` = literal brace in an f-string |
| `:` | starts a block `if x:` · dict key/value `{"k": 1}` · slice `s[1:3]` · type hint `x: int` · format spec `f"{p:.2f}"` · lambda `lambda x: x * 2` |
| `*` | multiply · spread a list into arguments `f(*args)` · collect arguments `def f(*args)` · collect the rest `a, *b = ...` · spread into a list `[*a, *b]` |
| `**` | power `2 ** 3` · spread a dict into keyword arguments `f(**kwargs)` · collect keyword arguments `def f(**kwargs)` · merge dicts `{**a, **b}` |
| `=` / `==` | assign / compare |
| `.` | attribute · method · module member |
| `,` | separates items · **makes a tuple** |
| `_` | a name for a value you're ignoring |
| `@` | a decorator above `def` or `class` (`@tool`) · matrix multiply in NumPy |
| `->` | return type hint `def f() -> str:` |
| `#` | comment |
| `\` | escape inside a string: `\n` newline, `\t` tab, `\"` quote, `\\` backslash |

## String prefixes and formats

| Code | Meaning |
| --- | --- |
| `f"Hi {name}"` | f-string: `{...}` is replaced by the value, **immediately** |
| `"Hi {name}".format(name="Ada")` | template: filled **later**, when `.format` is called |
| `f"{price:.2f}"`, `f"{ratio:.0%}"`, `f"{n:,}"` | 2 decimals · percentage · thousands separator |
| `f"{x!r}"`, `f"{x=}"` | show with quotes · show `x=value` |
| `r"\d+"` | raw string: backslashes are not escapes (regex, Windows paths) |
| `"""..."""` | multi-line string |

## Compact forms

| Code | Long form |
| --- | --- |
| `[f(x) for x in items if cond]` | a loop that appends `f(x)` for each item where `cond` is true |
| `{k: v for k, v in pairs}` | a loop that builds a dict |
| `a if cond else b` | `a` when `cond` is true, otherwise `b` |
| `x or default` | `x` if `x` is truthy, otherwise `default` |
| `lambda x: x * 2` | `def f(x): return x * 2`, without a name |
| `with open(p) as f:` | set up, name it `f`, always clean up after the block |
| `async def` / `await` | a coroutine / run one and wait for it (notebook 12) |

## Exploring

| Tool | Use |
| --- | --- |
| `type(x)` | what kind of value is this? |
| `repr(x)` | show quotes and hidden characters like `\n` |
| `dir(x)` | list the names (attributes and methods) inside `x` |
| `help(x)` | documentation |
| VS Code: type `x.` and wait | list the available methods |
| VS Code: hover or Ctrl/Cmd+click | documentation / jump to the definition |

## Reading errors (last line first)

| Error | Usually means |
| --- | --- |
| `NameError: name 'x' is not defined` | typo, or the cell defining `x` wasn't run |
| `AttributeError: 'list' object has no attribute 'strip'` | wrong type: you have a list, not a string (check with `type`) |
| `TypeError: 'dict' object is not callable` | parentheses after something that isn't a function |
| `TypeError: ... object is not subscriptable` | brackets on something that isn't a list or dict; use a dot? |
| `KeyError: 'x'` | the dict has no key `'x'`; use `.get()` if it's optional |
| `IndexError: list index out of range` | the list is shorter than you thought |
| `ValueError: too many values to unpack` | more items than names on the left of `=` |
| `IndentationError` | inconsistent spaces at the start of a line |
