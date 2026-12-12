# Programming Exercise: The first character
# University of Helsinki Python MOOC
#
# Task:
# Complete first_character(text) so it prints the first character of text.
#
# Sample output:
# "python"     -> p
# "yellow"     -> y
# "tomorrow"   -> t
# "heliotrope" -> h
# "open"       -> o
# "night"      -> n

# Thought Process :


# Solution :
def first_character(text):
# write your code here
    text = textp[0]
    print(text)
#
# testing the function:
if __name__ == "__main__":
    first_character('python')
    first_character('yellow')
    first_character('tomorrow')
    first_character('heliotrope')
    first_character('open')
    first_character('night')
