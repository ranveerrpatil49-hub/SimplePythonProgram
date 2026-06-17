# Q1. Write a function to find maximum of three numbers in python
"""def max(val1,val2,val3):
    if val1>val2 and val1>val3:
        print(val1,"is greter value")
    elif val2>val1 and val2>val3:
        print(val2,"is greter value")
    else:
        print(val3,"is greter value")
max(1,9,2)"""

# Q2. Write a python function to create and print a list where the
# value are square of numbers between 1 and 30.
"""def list():
    l = []
    for i in range (1,31):
        l.append(i**2)
    return l
print(list())"""


# Q3. Write a python function that takesa a number as a parameter
# and check if the number is prime or not

"""def check_list(num):
    if num == 1:
        print("it is not prime number")
    if num == 2:
        print("It is a prime number")
    if num > 2:
        for i  in range (2,num):
            if num % i == 0:
                print("It not prime number")
                break
        else:
                print("It is prime number")
check_list(2)"""

# Q4. Write a Python function to sum all the numbers in a list
"""def add(numbers):
    total = 0
    for i in numbers:
        total = total + i
    return total
print(add([12,4,5,6,7,8]))"""

# Q5. Write a Python program to solve the Fibonacci Sequences
# using Recursion
def fs(num):
    if num == 1:
        return (0)
    if num == 2:
        return (1)
    else:
        return (fs(num-1) + fs(num-2))
print(fs(40))