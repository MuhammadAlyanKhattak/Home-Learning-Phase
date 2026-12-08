# Programming Exercise: Right-aligned
# University of Helsinki Python MOOC
#
# Task:
# Ask for a string (up to 20 chars) and print it right-aligned to width 20,
# padding the left with "*" characters.
#
# Sample output:
# "python"              -> **************python
# "alongerstring"       -> *******alongerstring
# "averyverylongstring" -> *averyverylongstring

#Solution =
user_input = input("Please type in a string: ")
added_string = "*"
while  len(user_input) < 20:
# if len(user_input) < 20:
    user_input = "*" + user_input

# if input_length == 20:

print(user_input)

