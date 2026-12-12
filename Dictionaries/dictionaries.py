#we access data using keys
#Dictionaries are ordered
#keys are immutable; values can change
#No duplicates as it will bring the item of the last key

personal_data = {
    "name": "Peter",
    "age": 20,
    "height": 1.5, #height in meters
    "dept":"tech",
    #"age":30

}


#print(personal_data)
#print(personal_data["name"])

personal_data["age"] = 30
#print(personal_data)


# deleting item in dictionary we use #del dictionary_name[the_key]
#pop[key] and popitem()

#print(personal_data.items())

#for i in personal_data.items():
for i in personal_data:
    print(i)
    print(personal_data[i])
