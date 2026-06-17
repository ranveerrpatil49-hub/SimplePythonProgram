# Q1.Write a program to find a sum of all the even number up to 50

"""sum = 0
for i in range(1,51):
    if i % 2 == 0:
        sum += i
print("Sum of 1 to 50 numbers of all even no. is : ", sum)"""

# Q2. Write a program to write first 20 numbers and their squared numbers.

"""for i in range(1,21):
    print(i,"squqre is",i**2)"""

# Q3. Write a program to find sum of first 10 odd numbers using while loop

"""a = 0
sum = 0
while a <=20:
    if a % 2 ==1:
        sum +=a
    a+=1
print(sum)"""

# Q4.  write a program to check if a number is divisible by 8 & 12, up to 100 numbers

"""a = 8
b = 12

for i in range(1,101):
    if i % a == 0 and i % b ==0:
        print (i)"""

# Q5 . Write a program to create a billing system at supermarket

while True:
    name = input("Enter the customer name : ")
    total = 0

    while True:
        #print("Enter the Amount : ")
        amount = float(input("Enter the Amount : "))
        quality = float(input("Enter the quality : "))
        total += amount * quality
        repeat = input("do you want to add more items (yes/no) : ")
        if repeat == "no" or repeat == "No":
            break
    print("-"*40)
    print("Name : ", name)
    print("Amount to be paid : ", total)
    print("-"*40)
    print("*****Visit Again*****")

    repeat1 = input("Do you want to go next customer (yes/no) : ")
    if repeat1 == "no" or repeat1 == "No":
        break
print("thank You")



