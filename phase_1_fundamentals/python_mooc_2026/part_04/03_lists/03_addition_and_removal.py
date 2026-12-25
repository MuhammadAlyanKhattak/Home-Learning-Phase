# Programming Exercise: Addition and removal
# University of Helsinki Python MOOC
#
# Task:
# Loop asking to add (d), remove from end (r), or exit (x) on a list starting
# empty; added value is last item + 1 (or 1 if empty). Print the list initially
# and after each operation; print "Bye!" on exit (no main guard).
#
# Sample output:
# [] -> d:[1] -> d:[1, 2] -> d:[1, 2, 3] -> r:[1, 2] -> d:[1, 2, 3] -> x: Bye!


# Write your solution here
loop_number = 1
user_list = []
print(f"The list is now {user_list}")
user_input = (input("a(d)d, (r)emove or e(x)it:"))
add_number = 1
while True:

    while user_input == "d" :
        user_list.append(add_number)
        print(f"The list is now {user_list}")
        add_number += 1
        user_input = (input("a(d)d, (r)emove or e(x)it:"))
    while user_input == "r" :
        user_list.pop(-1)
        add_number = add_number - 1
        print(f"The list is now {user_list}")
        user_input = (input("a(d)d, (r)emove or e(x)it:"))
    if user_input == "x":
        print("Bye!")
        break



