# Programming Exercise: Integers to strings
# University of Helsinki Python MOOC
#
# Task:
# Define formatted(my_list) taking a list of floats and returning a new list
# of strings formatted to two decimal places in the original order.
#
# Sample output:
# [1.234, 0.3333, 0.11111, 3.446] -> ['1.23', '0.33', '0.11', '3.45']

# Write your solution here


# Steps :
# 1: take list of floating point numbers into (my_list) as arguments
# 2:  i should make a new variable for a new list to give to the user name user_list lets say
# 3: i first cut to two decimal points and then stringify it idk how to do it
# 4: my guess a for loop + take each index of my_list and make it decimal 2 and then stringfy it and put into user_list
# 5: so first limit to 2 decimal
# 6: stringify it
def formatted(my_list):
    user_list = []
    for i in my_list :
        decimal = f"{i:.2f}"
        user_list.append(decimal)
    return user_list







if __name__ == "__main__" :
    my_list = [1.234, 0.3333, 0.11111, 3.446]
    new_list = formatted(my_list)
    print(new_list)
