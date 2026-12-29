"""
Assignment -> 14
Topic -> Match
02  ||  Write a python script to check whether a given number is positive, negative or zero.
"""

x = int(input("Enter a number: "))
match x:
    case x if (x>0):
        print("Positive")
    case x if (x<0):
        print("Negative")
    case x if (x==0):
        print("Zero")
        