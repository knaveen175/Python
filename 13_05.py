"""
Assignment -> 13
Topic -> More on Decision Control
05  ||  Write a python script to print greater number among three numbers. Print number only once even if the numbers are the same.
"""

a,b,c = int(input("Enter three numbers:")), int(input()), int(input())
if a>b and a>c:
    print("Greater =",a)
elif b>a and b>c:
    print("Greater =",b)
else:
    print("Greater =",c)