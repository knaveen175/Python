"""
Assignment -> 12
Topic -> Decision Control
04  ||  Write a python script to print greater between two numbers. Print number only once even if the numbers are the same.
"""

a, b = int(input("Enter two number: ")), int(input())
if a>b:
    print("Greater =",a)
elif (b>a):
    print("Greater =",b)
else:
    print("Both are same -", a)