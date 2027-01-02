# Programming Exercise: The longest string
# University of Helsinki Python MOOC
#
# Task:
# Define longest(strings: list) taking a list of strings and returning the
# single longest string in the list.
#
# Sample output:
# ["hi", "hiya", "hello", "howdydoody", "hi there"] -> howdydoody

# Write your solution here
def longest(strings : list):
    numbers_list = []
    for i in strings :
        len_i = len(i)
        numbers_list.append(len_i)
    max_num = max(numbers_list)
    index = 0


    while True :
        if len(strings[index]) == max_num :
            return strings[index]
        index += 1






if __name__ == "__main__":
    strings = ["hi", "hiya", "hello", "ho", "hi there"]
    print(longest(strings))

# or simpler version :
# def longest(strings: list):
#    best_word = ""
#   for word in strings:
#        if len(word) > len(best_word):
#           best_word = word
#    return best_word
