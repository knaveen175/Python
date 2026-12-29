"""
Assignment -> 14
Topic -> Match
03  ||  Write a python script to make a menu driven program in which user have to choose one of the option from four options -1) Odd-Even, 2) positive - Non Positive, 3) Simple Interest and 4) find roots of quadratic equation. Match and execute appropriate code on user selection.

"""

print("Menu -")
print("1. Odd-Even")
print("2. Positive-Non Positive")
print("3. Simple Interest")
print("4. Roots of Quadratic Equation")
print("Select a option from above.")
a = int(input())
match a:
    case 1:
        x = int(input("Enter a number: "))
        if x%2:
            print("Odd Number")
        else:
            print("Even Number")
    case 2:
        x = int(input("Enter a number: "))
        if x>0:
            print("Positive Number")
        else:
            print("Negative Number")
    case 3:
        p,r,t = int(input('For Simple Interest\nEnter principal amount(in Rs,), Rate(in %), Time (in yrs.) respectively: ')), int(input()), int(input())
        SI = (p*r*t)/100
        print("Simple Interest = ",SI)
    case 4:
        print("For the Quadratic equation => ax2 + bx + c = 0")
        a,b,c = int(input("Enter the values of a, b, c respectively: ")), int(input()), int(input())
        D = b**2 - 4*a*c
        if (D>0):
            print("Distinct and real roots")
        elif (D<0):
            print("No real roots")
        else:
            print("Real and equal roots")
    case _:
        print("Invalid Input")