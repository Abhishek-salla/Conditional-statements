# Random Number Odd or Even

import random

number = random.randint(1, 100)

print("Generated Number:", number)

guess = input("Guess whether the number is Odd or Even: ").lower()

if number % 2 == 0:
    actual = "even"
else:
    actual = "odd"

if guess == actual:
    print("Correct! The number is", actual + ".")
else:
    print("Wrong Guess!")
    print("The number is", actual + ".")