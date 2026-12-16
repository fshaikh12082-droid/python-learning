# Lesson 3: Loops

A loop repeats a block of code. Each pass through the body is one **iteration**.

## for loop with range()
Use when you know how many rounds you want.

- `range(5)`: 0, 1, 2, 3, 4
- `range(1, 6)`: 1, 2, 3, 4, 5 (stops **before** 6)
- `range(0, 10, 2)`: 0, 2, 4, 6, 8

## for loop over a string or list
`for letter in "CAT":` walks through each letter.
`for ticket in tickets:` walks through each item in the list.

## while loop
Repeats as long as the condition stays True. Something inside the loop must change the condition, or it runs forever. Stop a runaway loop with **Ctrl + C**.

## Loop control
- `break`: exit the loop immediately
- `continue`: skip the rest of this round, go to the next
- `else` after a loop: lined up with `for`/`while`, runs **only if the loop finished without `break`**

## Building a list from input
Start with an empty list `[]` and add items with `.append(item)`.

## Nested loops
For each round of the outer loop, the inner loop runs all of its rounds. Outer body is indented 4 spaces, inner body 8.
