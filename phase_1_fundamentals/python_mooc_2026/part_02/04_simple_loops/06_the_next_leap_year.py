# Programming Exercise: The next leap year
# University of Helsinki Python MOOC
#
# Task:
# Ask for a year and print the next leap year strictly after it
# ("The next leap year after <year> is <next_year>").
#
# Sample output:
# 2023 -> The next leap year after 2023 is 2024
# 2024 -> The next leap year after 2024 is 2028

#Solution

given_year = int(input("Year:"))
leap_year = given_year

# s_given_year = given_year
# s_given_year +=1
# print(f"{s_given_year} is sgivenyear and {given_year}")
# print(f"{given_year} give_year before loop")
while True:

    if given_year % 400 == 0 or given_year %  100 != 0  and given_year % 4 == 0 :
         leap_year += 1
         if leap_year % 400 == 0 or leap_year %  100 != 0  and leap_year % 4 == 0 :
            print(f"The next leap year after {given_year} is {leap_year}")
            break
    else:
        leap_year += 1
        if leap_year % 400 == 0 or leap_year %  100 != 0  and leap_year % 4 == 0 :
            print(f"The next leap year after {given_year} is {leap_year}")
            break




