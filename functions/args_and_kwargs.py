"""
def add(a, b):
    c = a + b
    print(c)
# *args are arbitrary positional arguments
# **kwargs arbitrary keyworded arguments
# in writing the parameters you start with normal arguments arbitrary positional arguments and arbitrary keyword arguments

# *args
def add(*numbers,name):
    c = 0
    print(numbers)
    print(name)
    for i in numbers:
        c = c + i

    print(c)


#add(1, 2)
#add(6, 5, 6)
#add(1, 2, 3, 4, 56, 8)
add(1, 3, name = 'Marshall')


"""

#arbitrary keyword arguments
def info_person(**kwargs):
    for key,value in kwargs.items():
        print((key,value))


info_person(name = "Marshall",age = 30, dept = "CSE")
info_person(name = "Ruth", dept = "CSE")