# Programming Exercise: Same word twice
# University of Helsinki Python MOOC
#
# Task:
# Loop asking for words until a duplicate is entered, then print
# "You typed in <n> different words" and exit (no main guard).
#
# Sample output:
# once, upon, a, time, upon -> You typed in 4 different words


# Thought Process :
# so take Word in a loop
# keep looping the Word as input until two same words are written which mean i must keep track of each word for example Word = "apple" so it must be assigned saved ina variable the second third word and if it , see any out of all words saved see any that is present > 1 times then i will break the loop and then count all the words beside the latest input maybe append can work here
# Write your solution here
loop_count = 0
same_word = 0
word_list = []
while True  :
    word = input("Word:")
    current_word = word
    word_list.append(word)
    word_list_length = len(word_list) - 1
    loop_count = 0
    same_word = 0
        # see if word input is equal to anyone of the index present in the word_list this mean i gotta loop from 0 to last index and check wheter word = that 'index
        # i take w as 0 and n as 1 and m as 2
        # we dont need to check 0index as its gonna be same as word so start with 1 this way
        # so basically i need to check current word with all the index that i its present in any if yes stop the loop but here is a problem what if its at 0 then word is and index 0 is same
        # so what i can do is say if word is in word_list more than 1 time so its fixed
        # and for differenct word its simple len(word_list) - 1 = answer -1 due to only one being common and all  other being different .
        # if word = word_list[0]
        # word =  a and b and c  = 2

    while   loop_count <= word_list_length :
        if word ==  word_list[loop_count] :
            same_word +=1
        loop_count += 1

    if same_word > 1 :
        print(f"You typed in {word_list_length} different words")
        break




