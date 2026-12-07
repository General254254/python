heights = input("Enter heights seperate by ( , ): ")
heightsList = heights.split(",")
'''
sum1 = 0
for i in heightsList:
    i = int(i)
    i += i

    if sum1 <= i:
        sum1 = i

print(f"The sum of the heights is: {sum1}")
'''

count = 0

for height in heightsList:
    count = count + 1

for i in range(0, count):
    heightsList[i] = int(heightsList[i])



sum1 = 0
for person in heightsList:
    sum1 += person
avg= sum1/count
avg = round(avg) 


print(avg)
