# Programming Exercise: String multiplied
# University of Helsinki Python MOOC
#
# Task:
# Ask for a string and an integer amount, then print the string repeated
# that many times on one line with no extra spaces or symbols.
#
# Sample output:
# "hiya", 4 -> hiyahiyahiyahiya

#Solution :
user_string = input("Please type in a string: ")
amount = int(input("Please type in an amount: "))
user_output = user_string * amount
print (user_output)

