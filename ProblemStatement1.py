# Q1. write a program to check if a number is positive
"""number = int(input("Enter any number : "))

if number > 0:
    print("the number is positive")

else :
    print("number is negative")"""
from typing import Any

# Q2. write a program to check weather a number is odd or even
"""a = int(input("Enter any number : "))

if a % 2 == 0:
    print("number is even")
else:
    print("odd number")"""

# Q3. write a program to create area calculator

#print("*****AREA CALCULATOR*****")
#print("""Press 1 for square
#Press 2 for rectangle
#Press 3 for circle
#Press 4 for triangle""")

#choice = int(input("Enter a number between 1-4 : "))

#if choice == 1:
#    side = float(input("Enter the side of square"))
#    area = side**2
#    print("the area of square is : ", area)

#elif choice == 2:
#    length = float(input("Enter the length of rectangle : "))
#    breadth = float(input("Enter the breadth of rectangle : "))
#    area = length * breadth
#    print("the area of rectangle : ", area)

#elif choice == 3:
#    radius = float(input("Enter the radius of circle : "))
#    area = 3.14 * radius**2
#    print("the area of circle is : ", area)

#elif choice == 4:
#    height = float(input("Enter the height of triangle : "))
#    base = float(input("Enter the base of triangle : "))
#    area = height * base / 2
#    print("the area of triangle is : ",area)

# Q4. write a program to check weather the passed letter is a vowel or not
"""letter = input("Enter a any letter : ")
if letter == "aeiou" and "AEIOU":
    print("The given letter is Vowel : ")
else:
    print("the given letter is not Vowel")"""

# Q5. Write a program to check if a number is a single digit number , 2-digit number, and so on....up to 5 digit .
a = int(input("Enter a number : "))

if a <= 9:
    print("Number is single digit")

elif a <=99:
    print("Number is 2 digit")

elif a <=999:
    print("number is 3 digit")

elif a <=9999:
    print("number is 4 digit")

elif a <=99999:
    print("Number is 5 digit")

else:
    print("Number is in valid")