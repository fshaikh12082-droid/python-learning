# Lesson 3.4: break, continue and loop-level else

# Using continue and break
for num in range(1, 6):
    if num == 3:
        continue        # Skips 3
    if num == 5:
        break           # Exits loop before printing 5
    print("Number:", num)

# Using break with loop-level else
tickets = ["plain", "gold", "plain"]
for ticket in tickets:
    if ticket == "gold":
        print("Found a golden ticket!")
        break
else:
    print("Checked every ticket, no gold found.")
