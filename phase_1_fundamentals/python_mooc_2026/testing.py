# def distinct_numbers(my_list):
#     unique_items = []
#     for item in my_list:
#         if item not in unique_items:
#             unique_items.append(item)
#     return sorted(unique_items)

# distinct_numbers([3, 2, 1, 3, 2])

def strings(character):
    user_list = []
    for i in character :
        i_length = len(i)
        # print(f"i length is {i_length}")
        user_list.append(i_length)
    return user_list
strings(["a" , "ab" , "abc" , "abcde" ,  "123456789"])
