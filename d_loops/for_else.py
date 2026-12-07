'''
numbers = [2, 3, 5, -1, 0, 53]

for i in numbers:
    print(i)
    #if i == 0:
       # break
else:
    print("Successfully completed")
'''

tuple1 = (2, 56, 34, 3, 5, -1)

for i in tuple1:
    #print(i)
    
    if i % 6 == 0:
        print(i)
        break

    #else:
   #     print("There is no number divisible by 6 in this sequence !!")

else:
    print("There is no number divisible by 6 in this sequences!!")
    #print("Loop successfully completed and we are in else block now !!")