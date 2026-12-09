'''
count = 5

while count > 0:
    print(count)
    count -= 1
else:
    print("in else block")
print("out from loop")

# new code

number = int(input('Enter a number(-1 to quit)'))

while number != -1:
    print(number)
    number = int(input('Enter a number(-1 to quit)'))
else:
    print('in else block')

print('out from loop')

'''
nums1 = 0
nums = int(input('Enter number: '))
while nums != 0:
    nums1 += nums
    nums = int(input('Enter number: '))
       
    
else:
    print('in else block: ')
print(nums1)
print('out from loop')