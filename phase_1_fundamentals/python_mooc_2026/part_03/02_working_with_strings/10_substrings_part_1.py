# Programming Exercise: Substrings, part 1
# University of Helsinki Python MOOC
#
# Task:
# Ask for a string and print all prefixes/substrings starting at index 0
# from shortest to longest, one per line.
#
# Sample output:
# "test" -> t, te, tes, test
# to solve it the pattern i can see is that it start with the first index until last
# we already know the first position tho in index which is always 0 but about last its -1
# so if we know  the last and first position lets print it so we know for sure it work =
#print(user_input[0])
#print(user_input[-1])
# so with this formula we know when to start vs stop
# but now we gotta print the inside dynamically we can dothis
# we can make -1 = var
# and make a conditionon loop
# the flow we gotta print one substring each time which mean adding +1 each time
# getting stuck here we gotta start with 0 and end at -1 but how can we print the middle as middle will start with -2 and start after 0 will be always 1
# what if we calculate total number of user_input char
# and then start with 0 print it
# then 1 then 2 and until ti reaches the last one which is we already calculated
# example
# var = "test"
# len(var) == 5
# minusone = -1
# user_output = ""
# while len(user_output) < len(var):
# so as lonng as its smaller than  5
 #print(var[-1+1])
#minusone = -1+1=0



# user_output = (user_input[0])
# print(user_output)
#Solution :
user_input = input("Please type in a string: ")
# number = len(user_input)
# input_math = len

# output_math = len(user_output)
addition = 1
user_output = ""

while  len(user_input) > len(user_output):
    user_output  = (user_input[0:addition])
    addition = addition + 1
    print(user_output)


