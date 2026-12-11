fxn = input('Type "encrypt" for encryption or "decrypt" for decryption: ')


def encrypt():
    data = input('Type text for encryption: ')
    shift = int(input('Enter shift number: '))
    count = 0
    for i in data:
        count += 1
    list1 = []

    for i in range (count):
        list1.append(data[i])

    list2 =[]
    for i in range(len(list1)):
        list2.append(list1[(i + shift) % len(list1)])

    encrypted = ''
    for i in range (len(list2)):
        encrypted += list2[i]
    print(encrypted)

def decrypt():
    data = input('Type text for decryption: ')
    shift1 = int(input('Enter decryption shift number: '))
    count = 0
    for i in data:
        count += 1

    list1 = []

    for i in range (count):
        list1.append(data[i])

    list2 =[]
    for i in range(len(list1)):
        list2.append(list1[(i - shift1) % len(list1)])

    decrypted = ''
    for i in range (len(list2)):
        decrypted += list2[i]
    print(decrypted)



if fxn == 'encrypt'.lower():
    encrypt()
    decrypting = input("Do you want to decrypt: ")

    if decrypting == 'yes'.lower():
        decrypt()
elif fxn == 'decrypt'.lower():
    decrypt()