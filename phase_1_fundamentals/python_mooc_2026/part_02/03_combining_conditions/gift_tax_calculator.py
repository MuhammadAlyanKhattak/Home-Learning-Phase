# Programming Exercise: Gift tax calculator
# University of Helsinki Python MOOC
#
# Task:
# Ask for a gift value from a close relative (no thousands separators) and print
# the gift tax ("Amount of tax: <x> euros") for gifts >= 5000, or "No tax!" below 5000:
# 5000-25000: 100 + 8% over 5000 | 25000-55000: 1700 + 10% over 25000
# 55000-200000: 4700 + 12% over 55000 | 200000-1000000: 22100 + 15% over 200000
# 1000000+: 142100 + 17% over 1000000
#
# Sample output:
# 3500  -> No tax!
# 5000  -> Amount of tax: 100.0 euros
# 27500 -> Amount of tax: 1950.0 euros

#Solution =
#How will i solve this =
#1:Take input
# Mistakes i made =
# using or in tax but it was and because or will say every number in existence

gift_value = int(input("Value of gift:"))

if gift_value < 5000:
    print("No tax!")

#Range1:
elif gift_value >= 5000 and  gift_value <= 25000:
    range1 = (100 + (gift_value - 5000) * 0.08 )
    print(f"Amount of tax: {range1} euros")

#Range2:
elif gift_value >= 25000 and  gift_value <= 55000:
    range2 = (1700 + (gift_value - 25000) * 0.10 )
    print(f"Amount of tax: {range2} euros")

#Range3:
elif gift_value >= 55000 and  gift_value <= 200000:
    range3 = (4700 + (gift_value - 55000) * 0.12 )
    print(f"Amount of tax: {range3} euros")

#Range4:
elif gift_value >= 200000 and  gift_value <= 1000000:
    range4 = (22100 + (gift_value - 200000) * 0.15 )
    print(f"Amount of tax: {range4} euros")

#Range5:
else:
    range5 = (142100 + (gift_value - 1000000) * 0.17 )
    print(f"Amount of tax: {range5} euros")
