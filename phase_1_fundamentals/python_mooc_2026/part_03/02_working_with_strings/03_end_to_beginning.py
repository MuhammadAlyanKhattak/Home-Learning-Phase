# Programming Exercise: End to beginning
# University of Helsinki Python MOOC
#
# Task:
# Ask for a string and print each character in reverse order (end to start),
# one character per line.
#
# Sample output:
# "hiya" -> a, y, i, h (each on a separate line)

#Solution :

user_input = input("Please type in a string: ")
index = -1
loop_count = len(user_input) * (-1)
while  index >= loop_count  :
    print(user_input[index])
    index = index - 1

# or a cleaner simple version
# first of all in my code we dont really need index <= -1 see
# Note : not written by me above code is written by me from scratch  =
# user_input = input("Please type in a string: ")
# index = len(user_input) - 1
# while index >= 0:
#     print(user_input[index])
#     index -= 1



