# Programming Exercise: Does it contain vowels
# University of Helsinki Python MOOC
#
# Task:
# Ask for a lowercase string and print whether "a", "e", and "o" are found
# ("<vowel> found" or "<vowel> not found").
#
# Sample output:
# "hello there" -> a not found, e found, o found
# "hiya"        -> a found, e not found, o not found

#Solution

# vowels = "aeo"
a = "a"
e = "e"
o = "o"

while True:
    user_input = input("Please type in a string:")
    if a in user_input :
        print("a found")
    elif a not in user_input:
        print("a not found")

    if e in user_input :
        print("e found")
    elif e not in user_input:
        print("e not found")

    if o in user_input :
        print("o found")
    elif o not in user_input:
        print("o not found")

    
    break

