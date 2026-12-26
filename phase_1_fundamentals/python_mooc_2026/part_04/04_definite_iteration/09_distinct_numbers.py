# Programming Exercise: Distinct numbers
# University of Helsinki Python MOOC
#
# Task:
# Define distinct_numbers(my_list) taking a list of integers and returning a new
# list with each unique value once in ascending order.
#
# Sample output:
# [3, 2, 2, 1, 3, 3, 1] -> [1, 2, 3]


# Write your solution here
# Thought Process :
# to only get out unique number i have to take ina  loop and see if a value present > 1 time then store it in a list and return it
# Role of each variable
# og_len_list  == is for the original len list so our comparing_single_number dont exceed the actual total number and stop when needed
def distinct_numbers(my_list) :

    len_my_list = len(my_list)
    index_position = 0
    my_list_index = my_list[index_position]
    same_word = 0
    comparing_single_number = 0
    comparing_number =  my_list[comparing_single_number]


    while True :
        # this is the loop that will go thru each number in the list
        # i would need a loop that store values and if same_value > 1 it return the value onto a list that will be return to function
        while index_position < len_my_list:
            if comparing_number == my_list_index :
                same_word += 1

            index_position +=  1
            if index_position < len_my_list :
                my_list_index = my_list[index_position]


            if same_word == 1 and index_position >  len_my_list - 1 :
                comparing_single_number += 1
                index_position = 0
                my_list_index  =  my_list[index_position]
                same_word =  0
                if comparing_single_number < len_my_list :

                    comparing_number =  my_list[comparing_single_number]
                if comparing_single_number >= len_my_list :
                    break

            if same_word > 1  :
                index_position = index_position - 1
                del my_list[index_position]
                # if comparing_single_number < index_position :
                #     comparing_single_number +=  1
                if comparing_single_number > index_position :
                    comparing_single_number = comparing_single_number - 1
                if comparing_single_number <  len_my_list :
                    comparing_number =  my_list[comparing_single_number]
                    index_position = 0
                    my_list_index =  my_list[index_position]
                    same_word =  0
                    len_my_list = len(my_list)
                if comparing_single_number >= len_my_list :
                    index_position +=  1


            # elif same_word <= 1 :
        ordered = sorted(my_list)
        return ordered





if __name__ == "__main__":
    my_list = [3, 2, 1, 3, 2, 1, 3, 2, 1]
    print(distinct_numbers(my_list)) # [1, 2, 3]
