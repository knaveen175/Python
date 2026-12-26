"""
Assignment -> 13
Topic -> More on Decision Control
03  ||  Write a python script to check whether a given quadratic equation has two real & distict roots, real and equal roots or imaginary roots.
"""

print("The quadratic equation (ax2 + bx + c = 0) ")
a,b,c = int(input("Enter the values for a, b, c:")), int(input()), int(input())
d = (b**2 - 4*a*c)
if d>0:
    print("Real and Distinct roots")
elif d==0:
    print("Real and Equal roots") 
else:
    print("No real roots")
