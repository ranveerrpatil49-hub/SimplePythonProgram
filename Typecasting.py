#name = "ranveer"
#print(type(name))

#num = 25
#print(type(num))

#Implicity typecasting
a = 258
b = 589.363
print(type(a))
print(type(b))

c = a + b
print(c)
print(type(c))

#Explicity typecasting
a = "258"
b = 589.363
print(type(a))
print(type(b))

a = int(a)
print( "after converation : " ,type(a))

c = a + b
print(c)
print(type(c))