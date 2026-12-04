# Programming Exercise: Shall we continue?
# University of Helsinki Python MOOC
#
# Task:
# Print "hi" and ask "Shall we continue?" in a loop until the user inputs "no",
# then print "okay then" and stop.
#
# Sample output:
# hi
# Shall we continue? yes
# hi
# Shall we continue? oui
# hi
# Shall we continue? jawohl
# hi
# Shall we continue? no
# okay then


# Solution :

while True:
    print("hi")
    user_input = input("Shall we continue? ")
    if user_input == "no":
        break

print("okay then")

