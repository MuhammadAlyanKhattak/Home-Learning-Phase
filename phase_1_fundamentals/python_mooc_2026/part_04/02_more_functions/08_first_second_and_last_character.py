# Programming Exercise: First, second and last words
# University of Helsinki Python MOOC
#
# Task:
# Define first_word(text), second_word(text), and last_word(text) to return
# the first, second, and last space-separated words of a string with at least two words.
#
# Sample output:
# "it was a dark and stormy python" -> it, was, python
# "it was" -> was, was



# Thought Process :
# first word would be not space nor last
# the logical thing is go up one index first and when first space come say its first_word
# and then space come skip it and then the first word after it is second character keep looping up in index of character until next space " " and then when u find it go until u find something that != " " and go to last one will see lets solve first one and stopping at space
# Write your solution here
def first_word(sentence) :
    index_position = 0
    while sentence[index_position] != " " :
        # +1 into index and keep going until u stop at " "
        current_index =  sentence[:index_position]
        index_position += 1
        current_index =  sentence[:index_position]
    #  index_position has the value which is the space " " (4) , so i can need to continue with index_position and stop when index_position != " "

    return current_index

def second_word(sentence):
    # index_position = the ending index to stop printing
    index_position  = len(first_word(sentence))
    # og_index_position = the starting position of index to start printing
    og_index_position = len(first_word(sentence))
    while sentence[index_position] == " ":
        index_position += 1
        og_index_position += 1
    while sentence[index_position] != " " :
    # when i run   len(first_word(sentence)) it have to do the function again and take the len which is 4
        current_index = sentence[og_index_position:index_position]
        index_position += 1
        current_index = sentence[og_index_position:index_position]
        if  index_position >= len(sentence):
            return current_index
    if index_position < len(sentence) :
        return current_index

def last_word(sentence):
    ending_index_position = len(sentence) - 1
    index_position = ending_index_position
    starting_index_position = sentence[index_position]
    current_character = index_position
    #  with this loop i will go back from -1 until i find the first " " and stop there
    while  current_character !=  " ":
        starting_index_position = sentence[index_position:ending_index_position + 1 ]
        index_position = index_position - 1
        current_character = sentence[index_position]
    return starting_index_position


# You can test your function by calling it within the following block
if __name__ == "__main__":
    sentence = "first second second"
    print(first_word(sentence))
    print(second_word(sentence))
    two_word_length = len(first_word(sentence)) +  len(second_word(sentence)) + 1
    # print("is two world length = " ,  two_word_length)
    if  two_word_length < len(sentence):
        print(last_word(sentence))
