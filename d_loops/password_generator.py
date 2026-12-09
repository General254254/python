import random
numbersList = [0,1,2,3,4,5,6,7,8,9]
symbolsList = ['~','!','@','#','$','%']
LettersList = [ 'a','b','c','d','e','f','g','h','i','j','k','l','m',
               'n','o','p','q','r','s','t','u','v','w','x','y','z',
               'A','B','C','D','E','F','G','H','I','J','K','L','M',
               'N','O','P','Q','R','S','T','U','V','W','X','Y','Z' ]
level = int(input('Enter password level from 1 to 3: '))




if level == 1:
    
    lets1 = []
    Lets = int(input('Enter how many letters you want in you password: '))   

    for letter in range(Lets):
        letter = random.choice(LettersList)
        lets1.append(letter)

    name = lets1
    random.shuffle(name)
elif level == 2:
    lets1 = []
    nums1 = []

    Lets = int(input('Enter how many letters you want in you password: '))
    nums = int(input('Enter how many numbers you want in you password: '))

    for letter in range(Lets):
        letter = random.choice(LettersList)
        lets1.append(letter)

    for number in range(nums):
        number = random.choice(numbersList)
        nums1.append(str(number))

    name = lets1 + nums1 
    random.shuffle(name)

elif level == 3:
    lets1 = []
    nums1 = []
    syb1 = []
    
    Lets = int(input('Enter how many letters you want in you password: '))
    syb = int(input('Enter how many symbols you want in you password: '))
    nums = int(input('Enter how many numbers you want in you password: '))

    for letter in range(Lets):     
        letter = random.choice(LettersList)
        lets1.append(letter)

    for number in range(nums):
        number = random.choice(numbersList)
        nums1.append(str(number))

    for symbol in range(syb):
        symbol = random.choice(symbolsList)
        syb1.append(str(symbol))

    name = lets1 + nums1 +syb1
    random.shuffle(name)


password = ''
for i in range(len(name)):
    password += name[i]


print(password)