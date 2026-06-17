"""a = lambda b: b*5
print (a(5))"""

x = lambda a,b,c: ((a+b)+(b+c)+(a+c))*a*b*c
print(x(2,3,4))