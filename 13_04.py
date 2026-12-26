"""
Assignment -> 13
Topic -> More on Decision Control
04  ||  Write a python script to check whether a given year is a leap year or not.
"""

a = int(input(("Enter a year:")))
if a%400 == 0:
    print("Leap Year")
elif a%100 == 0:
    print("Not a Leap Year")
elif a%4 == 0:
    print("Leap Year")
else:
    print("Not a Leap Year")