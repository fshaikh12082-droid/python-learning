# Lesson 3.5: nested loops (2 outer rounds x 3 inner claps = 6 claps)

for round_num in range(1, 3):          # Outer loop: 2 rounds (1, 2)
    print("Round", round_num)
    for clap in range(1, 4):           # Inner loop: 3 claps (1, 2, 3)
        print("  Clap", clap)
