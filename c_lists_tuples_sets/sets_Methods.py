set1 = {'Marshall', 'Ruth', 'Cate'}
set2 = {'Cate', 'Tabby', 'Joy'}
set3 = {'Liv', 'Ruth'}

#print(set1.difference(set2,set3))
#print(set2.difference(('Jenny', 'John')))

#set1.difference_update(set2)

#print(set1.symmetric_difference(set2))
print(set1 ^ set2 ^ set3)
print(set1)