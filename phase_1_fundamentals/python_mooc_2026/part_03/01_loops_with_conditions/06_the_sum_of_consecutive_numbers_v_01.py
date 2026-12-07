# Programming Exercise: The sum of consecutive numbers, version 1
# University of Helsinki Python MOOC
#
# Task:
# Ask for a limit (>= 2) and sum consecutive integers starting from 1
# (1 + 2 + 3 + ...) until the sum reaches or exceeds the limit, then print the sum.
#
# Sample output:
# 2  -> 3
# 10 -> 10
# 18 -> 21

#Solution :
limit = int(input("Limit: "))
user_output = 0
addition = 0
while user_output < limit :
    addition = addition + 1
    user_output  = user_output + addition
    if user_output >= limit :
        print(user_output)

