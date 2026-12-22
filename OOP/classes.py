class Instructor:
    def __init__(self,instructor_name,address):
        self.name = instructor_name
        self.address = address
        self.followers = 0


instructor_1 = Instructor("Ruth","Nairobi")
instructor_2 = Instructor("Liv","Karen")
print(instructor_1.name)
print(instructor_2.name)
