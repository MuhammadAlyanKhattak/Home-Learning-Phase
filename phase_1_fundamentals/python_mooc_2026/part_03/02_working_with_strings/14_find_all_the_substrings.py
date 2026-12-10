# Programming Exercise: Find all the substrings
# University of Helsinki Python MOOC
#
# Task:
# Ask for a word (at least 3 chars) and a character; print every 3-character
# substring starting with that character (each on its own line).
#
# Sample output:
# "mammoth", "m" -> mam, mmo, mot
# "banana", "n"  -> nan


#Thought process :
# lets say mammoth
# it should print out
#mam
#mmo
#mot
# first thing is it goes left to right so start from 0
#its on a loop
#what should the loop condition be to start ?
# it should take the character and then
#print two words ahead of it
# then after printing it thats one loop which is =
# character_position = user_input.find(character)
# while user_input[0] == character :
#
#


#Solution :







# to loop thru each character
word = input("Please type in a word: ")
character = input("Please type in a character: ")
current_word = word[0]
character_position_in_word =  word.find(character)
remaining_character = len(word) - character_position_in_word - 1
word_length = len(word)
while True:
    if word_length <= 2:
        break
    if current_word != character:
        remaining_character = remaining_character - 1
        current_word = word[1]
        word = word[1:]
        word_length = word_length - 1

    if current_word == character and word_length >= 3 :
        remaining_character = remaining_character - 1
        print(word[:3])
        current_word = word[1]
        word = word[1:]
        word_length = word_length - 1



