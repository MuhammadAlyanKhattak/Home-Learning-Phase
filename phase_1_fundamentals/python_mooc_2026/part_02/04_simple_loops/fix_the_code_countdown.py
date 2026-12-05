# Programming Exercise: Fix the code: Countdown
# University of Helsinki Python MOOC
#
# Task:
# Fix the loop so it counts down from 5 to 1 instead of breaking early,
# then prints "Now!".
#
# Sample output:
# Countdown!
# 5
# 4
# 3
# 2
# 1
# Now!

# Original buggy code:
# number = 5
# print("Countdown!")
# while True:
#   print(number)
#   number = number - 1
#   if number > 0:
#     break
#
# print("Now!")

#Solution =

#code starts
number = 5
print("Countdown!")
while True:
  print(number)
  number = number - 1
  if number == 0:
    break

print("Now!")





