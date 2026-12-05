# Programming Exercise: PIN and number of attempts
# University of Helsinki Python MOOC
#
# Task:
# Keep asking for a PIN until 4321 is entered, printing "Wrong" on each wrong guess;
# report total attempts ("Correct! It took you <n> attempts") or "Correct! It only took you one single attempt!" on 1 try.
#
# Sample output:
# PIN: 3245 -> Wrong
# PIN: 1234 -> Wrong
# PIN: 0000 -> Wrong
# PIN: 4321 -> Correct! It took you 4 attempts
# PIN: 4321 -> Correct! It only took you one single attempt!

#Solution :

attempts = 0
correct_pin = 4321
while True:
    user_input = int(input("PIN:"))
    attempts += 1
    if user_input != correct_pin:
        print("Wrong")
    if user_input == correct_pin and attempts == 1:
        print(" Correct! It only took you one single attempt!")
        break
    if user_input == correct_pin and attempts > 1:
        print(f"Correct! It took you {attempts} attempts")
        break


