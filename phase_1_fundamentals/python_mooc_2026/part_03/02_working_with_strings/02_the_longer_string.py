# Programming Exercise: The longer string
# University of Helsinki Python MOOC
#
# Task:
# Ask for two strings and print whichever is longer ("<str> is longer"),
# or "The strings are equally long" if they have the same length.
#
# Sample output:
# "hey", "hiya"               -> hiya is longer
# "howdy doody", "hola"       -> howdy doody is longer
# "hey", "bye"                -> The strings are equally long


string_one = input("Please type in string 1:")
string_two = input("Please type in string 2:")
one = len(string_one)
two = len(string_two)
if one > two:
    print(f"{string_one} is longer")
elif two > one :
    print(f"{string_two} is longer")
elif one == two :
    print("The strings are equally long")

