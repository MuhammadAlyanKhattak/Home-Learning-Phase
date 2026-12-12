# Programming Exercise: Chessboard
# University of Helsinki Python MOOC
#
# Task:
# Define chessboard(length) taking an integer argument and print an alternating
# '1'/'0' square grid of size `length` x `length` starting with '1' at top-left.
#
# Sample output:
# chessboard(3) -> 101 / 010 / 101
# chessboard(6) -> 6x6 alternating 1/0 grid starting with 101010

# for what loop to take i will make a var named = loop_taken

# Solution :
# Write your solution here
def chessboard(length):
    one = "1"
    zero = "0"
    rows_word = 0
    loop_taken = 1
    while rows_word < length :
        rows_word = rows_word + 1
        rounds = 0
        character_check = 0
        while rounds <  length and loop_taken == 1  :
            print(one , end = "")
            rounds = rounds + 1
            character_check += 1
            if rounds < length :
                print(zero , end = "")
                rounds = rounds + 1
                character_check += 1
            if rounds == length :
                print()
                loop_taken = 1 + 1

        while rounds <  length and loop_taken == 2  :
                    print(zero , end = "")
                    rounds = rounds + 1
                    if rounds < length :
                        print(one , end = "")
                        rounds = rounds + 1
                    character_check += 1
                    if rounds == length :
                        print()
                        loop_taken = 2 - 1





# Testing the function
if __name__ == "__main__":
    chessboard(5)


