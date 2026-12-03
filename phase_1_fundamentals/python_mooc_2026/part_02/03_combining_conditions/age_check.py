# Programming Exercise: Age check
# University of Helsinki Python MOOC
#
# Task:
# Ask for the user's age and print an appropriate response based on whether
# the age is plausible (5 or above), under 5, or negative/implausible.
#
# Sample output:
# 13 -> Ok, you're 13 years old
# 2  -> I suspect you can't write quite yet...
# -4 -> That must be a mistake

# Solving = 
age = int(input("What is your age? "))

# the conditions = 
if age >= 5:
    print(f"Ok, you're {age} years old")
elif    0 <= age <= 5 :
    print("I suspect you can't write quite yet...")

else:
    print("That must be a mistake")
