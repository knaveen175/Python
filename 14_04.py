"""
Assignment -> 14
Topic -> Match
04  ||  Write a python script to take one data from user and evaluate the type of data. If the data is of int type then print monday, if the data is of float type then print Tuesday, if the data is of complex type then print Wednesday, if the data is of type bool then print Thursday.

"""

a = eval(input("Enter one data: "))
match type(a):
    case a if a == int:
        print("Monday")
    case a if a == float:
        print("Tuesday")
    case a if a == complex:
        print("Wednesday")
    case a if a == bool:
        print("Thursday")
    case _:
        print("Invalid Input")