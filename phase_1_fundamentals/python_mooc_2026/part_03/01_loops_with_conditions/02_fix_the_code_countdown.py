# Programming Exercise: Fix the code: Countdown
# University of Helsinki Python MOOC
#
# Task:
# Fix the loop and countdown logic without using "while true" so it counts down
# from the input number to 1, then prints "Now!".
#
# Sample output:
# Are you ready?
# Please type in a number: 5
# 5
# 4
# 3
# 2
# 1
# Now!

# Original buggy code:
# print("Are you ready?")
# number = int(input("Please type in a number: "))
# while number = 0:
# print(number)
# print("Now!")



# Fix the program
print("Are you ready?")
number = int(input("Please type in a number: "))
while number != 0:
    print(number)
    number = number - 1

print("Now!")
