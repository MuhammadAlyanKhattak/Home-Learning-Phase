# Programming Exercise: Star-studded
# University of Helsinki Python MOOC
#
# Task:
# Ask for a string and print each character on its own line followed by '*'
# on its own line (no main guard).
#
# Sample output:
# "Python" -> P, *, y, *, t, *, h, *, o, *, n, *

# Write your solution here
user_input = input("Please type in a string: ")
for i in user_input :
    print(i)
    print("*")
