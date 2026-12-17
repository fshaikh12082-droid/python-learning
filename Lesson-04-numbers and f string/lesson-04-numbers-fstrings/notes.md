# Lesson 4 Part A: Numbers and f-strings

## int vs float
- `int` = whole numbers (5, 100). Like a jar of whole apples
- `float` = numbers with a dot (2.5, 9.99). Like pizza slices
- Money has cents, so use `float(input(...))`, not `int(input(...))`

## Maths buttons
| Button | Meaning | Example |
|---|---|---|
| `+ - *` | add, subtract, multiply | `10 * 3` = 30 |
| `/` | divide (always gives a float) | `10 / 2` = 5.0 |
| `//` | how many full groups | `45 // 7` = 6 |
| `%` | what's left over | `45 % 7` = 3 |
| `**` | power | `2 ** 3` = 8 |

Sweets rule: 7 sweets, 2 friends → `7 // 2` = 3 each, `7 % 2` = 1 left over.
Brackets go first: `(2 + 3) * 4` = 20, `2 + 3 * 4` = 14.

## round()
`round(10 / 3, 2)` = 3.33 (keeps 2 decimals)

## f-strings
- `f` before the quotes, variables inside `{}`
- `{price:.2f}` shows 2 decimals → €100.00
- `{big:,.2f}` adds commas → €1,250,000.00

## .strip()
Removes spaces at the start and end of text. Spaces count as characters,
so `" dmart" == "dmart"` is False. Use it on every text input.

## Program order rule
ASK first, then CALCULATE, then PRINT. Python reads top to bottom,
so a variable must exist before you use it.
