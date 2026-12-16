# Lesson 2: Comparisons and if / elif / else

## Comparison operators
Each comparison gives `True` or `False`.

| Operator | Meaning | Example |
|---|---|---|
| `==` | equal to | `5 == 5` gives True |
| `!=` | not equal to | `'wood' != 'gold'` gives True |
| `>` | greater than | `energy > 0` |
| `<` | less than | `turns < 3` |
| `>=` | greater than or equal to | `score >= 50` |
| `<=` | less than or equal to | `count <= 3` |

`=` stores a value. `==` checks equality. Mixing them up is a classic bug.

## if / elif / else
Python checks from top to bottom and runs **only the first** branch that is True.

- `if`: the first test
- `elif`: checked only if everything above was False. Use as many as needed
- `else`: no condition. Runs only if every test above was False

Every `if`, `elif` and `else` line ends with `:` and the block under it is indented 4 spaces.
