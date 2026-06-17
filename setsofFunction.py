#Part - 1

"""a = {"a","b","c","d","e","f"}
print(a)"""

#add
"""a.add("Ranveer")
print(a)"""

#pop
"""a.pop()
print(a)"""

#remove
"""a.remove("f")
print(a)"""

#discard
"""a.discard("c")
print(a)"""

#copy
"""b = a.copy()
print(b)"""

#Part - 2

"""a = {"a","b","c","d","e","f"}
b = {"g","h","i","j","k","l"}
c = {"e","f","j","l"}"""

#isdisjoint
"""print(a.isdisjoint(c))
print(a.isdisjoint(b))"""

#issubset
"""print (a.issubset(b))
print (a.issubset(c))
print (c.issubset(a))"""

#issuperset
"""print(a.issuperset(b))
print(a.issuperset(c))"""

#update
"""a.update(c)
print(a)"""

#clear
"""a.clear()
print(a)"""

#Part - 3

a = {"a","b","c","d","e","f"}
b = {"g","h","i","j","k","l"}
c = {"e","f","j","l"}

#union
"""print(a.union(c))"""

#Difference
"""x = a.difference(c)
print(x)"""

#Difference_update
"""a.difference_update(c)
print(a)"""

#intersection
"""x = a.intersection(c)
print(x)"""

#intersection_update
"""a.intersection_update(c)
print(a)"""

#Symmetric difference
"""x = a.symmetric_difference(c)
print(x)"""

#Symmetric difference update
"""a.symmetric_difference_update(c)
print(a)"""