# Practice 2: Robot Code Lock (for + break + loop else)

codes = ["apple", "banana", "open123"]
for code in codes:
    if code == "open123":
        print("Door unlocked!")
        break
else:
    print("Alarm! No valid code worked.")
