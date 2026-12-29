# Programming Exercise: No vowels allowed
# University of Helsinki Python MOOC
#
# Task:
# Define no_vowels(text) taking a lowercase string and returning a new string
# with all vowels ('a', 'e', 'i', 'o', 'u') removed.
#
# Sample output:
# "this is an example" -> ths s n xmpl

# Write your solution here
# Please write a function named no_vowels, which takes a string argument. The function returns a new string, which should be the same as the original but with all vowels removed.

# You can assume the string will contain only characters from the lowercase English alphabet a...z.

# well strings are immutable so i cant really change anything i think ti requires  a loop where i can go for each character and if it == a e i o u , i will not include that character well i can try this if it dont work i can rebuild the logic on what dont work but for now code this and see the errors / problems edge cases and rebuild the logic
# Steps :
# 1: for loop use in my string so every characetr thats it for now
#
def no_vowels(my_string):
    vowels = "aeiou"
    answer = ""
    for i in my_string :
        if i not in vowels :
            answer = answer + str(i)

    return answer









if __name__ == "__main__":
    my_string = "this is an example"
    print(no_vowels(my_string))
