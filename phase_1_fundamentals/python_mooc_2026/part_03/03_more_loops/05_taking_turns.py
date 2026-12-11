# Programming Exercise: Taking turns
# University of Helsinki Python MOOC
#
# Task:
# Ask for a positive integer n and print numbers from 1 to n alternating
# from both ends inward (1, n, 2, n-1, ...).
#
# Sample output:
# 5 -> 1, 5, 2, 4, 3
# 6 -> 1, 6, 2, 5, 3, 4

# Thought Process :
# one end of specturm to another
# first comes starting then comes user_input until there is no between numbers
# 1 2 3 4 5 6 7 8 9 10
#Solution :
user_input = int(input("Please type in a number: "))
starting = 1
if user_input > 1 :
    print(starting)

print(user_input)
ending = user_input

total_numbers = 2


while total_numbers < user_input :
    starting = starting + 1
    print(starting)
    total_numbers = total_numbers + 1
    ending = ending - 1
    if total_numbers < user_input :
        print(ending)
    total_numbers = total_numbers + 1





