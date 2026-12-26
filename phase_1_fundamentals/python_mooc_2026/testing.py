# Write your solution here
#  both lists  will have the same number of items.
def list_sum(a,b):
    index_count = 0
    length = len(a)
    user_list = []
    while index_count < length:
        total = a[index_count] + b[index_count]
        index_count +=1
        user_list.append(total)


    return user_list


if __name__ == "__main__":
    a = [1, 2, 3]
    b = [7, 8, 9]
    print(list_sum(a, b)) # [8, 10, 12]


