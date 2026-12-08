# Programming Exercise: Substrings, part 2
# University of Helsinki Python MOOC
#
# Task:
# Ask for a string and print all suffixes/substrings ending at the last character
# from shortest to longest, one per line.
#
# Sample output:
# "test" -> t, st, est, test

#Solution :
user_input = input("Please type in a string: ")
count_input = len(user_input)

user_output = ""
count_output = 0
position = count_input - 1
while count_output < count_input  :
    user_output = (user_input[position:])
    position = position - 1
    count_output =  count_output + 1

    print(user_output)
