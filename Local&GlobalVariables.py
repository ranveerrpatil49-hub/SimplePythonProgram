#Local
"""x = 25
print("first variable x : ",x)
def hello():
    x = 30
    return x
print(hello())

print(x)"""

#Global
a = 50
print("first variable a : ",a)
def hello():
    global a
    a = 100
    return a
print(hello())

print(a)