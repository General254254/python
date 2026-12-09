'''
count = 1

while count <= 10:
    print(count)
    count += 1
    if count == 7:
        break
    print('hi')

print('out from loop')

'''
# break
'''
list1 = ["hi", "hello", "welcome"]
names = ['Ruth', 'John', 'Liv']

for item in list1:
    for name in names:
        print(item, name)
        
        if item == "hello" and name =="John":
            break
        
    print('out from inner loop')
print("out from outer loop")

'''

#continue
'''
count = 1

while count <= 10:
    print(count)
    count += 1
    if count == 7:
        continue
    print('hi')

print('out from loop')
'''
'''
for i in range(1, 11):
    if i == 7:
        continue
    else:
        print(i)
'''
#pass
for i in range(5):
    pass

def fun1():
    pass