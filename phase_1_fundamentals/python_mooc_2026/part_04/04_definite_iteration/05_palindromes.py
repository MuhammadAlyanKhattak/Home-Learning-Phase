# Programming Exercise: Palindromes
# University of Helsinki Python MOOC
#
# Task:
# Define palindromes(text) returning True if text reads the same forwards and
# backwards, and run a main loop asking for words until a palindrome is entered
# (no main guard).
#
# Sample output:
# "python"         -> that wasn't a palindrome
# "java"           -> that wasn't a palindrome
# "oddoreven"      -> that wasn't a palindrome
# "neveroddoreven" -> neveroddoreven is a palindrome!


# Thought Process :
# how to opposite a variable character format >?

# Write your solution here
# Note, that at this time the main program should not be written inside
# if __name__ == "__main__":
# block!
# apple
def palindromes(user_input):
    opposite_format = user_input
    starting_value = -1
    len_user_input = len(user_input)
    loop_count = 0
    user_list = ""
    while loop_count < len_user_input :
        opposite_format = user_input [starting_value]
        user_list = user_list + opposite_format
        starting_value = starting_value -  1
        loop_count += 1
    if user_list  == user_input :
            return True

    else :
        return False



while True:
    user_input = input("Please type in a palindrome: ")
    if palindromes(user_input) == True:
        print(f"{user_input} is a palindrome!")
        break
    else:
        print("that wasn't a palindrome")





