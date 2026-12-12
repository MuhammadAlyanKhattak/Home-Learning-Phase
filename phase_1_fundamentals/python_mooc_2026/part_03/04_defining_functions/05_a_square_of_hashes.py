# Programming Exercise: A square of hashes
# University of Helsinki Python MOOC
#
# Task:
# Define hash_square(length) taking an integer argument and print a `length` x `length`
# square of '#' characters.
#
# Sample output:
# hash_square(3) -> 3x3 '#' square
# hash_square(5) -> 5x5 '#' square



# Solution :
# Write your solution here
def hash_square(length) :
    count = 0
    sign = "#" * length
    while count < length :
        print(sign)
        count += 1
# You can test your function by calling it within the following block
if __name__ == "__main__":
    hash_square(5)
