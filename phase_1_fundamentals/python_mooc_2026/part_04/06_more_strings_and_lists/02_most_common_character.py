# Programming Exercise: Most common character
# University of Helsinki Python MOOC
#
# Task:
# Define most_common_character(text) taking a string and returning the character
# with the highest occurrence count (first in string order on ties).
#
# Sample output:
# "abcdbde"             -> b
# "exemplaryelementary" -> e



# Write your solution here
def most_common_character(first_string):
    current_character = []
    for i in first_string :
        current_character.append(i)
    current_character_count = []
    character_total_list_count = []
    for i in current_character :
        current_character_count =  current_character.count(i)
        character_total_list_count.append(current_character_count)
        # now we have value of each character
    max_character = max(character_total_list_count)
    index = 0

    # now i know the first max character in the list max took the first max one and now i know the number but now i have to connect it back to the string position what i  can do it i do a loop and the moment it find the max_character in the sentence it gives it back to be simple i do for loop looping max_character thru the input characters one by one index and the moment it equal == we just return the value    so max_character loop in first_string  cannot do for loop
    while max_character != character_total_list_count[index] :
        index += 1
    return (first_string[index])







if __name__ ==  "__main__" :
    first_string = "aabbbbc"
    print(most_common_character(first_string))
    #b
    second_string = "exemplaryelementary"
    print(most_common_character(second_string))
    #e
