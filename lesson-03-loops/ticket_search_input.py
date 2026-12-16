# Lesson 3.4: build a list with input() + .append(), then search it

tickets = []
for turn in range(3):
    choice = input("Enter ticket type: ").strip().lower()
    tickets.append(choice)

for ticket in tickets:
    if ticket == "gold":
        print("Found a golden ticket!")
        break
else:
    print("Checked every ticket, no gold found.")
