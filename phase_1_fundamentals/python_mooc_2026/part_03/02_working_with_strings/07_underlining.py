# Programming Exercise: Underlining
# University of Helsinki Python MOOC
#
# Task:
# Loop asking for strings and print each string with a matching line of "-"
# underneath; stop when an empty string is entered.
#
# Sample output:
# "Hi there!"    -> Hi there! followed by 9 dashes ("---------")
# "This is a test" -> This is a test followed by 14 dashes
# "a"            -> a followed by "-"
# ""             -> stop


#Solution :

while True:
    user_input = input("Please type in a string: ")
    if user_input == "":
        break
    print(user_input)
    print("-" * len(user_input))

