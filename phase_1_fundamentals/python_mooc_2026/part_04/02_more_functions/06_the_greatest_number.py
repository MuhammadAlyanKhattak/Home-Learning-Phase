# Programming Exercise: The greatest number
# University of Helsinki Python MOOC
#
# Task:
# Define greatest_number(a, b, c) taking three arguments and return the greatest value.
#
# Sample output:
# greatest_number(3, 4, 1)    -> 4
# greatest_number(99, -4, 7)  -> 99
# greatest_number(0, 0, 0)    -> 0




# Thought Process :
# it will take the three input and then compare 3x3 there are 3 scenerios to what can be the largest a or b or c no other or it can be equal idk to make it hardocde value or what but i only need to tell the largest
# Write your solution here
# You can test your function by calling it within the following block
def greatest_number(one , two ,  three) :
    great = one
    if great < two :
        great = two
    if great < three :
        great = three
    return great

if __name__ == "__main__":
    greatest = greatest_number(5, 4, 8)
    print(greatest)
