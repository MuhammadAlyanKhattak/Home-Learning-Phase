# Programming Exercise: A word squared
# University of Helsinki Python MOOC
#
# Task:
# Define squared(text, length) taking a string and an integer, and print a
# `length` x `length` grid filled sequentially by cycling through `text`.
#
# Sample output:
# squared("ab", 3)      -> aba / bab / aba
# squared("aybabtu", 5) -> aybab / tuayb / abtua / ybabt / uayba


#Solution :
def squared(a , b):

    #print  3 times :
    round = 0
    square_b = b * b
    length_a = len(a) - 1
    index_count = 0
    actual_length_a = 0

    while index_count < square_b and round < b:
        print(a[index_count] , end = "")
        if index_count == length_a :
            index_count = 0
        elif index_count < length_a :
            index_count += 1
        actual_length_a += 1
        if actual_length_a == b :
            actual_length_a = 0
            print()
            round += 1
    # while length_a > b :


    # print()








if __name__ == "__main__":
    squared("aybabtu", 5)

