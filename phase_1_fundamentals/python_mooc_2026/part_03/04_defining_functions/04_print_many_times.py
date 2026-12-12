# Programming Exercise: Print many times
# University of Helsinki Python MOOC
#
# Task:
# Define print_many_times(text, times) and print text on separate lines `times` times.
#
# Sample output:
# ("hi", 5) -> hi (5 times)
# ("All Pythons, except one, grow up", 3) -> printed 3 times


# Thought Process :

# Solution :

# Write your solution here

# You can test your function by calling it within the following block
def print_many_times(text, times):
    round = 0
    while round < times:
        print(text)
        round = round + 1

if __name__ == "__main__":
    print_many_times("Python", 6)
