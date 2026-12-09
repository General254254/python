nums = input('Enter numbers seperated buy a comma: ')
numbers = nums.split(',')

count = 0
for i in numbers:
    count = count + 1

for i in range(count):
    numbers[i] = int(numbers[i])

max1 = 0
for i in numbers:
    if i >= max1:
        max1 = i

print(f'The maximum number is {max1}')
