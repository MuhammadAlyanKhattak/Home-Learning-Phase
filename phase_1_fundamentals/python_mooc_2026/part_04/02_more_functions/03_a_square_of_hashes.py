# Programming Exercise: A square of hashes
# University of Helsinki Python MOOC
#
# Task:
# Define square_of_hashes(length) taking an integer argument and draw a
# `length` x `length` square of '#' characters by calling line(length, "#").
#
# Sample output:
# square_of_hashes(5) -> 5x5 '#' square
# square_of_hashes(3) -> 3x3 '#' square


# Copy here code of line function from previous exercise
def line(number, string):
    if string == "":
        print(number * "*")
    else:
        string = string[0]
        print(number * string)

def square_of_hashes(size):
    loop_count = 0
    while loop_count < size :
    # You should call function line here with proper parameters
    # size should be in the number of line function
        line(size , "#" )
        loop_count += 1


# You can test your function by calling it within the following block
if __name__ == "__main__":
    square_of_hashes(6)


