"""
Assignment -> 14
Topic -> Match
01  ||  Write a python script to check whether a given number is a three digit or not.
"""

a = int(input("Enter a number: "))
if a>99 and a<1000:
    x = True
else:
    x = False
match x:
    case True:
        print("Three digit number")
    case False:
        print("Not a Three digit number")