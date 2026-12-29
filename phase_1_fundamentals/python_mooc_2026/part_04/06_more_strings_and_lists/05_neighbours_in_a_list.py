# Programming Exercise: Neighbours in a list
# University of Helsinki Python MOOC
#
# Task:
# Define longest_series_of_neighbours(my_list) taking a list of integers and
# returning the length of the longest contiguous run where adjacent items differ by 1.
#
# Sample output:
# [1, 2, 5, 7, 6, 5, 6, 3, 4, 1, 0] -> 4

# Write your solution here
# Concept
# Logic :
# So the thing is we will tell the number of longest streak a streak that will be longest is if u keep moving and with + 1 and - 1 and which ever has the longest streak wins and the streak number is out
# i have to write 2 checks one is going backward and one is forward the one that wins is going there first step would be the forward one i loop thru each character if the next one +1 then i can move the moment it isint +1 i will like reset one counter that is counting the number of chain into 0 and continue
# Steps
# 1: Forward check :
# 2: make a for in my_list loop .
# 3: now chain_lenght variable to count the streak
# 4 : chain length increase if how can i verify that next word is +1 ?? i think i can by what if for first loop i start and then on second i have saved the first loop i value for example 1 and then second one is 2 so now i will do 2-1=1 if that variable answer is 1 we continue if not chain_length is 0 and we continue lets say it continue next is 4 for nwo chain length is 1 right now next one is 3 so we do this it goes and again happen on loop now 3-1=1 now its the count is 2 now next is 5 lets do 5-3=2 ooh no no the other if condition that is != 1  now that say chain_length reset to 0 and keep going now next is 4 and then 3 so now start again keep going until loop come to end and we will ahve the largest no we gota keep the chain each length ina  list and compare to max and then that chain_lenght is the answer  so chainlength values iwll be in list compared at the end  ,, in first loop we dont do the calculation tho  when does first value change vs second tho ?

# all solution was wrong it can be [4,3,4,3,4] so the formual was wrong of second - first = 1
# now what i can say is that the next one can be either -1 or +1 this way i only need one loop not two comparing
# so only time it goes forward is if current number +- 1 =  next_word = chain continue
def longest_series_of_neighbours(my_list) :
    loop = 0
    chain_length = 1
    user_output = []
    total = len(my_list)
    for i in my_list :
        if loop == 0 :
            first_number = i
            loop = 1

        elif loop != 0 :
            loop += 1
            second_number = i
            if first_number +1 == second_number  or first_number -1 == second_number :
                chain_length += 1
                loop += 1
                first_number = second_number

            else :
                user_output.append(chain_length)
                chain_length = 1
                first_number = second_number
    user_output.append(chain_length)
    return max(user_output)
        # one thing more how can i lets see what happen in each pass
if __name__ == "__main__" :
    my_list = [1, 2, 5, 4, 3, 4 ]
    print(longest_series_of_neighbours(my_list))
# 4


