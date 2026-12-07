# Programming Exercise: The sum of consecutive numbers, version 2
# University of Helsinki Python MOOC
#
# Task:
# Ask for a limit (>= 2) and sum consecutive integers from 1 until sum >= limit,
# printing "The consecutive sum: 1 + 2 + ... = <sum>".
#
# Sample output:
# 2  -> The consecutive sum: 1 + 2 = 3
# 10 -> The consecutive sum: 1 + 2 + 3 + 4 = 10
# 18 -> The consecutive sum: 1 + 2 + 3 + 4 + 5 + 6 = 21

#Solution =

user_input =  int(input("Limit:"))
addition = 0
user_output = 0
middle = ""


while   user_output  <  user_input :
    addition = addition + 1
    # addition became 1 on first loop round
    # addition became 2
    user_output = user_output + addition

    # if addition == 1:
    #     middle = middle +  str(addition)
    if addition > 1:

        middle = middle + " + " +  str(addition)
    # that  1 is stored into middle
    # that 2 is stored into middle
    #so on second loop middle became =
    # so middle is 1 and str(addition)
    # is two so both string combined and its 12 as it aint int so it wont add up
    # we needed the if addition + because we dont want + at 1



    if user_output >= user_input:
     print(f"The consecutive sum: 1{middle} = {user_output}")

