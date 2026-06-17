a = "Why fit in , When you are Borm to Stand Out"

# Q1 Write a program to find the length of the following
b = len(a)
print("The lenght of givien string is : ",b)

# Q2. Write a program to check how many times alphabet 'o' is occurring
c = a.count("o")
print("The number of time alphabet 'o' is occuring is : ",c)

# Q3. Write a program to convert the whole string into lower and upper case
x = a.lower()
print(x)

y = a.upper()
print(y)

# Q4. Write a program to convert the following string into a title
z = a.title()
print(z)

# Q5. Write a program to find the index number of "fit in"
d = a.find("fit in")
print("the index number of 'fit in ' is : ",d)

#***********************************************************************************

""" Q1. 1
        1 2 
        1 2 3 
        1 2 3 4
        1 2 3 4 5 """
# Q draw same pattern
for i  in range(1,6):
    for j in range(1,i+1):
        print(j, end = " ")
    print()

