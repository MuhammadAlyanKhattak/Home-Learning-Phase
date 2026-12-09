# Programming Exercise: The second occurrence
# University of Helsinki Python MOOC
#
# Task:
# Ask for a string and a substring; print the index of the second non-overlapping
# occurrence ("The second occurrence of the substring is at index <i>."), or
# "The substring does not occur twice in the string." if fewer than two exist.
#
# Sample output:
# "abcabc", "ab"      -> The second occurrence of the substring is at index 3.
# "methodology", "o"  -> The second occurrence of the substring is at index 6.
# "aybabtu", "ba"     -> The substring does not occur twice in the string.


# Thought process :
# the only  condition there will be a print is if the user_character is present 2 times thats it not 1 time not 0 time just two time
# i have been able to get the position of first occurence somehow i have to make formula so it looks for the user_character ahead of it
# what if i cut first occurence number from the user_input so remaining is the words after it ?
# abcabc for eg
# it come at 0 to 2
# what if   abcabc - abc  = abc
#  occurence 2 = user_input.find(user_character)
# the challange is how to find the last number here because .find will give the first number somehow if we get the last number we can get it tho like
# we can do [occurence:]
# so if we somehow
# find the last character of user_character than we can cut out the whole
#okay how do we find same two instances of the same character
# we can build a loop which check the first one and then second one
# but we cannot really cut anything we have to have a whole user_character to make it simple to understand and all that so but we cant loop thru one adn one because then what if user_character is multiple character then what will we do we can say start looking for user_character after the last character of user_character but then hwo can ew know the last position of the user_character in user_input so we can start ahead of it ?
# or can we can take another approach but what approach another ?
# for now lets forget occurence 1 and lets make ti so we can print occurence 1
# why not after first occurencec like 0 or 1 whatever we say if in

#Things to remember
# index will be always -1 if the specific character was not found by the method .find
# in c it was 2 behind
#
#Solution =
user_input = input("Please type in a string: ")
user_character = input("Please type in a substring: ")
user_character_length = len(user_character)
find_user_character = user_input.find(user_character)
occurence = find_user_character + user_character_length
if user_character in user_input  :
    user_input = user_input[occurence:]
    if user_character in user_input:
        occurence_two = user_input.find(user_character)
        user_input_overlap = user_input[occurence_two:]
        print(f"The second occurrence of the substring is at index {occurence_two + occurence}. ")
if user_character not in user_input:
        print("The substring does not occur twice in the string.")




