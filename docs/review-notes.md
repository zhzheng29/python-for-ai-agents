# Problems to review

A running list of practice problems to come back to. Each entry says what the problem practices, the key idea to remember, and a quick check to try without looking at the solution.

## Strings practice

### P1 · Problem 20: Is it a palindrome? ★★★

[`notebooks/practice-strings/P1_string_basics.ipynb`](../notebooks/practice-strings/P1_string_basics.ipynb)

- **Practices:** combining `.lower()`, filtering characters with `.isalnum()`, and reversing with `[::-1]`
- **Key idea:** clean first, then compare. Build a version of the text that has only lowercase letters and digits, then check whether it equals its reverse.

  ```python
  letters = "".join(ch for ch in text.lower() if ch.isalnum())
  return letters == letters[::-1]
  ```
- **Quick check:** what are `"A man, a plan, a canal: Panama!".lower()` and the cleaned string? Why does comparing the raw text with its reverse fail?

### P2 · Problem 26: Pad and align ★★

[`notebooks/practice-strings/P2_building_strings.ipynb`](../notebooks/practice-strings/P2_building_strings.ipynb)

- **Practices:** alignment format specs `<`, `>`, `^` with a width
- **Key idea:** after the `:` in an f-string, `<10` means "left-align in 10 characters" and `>5` means "right-align in 5". Spaces are added to reach the width, so columns line up.

  ```python
  f"{'Ada':<10}|"   # 'Ada       |'
  f"{92:>5}|"       # '   92|'
  f"{'hi':^6}|"     # '  hi  |'
  ```
- **Quick check:** how long is `f"{name:<10}{score:>5}"` for any short name and score? (Always 15.)

### P2 · Problem 27: Pad with zeros ★

- **Practices:** the `03d` format spec
- **Key idea:** `0` = pad with zeros, `3` = at least 3 characters wide, `d` = an integer. Zero-padded names sort correctly (`step_009` before `step_010`).

  ```python
  f"step_{7:03d}.json"    # 'step_007.json'
  f"{42:05d}"             # '00042'
  ```
- **Quick check:** what does `f"{1234:03d}"` give? (`'1234'`: the width is a minimum, nothing is cut off.)

### P2 · Problem 28: Debug f-strings ★★

- **Practices:** the `{x=}` debug form
- **Key idea:** an `=` after the expression prints the expression's text, then `=`, then its value, which is handy for printing several variables while debugging.

  ```python
  temperature = 0.7
  f"{temperature=}"          # 'temperature=0.7'
  f"{len([1, 2, 3])=}"       # 'len([1, 2, 3])=3'
  f"{temperature=:.2f}"      # 'temperature=0.70'  (format spec after the =)
  ```
- **Quick check:** what does `f"{2 + 3=}"` print? (`'2 + 3=5'`: spaces in the expression are kept.)

### P2 · Problem 29: A multi-line string ★

- **Practices:** triple-quoted strings
- **Key idea:** text between `"""` and `"""` can span lines; each line break becomes a `\n`. Start the text right after the opening quotes, or the string begins with a blank line.

  ```python
  note = """Line one
  Line two"""
  note == "Line one\nLine two"    # True

  bad = """
  Line one"""
  bad[0] == "\n"                  # True: an extra newline at the start
  ```
- **Quick check:** inside a function, why might a triple-quoted prompt contain lots of leading spaces, and which function removes them? (`textwrap.dedent`, practised in strings P4 problem 76.)
