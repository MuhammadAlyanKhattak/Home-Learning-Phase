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
