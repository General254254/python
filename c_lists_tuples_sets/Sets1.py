#sets are unordered so no indexing
set1 = {
    10, 56, 89, 90, 'Marshall', True, 1
}

#no slicing

#set2 = set() #how to create an empty set
set1.add(99) 
set1.remove(10)
set1.discard(56)
set1.discard(458)
#set1.clear()
print(set1.pop())
#print(set1)

# you can add immutable items
set1.add((13, 14, 15))
print(set1)
#print(len(set1))

