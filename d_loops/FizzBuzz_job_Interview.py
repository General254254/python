# numbers 1 to "n"
#if number divisible by 3 print fizz
#if number divisible by 5 print buzz
#if a number is divisible by both 2 and 5  print fizzbuzz

N = int(input('Enter the N numbers you want to print: '))

for i in range(1,N):
    if i % 3 == 0 and i % 5 == 0:
        i = 'FizzBuzz'
        print(i)
    elif i % 3 == 0:
        i = 'Fizz'
        print(i)
    elif i % 5 == 0:
        i = 'Buzz'
        print(i)
    else:
        print(i)
