# Programming Exercise: Numbers
# University of Helsinki Python MOOC
#
# Task:
# Ask for an upper limit integer and print all integers strictly between 0 and the limit
# (without using "while true"). the big T
#
# Sample output:
# Upper limit: 5
# 1
# 2
# 3
# 4

#Solution :

user_input = int(input("Upper limit:"))
track = user_input
start = 0
while user_input > 0 and start < track:
    start = start + 1
    if start < track:
        print(start)






