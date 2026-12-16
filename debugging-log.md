# Debugging Log

Every bug I hit, what actually happened, and the fix.

| # | Lesson | Bug | What happened | Fix |
|---|---|---|---|---|
| 1 | 1 | `print("Hello, {first_name}")` printed the braces literally | Without `f` before the quotes, Python treats `{first_name}` as plain text | Use an f-string: `print(f"Hello, {first_name}")` |
| 2 | 1 | `print(Hello, {first_name})` gave SyntaxError | No quotes, so Python tried to read the words as code | Text must be inside quotes |
| 3 | 3 | `else` indented under `if` instead of `for` | `else` attached to the `if`, so "not found" printed on every non-matching item | Put `else:` at the same indentation as `for` so it runs only if the loop finishes without `break` |
| 4 | 3 | `for Chests in Chests:` | Reusing the list name as the loop variable overwrote the list with the last string, so a later loop walked through the letters of "treasure" | Plural for the list (`chests`), singular for the item (`chest`) |
| 5 | 3 | `if codes == "open123":` | Compared the whole list to one string, always False, so the lock never opened | Compare the loop item: `if code == "open123":` |
