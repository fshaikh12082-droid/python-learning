# Lesson 1: Variables, print(), input() and Type Casting

## Variables
A variable is a labelled box in memory. `=` means "put the value on the right into the box on the left".

- Use lowercase names with underscores: `age`, `total_score`
- `energy = energy - 1` takes the old value, subtracts 1, and stores the result back

## Data types
- `str`: text in quotes, e.g. `"Hello"`. `"25"` in quotes is text, not a number
- `int`: whole numbers, e.g. `0`, `5`, `100`
- `bool`: `True` or `False` (capital T and F)

## print()
Shows output. Items separated by commas get a space between them automatically.

## input()
Pauses, shows a prompt, waits for the user. **It always returns a string**, even if the user types digits.

- `int(input(...))` converts the answer to a whole number for maths or comparisons
- `input(...).strip().lower()` removes stray spaces and lowercases the text, so `" GOLD "` matches `"gold"`

## f-strings (gap filled after Lesson 3)
To put variables inside text, put `f` before the quotes:

```python
print(f"Hello, {first_name} {last_name}")
```

Without the `f`, Python prints `{first_name}` literally.
