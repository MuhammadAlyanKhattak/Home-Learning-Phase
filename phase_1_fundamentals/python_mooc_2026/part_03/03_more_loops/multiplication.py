# Programming Exercise: Multiplication
# University of Helsinki Python MOOC
#
# Task:
# Ask for a positive integer n and print all "a x b = c" lines for a and b from 1 to n.
#
# Sample output:
# 2 -> 1 x 1 = 1, 1 x 2 = 2, 2 x 1 = 2, 2 x 2 = 4
# 3 -> 1 x 1 = 1 ... 3 x 3 = 9
# Thought process :
# i gotta do multiplications until the lines of code matches the multiplication of the user_nput
# user_input x user_input
# 1,2,3,4,---- so on multipled by user_iput limit

#Solution :
user_input = int(input("Please type in a number: "))
sentences = user_input * user_input
inner_loop_starting_value = 1
outer_loop_starting_value = 1

while outer_loop_starting_value <= user_input :

    while inner_loop_starting_value <= user_input :
        inner_answer = outer_loop_starting_value * inner_loop_starting_value
        print(f"{outer_loop_starting_value} x {inner_loop_starting_value} = {inner_answer}" )
        inner_loop_starting_value += 1

    outer_loop_starting_value += 1
    inner_loop_starting_value = inner_loop_starting_value - user_input






