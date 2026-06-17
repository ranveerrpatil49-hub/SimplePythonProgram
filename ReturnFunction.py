"""def hello():
    return ("hello world")
print(hello())

def add(a,b):
    return (a+b)
print(add(12,4))"""

"""def hello():
    print("hello")
    return hello()

print(hello())"""

def fac(n):
    if n == 1:
        return 1
    else:
        return (n*fac(n-1))

print(fac(5))
print(fac(6))