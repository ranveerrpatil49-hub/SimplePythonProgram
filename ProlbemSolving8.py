"""a = {"a":12,"b":23,"c":6,"d":91,"e":45}"""
# Q1. Write a python program to sort a dictionary by value
"""a = sorted(a.values())
print(a)"""

# Q2. Write a python scrip to print a dictionary where the key are numbers
# between 1 and 15 and the values are square of keys.
"""a = {}
for i in range(1,16):
    a[i] = i ** 2
print(a)
"""
# Q3. Write a program to multiply all the items in a dictionary
"""a = {"a":1,"b":2,"c":3,"d":4,"e":5}
product = 1
for i in a :
    product *= a[i]
print(product)"""

# Q4. Write a python program to sort a dictionary by key
a = {54:"a",10:"b",45:"c",66:"d",91:"e",455
:"f"}
a = sorted(a.keys())
print(a)