# Programming Exercise: First letters of words
# University of Helsinki Python MOOC
#
# Task:
# Ask for a sentence and print the first letter of each word on a separate line.
#
# Sample output:
# "Humpty Dumpty sat on a wall" -> H, D, s, o, a, w (each on a separate line)


#Thought Process :
# I have to take each word first character and print it line by line :
#What i know it needs =
# 1: it certainly need a loop and enter control end= "" and print () tricks
# 2: the first challange is knowing each word first letter first of all the letters are like it captures the data of wheter its upper or lowercase
# 3: but right now how to find the word first character ?
# there must me a syntax or something for it it cant be manually done because its so dynamic and change so idk what is it  well there is one thing that is static that is the space "" the example dont tell but its clearly that once u press spacebar or space it take that as first character of a word so i can put it in a loop where the moment if find a space in there input it print the next character so like this if space is on 0 it will print 1 and then stop go back to the loop and then it will skip 0 as it was already used that mean there is a loop counter to + 1 so itn start 1 where first space was and then it goes lets say index [4] there is space it will print out next one and then start with > 5 so lets code it
# i know a problem i solved which would go thru each index but i will try to code from scratch myself but its a fact any word start from index 0 so start from there and add + 1 to index + 1 is static i will add + 1 always
# my method only works if the rule is for seperate word is a space between them which should be as each time it output a different word it just a space between them what if its two spaces well then what i have to see then that is a one thing too what if ther ar 10 spaces  that is confusing now well we will see
# my solution have one flaw it dont account for multiple spaces
# well if there is a space it will go ahead and go ahead until it find  a a character that can be done too and then print it but i ahve to tell it if its = "" skip and go and go until it isint == "" then print
# so i did idk i think something smart i am have index_increase seperate which will be cool as i will be able to see the current checking_character position if the index fine or not which will help in its loop

#Solution :
user_input = input("Please type in a sentence: ")
total_character = len(user_input) - 2
# print(total_character)
# print(user_input[total_character])

index_increase = 0
checking_character = user_input[index_increase]





#     # this below condition will check the space and skip on loop agian and again until it reach a character that is not space so any character . and when it does after 10 space lets say go to other word its 100 % a seperate word character as the example dont include any special character or anything we dont care about that
#     # i can do one round of going but now i have to code it so it loops until it reaches last character but how ?
#     # i can take total character make it -1 and make a condition that as long as index increase is equal to that continue as it get greater stop as there are no words not i gotta make the outerloop so it continues after the first character 1

while index_increase < total_character :


    while checking_character == " ":
         index_increase = index_increase + 1
         checking_character = user_input[index_increase]
         continue
    if checking_character != " ":
        print(f"{checking_character}")
        while checking_character != " " and index_increase <= total_character :
            index_increase += 1
            checking_character = user_input[index_increase]
            continue









