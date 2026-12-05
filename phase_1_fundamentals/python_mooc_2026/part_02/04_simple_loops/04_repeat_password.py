# Programming Exercise: Repeat password
# University of Helsinki Python MOOC
#
# Task:
# Ask for a password, then repeatedly ask to repeat it until it matches,
# printing "They do not match!" on mismatch and "User account created!" once matched.
#
# Sample output:
# Password: sekred
# Repeat password: secret
# They do not match!
# Repeat password: cantremember
# They do not match!
# Repeat password: sekred
# User account created!

#Solution =
# 1 : Take two input
# 2: check ==
# 3: if not loop again until condition of == equal
password = (input("Password:"))
while True:

    repeat_password =  (input("Repeat Password:"))

    if password != repeat_password:
        print("They do not match!")

    elif repeat_password == password:
        print("User account created!")
        break

