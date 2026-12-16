# Practice 3: Snack Tray Inspector (nested for + while countdown)

for tray in range(1, 3):
    print("Checking tray", tray)
    for snack in range(1, 4):
        print("  Snack slot", snack)

battery = 3
while battery > 0:
    print("Battery check:", battery)
    battery = battery - 1
