# Practice 1: Treasure Hunt (for + break + loop else)

chests = ["wood", "wood", "treasure", "wood"]
for chest in chests:
    if chest == "treasure":
        print("Treasure is found!")
        break
else:
    print("Treasure is not found in any chests.")
