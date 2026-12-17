import statistics
def add(a,b):
    return a+b
def subtract(a,b):
    return a-b

#print(add(1,2))
#print(subtract(1,2))

def format_name(f_name, l_name):
    f_name = f_name.title()
    l_name = l_name.title()
    return f"{f_name} {l_name}"


print(format_name("MARSHALL", "harry"))

def mean_median_mode(list1):
    return [statistics.mean(list1),statistics.median(list1),statistics.mode(list1)]


mean_median_mode([3,4,45,3,2,1,89])
#print(mean_median_mode([3,4,45,3,2,1,89]))

def add1(a,b):
    if a == 0 and b == 0:
        return
    else:
        return a+b

a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
print(add1(a,b))
