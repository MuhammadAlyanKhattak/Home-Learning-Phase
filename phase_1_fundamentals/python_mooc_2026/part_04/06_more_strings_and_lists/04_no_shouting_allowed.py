
# Thought process :
# so if and only one condition if all character are UPPER then dont print thats it so what i can do is from my_list loop thru every one and use built in function to see if all upper if yes dont print if no print
#
# Steps :
#
def no_shouting(my_list):
    output_list = []
    for i in my_list :

        if i.isupper() == False :
            output_list.append(i)
    return output_list



if __name__ == "__main__":
    my_list = ["ABC", "def", "UPPER", "ANOTHERUPPER", "lower", "another lower", "Capitalized"]
    pruned_list = no_shouting(my_list)
    print(pruned_list)
# ['def', 'lower', 'another lower', 'Capitalized']
