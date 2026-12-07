set1 = {'Ruth', 'Jenny', 'Marshall'}
set2 = {'Marshall', 'John', 'Cate'}
set3 = set()
#print(set1.union(set2, set3))

#print(set1 | set2 | set3) # both operands should be set
#print(set1.union(('Mohan', 'Jenny')))

#set1.update(['jenny', 'Mohan'])
#print(set1)

#set1 |= set2



print(set1.intersection(set2,set3))

set1.intersection_update(set2)
print(set1 & set2)

print(set1)