# ==========================================
# Basic Python Programs
# Author: Midhun Kumar
# ==========================================

# ------------------------------------------
# Program 1: Even or Odd Number
# ------------------------------------------

number = int(input("Enter a number: "))

if number % 2 == 0:
    print(number, "is an Even Number")
else:
    print(number, "is an Odd Number")


# ------------------------------------------
# Program 2: Eligible to Vote or Not
# ------------------------------------------

age = int(input("\nEnter your age: "))

if age >= 18:
    print("You are Eligible to Vote")
else:
    print("You are Not Eligible to Vote")


# ------------------------------------------
# Program 3: Vowel or Consonant
# ------------------------------------------

letter = input("\nEnter an alphabet: ")

if letter == "a" or letter == "e" or letter == "i" or letter == "o" or letter == "u" or letter == "A" or letter == "E" or letter == "I" or letter == "O" or letter == "U":
    print(letter, "is a Vowel")
else:
    print(letter, "is a Consonant")


# ------------------------------------------
# Program 4: Largest of Three Numbers
# ------------------------------------------

num1 = int(input("\nEnter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

if num1 >= num2 and num1 >= num3:
    print(num1, "is the Largest Number")
elif num2 >= num1 and num2 >= num3:
    print(num2, "is the Largest Number")
else:
    print(num3, "is the Largest Number")
