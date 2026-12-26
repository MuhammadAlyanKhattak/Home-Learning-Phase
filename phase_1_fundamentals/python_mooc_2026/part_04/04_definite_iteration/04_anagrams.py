# Programming Exercise: Anagrams
# University of Helsinki Python MOOC
#
# Task:
# Define anagrams(str1, str2) taking two strings and return True if they are
# anagrams of each other (same characters in any order), otherwise False.
#
# Sample output:
# ("tame", "meta")   -> True
# ("tame", "mate")   -> True
# ("tame", "team")   -> True
# ("tabby", "batty") -> False
# ("python", "java") -> False

# Write your solution here
def anagrams(a,b):
    sorted_a = sorted(a)
    sorted_b = sorted(b)
    if sorted_a == sorted_b :
        return True
    else :
        return False





if __name__ == "__main__":
    print(anagrams("tame", "meta"))
