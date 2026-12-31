# Programming Exercise: Grade statistics
# University of Helsinki Python MOOC
#
# Task:
# Read (exam_points, exercises_completed) pairs until an empty line, convert
# exercises to 0-10 points (10% per point, floored), apply exam cutoff (<10 fails),
# and print points average, pass percentage (1 decimal), and grade histogram (0-5).
#
# Sample output:
# 15 87, 10 55, 11 40, 4 17 -> Points average: 14.5, Pass percentage: 75.0,
# grades 3: *, 1: **, 0: *

# Write your solution here

# user_input function = ask them about inputs to store it to do calculations on it
# strtoint this is to convert in bg all strings list into int so its ready to do calculations
def user_input():
#* user_inputs :
    numbers = []
    while True  :
        number = input("Exam points and exercises completed: ")

        if number == "" :
            return numbers
        numbers.append(number)



def individual(string_user_input) :
#! Individual Solution :
#* passing_state :
    total_number_of_numbers = len(string_user_input)

#* exams_points :
    exam_points = []
    for i in string_user_input :
        parts = i.split()
        points = int(parts[0])
        exam_points.append(points)

#* exercises =
    exercises = []
    for i in string_user_input :
        parts = i.split()
        points = int(parts[1])
        points = points // 10
        exercises.append(points)
#* numbers_sum =
    numbers_sum = []
    index = 0
    while index < total_number_of_numbers :
        total = exam_points[index] + exercises[index]
        index +=  1
        numbers_sum.append(total)

#* grade =
    grade = []
    grades = 0
    index = 0
    while index < total_number_of_numbers:
        if 0  <= numbers_sum[index]  <= 9 :
                grades = 0
        elif 0  <= numbers_sum[index]  <= 100 and exam_points[index] < 10 :
            grades = 0
        elif 0 <= numbers_sum[index]<=  14  and exam_points[index] >= 10:
            grades = 0
        elif 15 <= numbers_sum[index] <= 17 and exam_points[index] >= 10:
            grades = 1
        elif 18 <= numbers_sum[index] <= 20 and exam_points[index] >= 10:
            grades = 2
        elif 21 <= numbers_sum[index]  <= 23 and exam_points[index] >= 10:
            grades = 3
        elif 24 <= numbers_sum[index] <= 27 and exam_points[index] >= 10:
            grades = 4
        elif 28 <= numbers_sum[index] <= 30 and exam_points[index] >= 10:
            grades = 5

        grade.append(grades)
        index += 1

#! Collective Solution :
#* passing_state :
    index = 0
    passing_state = total_number_of_numbers
    for i in grade :
        if i == 0 :
            passing_state = passing_state - 1

#* sum_of_all_numbers =
    sum_of_all_numbers = sum(numbers_sum)

#* points_avg :
    points_avg = sum_of_all_numbers / total_number_of_numbers


#* pass_percentage :
    pass_percentage = (passing_state / total_number_of_numbers) * 100



#* i_onetofive :
    index = 0
    i_zero = ""
    i_one = ""
    i_two = ""
    i_three = ""
    i_four = ""
    i_five = ""
    for i in grade:
        if i == 0 :
            i_zero = i_zero + "*"
        if i == 1:
            i_one = i_one + "*"
        if i == 2:
            i_two = i_two + "*"
        if i == 3:
            i_three = i_three + "*"
        if i == 4:
            i_four = i_four + "*"
        if i == 5:
            i_five = i_five + "*"
        index += 1
    print("Statistics:")
    print(f"Points average: {points_avg}")
    print(f"Pass percentage: {pass_percentage:.1f}")
    print(f"Grade distribution:")
    print(f"  5: {i_five}")
    print(f"  4: {i_four}")
    print(f"  3: {i_three}")
    print(f"  2: {i_two}")
    print(f"  1: {i_one}")
    print(f"  0: {i_zero}")



string_user_input = user_input()
int_user_input = individual(string_user_input)

