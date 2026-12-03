# Programming Exercise: Leap year
# University of Helsinki Python MOOC
#
# Task:
# Ask for a year and print whether it is a leap year: divisible by 4,
# except centuries (divisible by 100) unless also divisible by 400.
#
# Sample output:
# 2011 -> That year is not a leap year.
# 2020 -> That year is a leap year.
# 1800 -> That year is not a leap year.
#Yes, this is a universal logic rule called "Specificity Ordering" (or Most Specific to Most General): whenever a smaller group fits completely inside a larger group, you must check the smallest, strictest condition first.
#
#The Master Rule

#Before ordering any set of conditions, ask yourself: "Does Condition A automatically qualify for Condition B?"
#• If yes (like how every number divisible by 400 is automatically divisible by 100), Condition A must go first.

#The 3-Step Formula for Any Problem

#Whenever you have multiple conditions, follow this checklist to get the order right every time:
#1. Find the overlaps: Look for numbers or categories that fit into more than one rule (like 2000, 95, or 15).
#2. Rank by rarity (Exceptions first): Put the rarest, strictest, or highest-priority condition at the very top.
#3. End with the "Catch-All": Put your broadest default rule at the very bottom (the else statement).
