'''
names = ['Marshall', 'Ruth', 'Cate', 'Liz', 'Joy', 'Liv','Jenny']

for name in names:
    endpoint = len(names)-1

    print (name)

    if name == names[endpoint]:
        print('\n This is the end')
     
'''

numbers = [2, 3, 5, -2, 10]
squares = []

for i in numbers:
    square = i ** 2
    squares.append(square)

print(squares)
