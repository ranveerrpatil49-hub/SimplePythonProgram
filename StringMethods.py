a = "harry Potter and the Goblet of fire"
print(a)

# to find the length of the string
print(len(a))

# to find the number of times a character is occuring
print(a.count("o"))

# to convert each letter into upper case
print(a.upper())

# to convert each letter into lower case
print(a.lower())

#to find index of any character
print(a.index("o",15,34))

#to convert the first lettet to capital
print(a.capitalize())

#to conver the string into lower case
print(a.casefold())

#to find the index number of a character
print(a.find("o",15,34))

#to write variables inside a string
name = "John"
b = "my name is {}"
print(b.format(name))

#it fills the given charaters and centralizes a string
print(name.center(19,"*"))

