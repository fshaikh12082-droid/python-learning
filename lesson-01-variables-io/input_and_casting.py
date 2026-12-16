# Lesson 1: input(), int() type casting and .strip().lower()

# Getting a number from the user using int()
age = int(input("Enter your age: "))
next_year = age + 1
print("Next year you will be:", next_year)

# Getting clean text from the user using .strip().lower()
secret = input("Type the secret word: ").strip().lower()
print("Cleaned input:", secret)
