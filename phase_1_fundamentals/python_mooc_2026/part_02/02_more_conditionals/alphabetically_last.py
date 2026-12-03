# Programming Exercise: Alphabetically last
# University of Helsinki Python MOOC
#
# Task:
# Ask for two lowercase words and print whichever comes alphabetically last
# ("<word> comes alphabetically last."), or "You gave the same word twice." if equal.
#
# Sample output:
# car, scooter -> scooter comes alphabetically last.
# zorro, batman -> zorro comes alphabetically last.
# python, python -> You gave the same word twice.


#Solution =

# Assuming all input words will be lower case 
# Taking input = 
word_one = input("Please type in the 1st word:")
word_two = input("Please type in the 2nd word:")


# checking which comes last alphabetically :
if word_one > word_two: 
    print(f"{word_one} comes alphabetically last.")
elif word_one < word_two:
     print(f"{word_two} comes alphabetically last.")
else:
     print("You gave the same word twice.")