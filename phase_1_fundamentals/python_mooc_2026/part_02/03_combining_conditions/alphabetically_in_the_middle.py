# Programming Exercise: Alphabetically in the middle
# University of Helsinki Python MOOC
#
# Task:
# Ask for three letters (same case) and print whichever comes alphabetically
# in the middle ("The letter in the middle is <letter>").
#
# Sample output:
# x, c, p -> The letter in the middle is p
# C, B, A -> The letter in the middle is B

# Solution =
# The concept to solution =
# 1: First of all the letters maybe lowercase or uppercase all
# 2: i will ask for  3 letters
# 3: i have to give the response that in these 3 letters what is the letter that will be in the middle based on alphabetical order

# So to solve this first i need to :
# Ask for three alphabets input
# Then apply condition to get what i want =

letter_one = input("1st letter:")
letter_two = input("2nd letter:")
letter_three = input("3rd letter:")

if letter_one <  letter_two and letter_one > letter_three or letter_one >  letter_two and letter_one <  letter_three :
     print(f"The letter in the middle is {letter_one}")


elif letter_two <  letter_one and letter_two > letter_three or letter_two >  letter_one and letter_two < letter_three :
    print(f"The letter in the middle is {letter_two}")


else  :
     print(f"The letter in the middle is {letter_three}")


#letter_three < letter_one and letter_three > letter_two
