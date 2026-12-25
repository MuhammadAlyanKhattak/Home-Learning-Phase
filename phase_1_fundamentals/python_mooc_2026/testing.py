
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


    while   loop_count <= word_list_length :
        if word == word_list[loop_count] :
            same_word +=1
        loop_count += 1

    if same_word > 1 :
        print(f"You typed in {word_list_length} different words")
        break




