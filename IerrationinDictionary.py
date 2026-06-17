Student = {"name":"jhon","class":"6th","roll_no":24}
print(Student)

#printing all the keys one by one
for i in Student:
    print(i)

print("-"*40)

#printion all the values one by one
for j in Student:
    print(Student[j])

print("-"*40)

#using value function
for x in Student.values():
    print(x)

print("-"*40)

#using item function
for a,b in Student.items():
    print(a,":",b)