#positional arguments
'''
def greet(name,dept):
    print(f'hi, {name}')
    print (f'Are you from {dept} department')

greet('Marshall', 'CS')
'''
#keyword arguments
'''
def greet(name,dept):
    print(f'hi, {name}')
    print (f'Are you from {dept} department')

greet(dept = 'CS', name = 'Marshall')
'''

# by default
'''
def greet(name,subject,dept = 'cs'):
    print(f'hi, {name}')
    print(f'Do you teach {subject}')
    print (f'Are you from {dept} department')

greet('Marshall', 'Computer Science') # when you provide the 3rd argument it will override the default argument
# default arguments follows non default arguments

'''

#Arbitrary arguments
# arbitrary positional arguments
def add(*numbers):
    c = 0
    for i in numbers:
        c += i
    print(f'Sum is {c}')

add(5,7,9)
