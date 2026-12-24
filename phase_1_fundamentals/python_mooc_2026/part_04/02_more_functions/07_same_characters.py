# Programming Exercise: Same characters
# University of Helsinki Python MOOC
#
# Task:
# Define same_chars(text, idx1, idx2) and return True if both indexes are
# within bounds and refer to the same character, otherwise False.
#
# Sample output:
# same_chars("programmer", 6, 7)  -> True
# same_chars("programmer", 0, 4)  -> False
# same_chars("programmer", 0, 12) -> False


# Thought process :
# take the index position of both like a = 1 and b = 2  and search it in string[] index and see if both same .
# Write your solution here
def same_chars(string , a , b ) :
    if b < len(string) and  a < len(string):
        a_index = string[a]
        b_index = string[b]
        if a_index == b_index :
            return True
            # print("True")
        elif a_index != b_index :
            return False
            # print("False")
    else :
        return False
        # print("False")

# You can test your function by calling it within the following block
if __name__ == "__main__":
    same_chars("coder", 10, 1)

