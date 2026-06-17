def add(x,y):
    print(x + y)

add(25,25)
add(78,56)
add(565,584)
add(787,566)

def rectangle(length,width):
    print("Area of rectangle : ",length * width)

rectangle(12,3)

print("-"*40)

#arbitrary arguments
def hello(*names):
    print("hello my name is : ",names[0])
    print("hello my name is : ", names[1])
    print("hello my name is : ", names[2])
hello("jhon","lisa","peter")