# Programming Exercise: From negative to positive
# University of Helsinki Python MOOC
#
# Task:
# Ask for a positive integer N and print all integers from -N to N inclusive,
# skipping 0, each on its own line (no main guard).
#
# Sample output:
# 4 -> -4, -3, -2, -1, 1, 2, 3, 4


# Write your solution here
user_input = int(input("Please type in a positive integer: "))
negative_num = -user_input
for i in  range(negative_num,  user_input + 1  , 1  )  :
    if i != 0 :
        print(i)

