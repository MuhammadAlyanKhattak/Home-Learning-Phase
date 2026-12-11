# Programming Exercise: Flip the pairs
# University of Helsinki Python MOOC
#
# Task:
# Ask for a positive integer n and print numbers from 1 to n with consecutive pairs
# swapped (2 before 1, 4 before 3, etc.; a trailing odd number stays last).
#
# Sample output:
# 5 -> 2, 1, 4, 3, 5
# 6 -> 2, 1, 4, 3, 6, 5

#Thought Process:
# a very unique and different kind of problem
# it first take a input then
# on every loop print out a pair but opposite so instead of (1,2)
# it prints out (2,1) or instead of (6,5) it prints out (5,6)
#there must be a formula or something behind it that is making it do this
# that must be dynamic universal kind of
# if user_input = 6 lets say
# it always start with first pair till the output
# its very random so its hard to know whats the math going on behind it or formula
# the harder part is not the code but rather the finding out math
# one thing i noticed one is even then odd then even then odd such as (4,3) second trend is it that
#  lets suppose 2  pair and number 1 and 2 in each
# Pair 1 = (1,2)
# Pair 2 = (2,4)
# first we would start with a even number so its 2 is the first even number after 0
# we will do the next odd number by first number of a pair - 1 = 1
# now add + 2 to first character
# now first number is 4 and then again do -1 and make it odd
# now that is 3 now same again
# 4 + 2 = new word first pair number = 6
# then 6-5 = 1
# but if its like 5 then idk what to do just that that odd number and put it
# i kinda figured out the math and could be wrong but gotta code it and
#then as the code goes make improvement
# i think first number is in outer loop and second number in a pair is inner loop

# there are two situation either the person write the odd number second number of the
# pair or first even number i have to take in both situation for now i am coding simple
# lets imagine the user will only write the first word not second first we do that
# then we will think for second

# basic barebone formula is done
#Solution :
# to go to next odd number its simple even number - 1
# after that odd number to go to next even is
# previous even number + 2

user_input = int(input("Please type in a number: "))
counting_up = 2
checking_odd = 0
if user_input == 1 :
        print("1")
while counting_up <=  user_input and checking_odd < user_input :
    print(counting_up)

    # First number isalways 2 so 2 comes and +1 so now the first even + odd number is printed
    if  counting_up % 2 == 0 :
        even_number = counting_up
        counting_up += 1
# odd number =
    if counting_up <= user_input :
        odd_number = counting_up - 2
        print(odd_number)
        # checking_count = counting_up + 2
        checking_odd = odd_number + 2
        if checking_odd == user_input :
            # odd_number = checking_count
            print(checking_odd)

    # if odd_number
    # now first time is done now we gotta make it so sure that if
    if counting_up % 2 != 0 and counting_up <= user_input:
        counting_up = even_number + 2 # 4


    else  :
        counting_up = counting_up - 2
        print(counting_up)
        counting_up = counting_up + 2
        checking_odd = 3





