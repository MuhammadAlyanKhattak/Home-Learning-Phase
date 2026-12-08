# Programming Exercise: Find the first substring
# University of Helsinki Python MOOC
#
# Task:
# Ask for a word (at least 3 chars) and a single character; print the first 3-char
# slice starting at that character if found with at least 2 chars remaining, else print nothing.
#
# Sample output:
# "mammoth", "m" -> mam
# "banana", "n"  -> nan
# "tomato", "x"  -> (no output)
# "python", "n"  -> (no output)



# Thought Process:
# So i can always print and find the first character they want from the word now the challange is :
# Print the two words afterward thats it
# So , how can i ?
# I can make a loop to add 2 character after it and then stop
# how to make it so it print 2 character after the first one that i have already solved ?
# it can i can + 1             two time on a loop and then stop once its 2
# so lets say loop_count = 0
# while loop count < 2
# print character position + 1
# so lets say its 0 i woudl want to print 0 1 and 2 0 is solved
# it goes thruo the loop first it add 0+1 = 1 and print it and then 1+1 = 2    now the equal to 2 we said only start the loop if its below 2 so it will stop
# as last word = first word + 2
# formual to know total will be =  total words - character position should be
# 7 - [characterposition] (6) = 1
# if  the 1 is 2 then include it else not and - 2
#Solution :
user_input = input("Please type in a word: ")
character = input("Please type in a character: ")
length_input = len(user_input)

character_position = user_input.find(character)

answer = length_input - 1  - character_position
loop_count = 0
last_word = character_position + 3
#





if loop_count <= 2 and answer >= 2 and character in user_input:
    print(user_input[character_position:last_word])










