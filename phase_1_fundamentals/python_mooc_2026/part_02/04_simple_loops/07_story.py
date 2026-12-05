# Programming Exercise: Story
# University of Helsinki Python MOOC
#
# Task:
# Part 1: Keep asking for words until "end" is entered, then print the joined story.
# Part 2: Also stop if the same word is entered twice in a row.
#
# Sample output:
# Once, upon, a, time, there, was, a, girl, end -> Once upon a time there was a girl
# It, was, a, dark, and, stormy, night, night -> It was a dark and stormy night

#Solution :
user_words = ""
first_round = ""
while True :
    # i choose a
    #a comes back
    #i choose b
    # i choose c

    user_word = (input("Please type in a word: "))
    if user_word == first_round:
        print(f"{user_words}")
        break
    first_round = user_word

    # a becomes user_words + space

    if user_word != "end":

        user_words += user_word + " "
    # userwords = user_words + space + user_word + space
    # a b
    # so user_words have become a b
    # user_words was a b previously so now c is added and it become abc thats how the loop works

    if user_word == "end":
         #so when end is written i would not want it to print
         print(f"{user_words}")
         break

         # why do break not work if i place its place 4 identation back ?

    # if two words wrote same twice ina  row



