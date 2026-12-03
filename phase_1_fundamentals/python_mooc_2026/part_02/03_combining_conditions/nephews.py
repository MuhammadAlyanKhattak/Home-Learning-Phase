# Programming Exercise: Nephews
# University of Helsinki Python MOOC
#
# Task:
# Ask for a name and identify if it matches Donald Duck's nephews (Huey, Dewey, Louie),
# Mickey Mouse's nephews (Morty, Ferdie), or neither.
#
# Sample output:
# Morty -> I think you might be one of Mickey Mouse's nephews.
# Huey  -> I think you might be one of Donald Duck's nephews.
# Ken   -> You're not a nephew of any character I know of.

give_name = input("Please type in your name:")

if give_name in ["Huey" , "Dewey" , "Louie"]:
    print("I think you might be one of Donald Duck's nephews.")

elif give_name in ["Morty" , "Ferdie" ] :
    print("I think you might be one of Mickey Mouse's nephews.")
else:
    print("You're not a nephew of any character I know of.")