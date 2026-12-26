"""
Assignment -> 13
Topic -> More on Decision Control
01  ||  Write a python script to check whether a given number is a three digit number or not.
"""

a = int(input("Enter a number: "))
if a>99 and a<1000:
    print("Three digit number")
else:
    print("Not a three digit number")