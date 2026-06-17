# Q1. Write a program to get fibonacci series
"""a = 0
b = 1
n = int(input("Enter the number : "))
if n == 1:
    print(1)
else:
    print(a)
    print(b)
    for i in range(2,n):
        c = a + b
        a = b
        b = c
        print(c)"""

# Q2. Write a program to check if a number is prime or not
"""num = int(input("Enter the Number : "))
if num <= 1:
    print("it is not prime")
else:
    for i in range (2,num):
        if num% i == 0:
            print("number is not a prime number")
            break
    else:
        print("it is a prime number")"""

# Q3. Write a program to find a palindrome of integer
"""num = int(input("Enter the number : "))
temp = num
rev = 0
while num > 0:
    dig = num % 10
    rev = rev * 10 + dig
    num = num // 10

if rev == temp:
    print("it is Palindrome")
else:
    print("it is not palindrome")"""

# Q4. Write a program to creater an area calculater
print("*****AREA CALCULATOR*****")
while True:
    print("""Press 1 for square
    Press 2 for rectangle
    Press 3 for circle
    Press 4 for triangle""")

    choice = int(input("Enter a number between 1-4 : "))

    if choice == 1:
        while True:
            side = float(input("Enter the side of square"))
            area = side**2
            print("the area of square is : ", area)
            repeat = input("do you want to do again : ")
            if repeat == "no":
                break

    elif choice == 2:
        while True:
            length = float(input("Enter the length of rectangle : "))
            breadth = float(input("Enter the breadth of rectangle : "))
            area = length * breadth
            print("the area of rectangle : ", area)
            repeat = input("do you want to do again : ")
            if repeat == "no":
                break

    elif choice == 3:
        while True:
            radius = float(input("Enter the radius of circle : "))
            area = 3.14 * radius**2
            print("the area of circle is : ", area)
            repeat = input("do you want to do again : ")
            if repeat == "no":
                break

    elif choice == 4:
        while True:
            height = float(input("Enter the height of triangle : "))
            base = float(input("Enter the base of triangle : "))
            area = height * base / 2
            print("the area of triangle is : ",area)
            repeat = input("do you want to do again : ")
            if repeat == "no":
                break
    repeat1 = input("do you want to calaulat more area : ")
    if repeat1 == ("no"):
        break