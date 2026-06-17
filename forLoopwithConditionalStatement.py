"""for i in range (1,11):
    if i == 3:
        print("add this song as fav")
    else:
        print(i)"""
a = int(input("enter any number : "))
b = int(input("enter any number : "))
for i in range (1,101):

    if i % a == 0 and i % b ==0:
        print(i)