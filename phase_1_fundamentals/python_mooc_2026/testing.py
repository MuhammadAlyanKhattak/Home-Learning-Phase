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
    index_position  = len(first_word(sentence))
    og_index_position = len(first_word(sentence))
    while sentence[index_position] == " ":
        index_position += 1
        og_index_position += 1
    while sentence[index_position] != " " :
    # when i run   len(first_word(sentence)) it have to do the function again and take the len which is 4
        current_index = sentence[og_index_position:index_position]
        index_position += 1
        current_index = sentence[og_index_position:index_position]
    return current_index
if __name__ == "__main__":
     sentence = "it was a dark and stormy python"
     print(first_word(sentence)[1])
    #  print(second_word(sentence))






