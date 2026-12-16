# Lesson 2: multi-branch decision ladder

marks = int(input("Enter your test score (0-100): "))

if marks >= 80:
    print("Grade A - Awesome job!")
elif marks >= 60:
    print("Grade B - Solid pass!")
elif marks >= 40:
    print("Grade C - Passed!")
else:
    print("Keep practicing and try again!")
