class Instructor:
    followers = 0
    def __init__(self, name, address):
        self.name = name
        self.address = address
        #self.followers = 0

    def display(self,subject_name):
        print(f'hi, i am {self.name} from {self.address} and i teach {subject_name}')

    def update_followers(self,new_followers):
        self.followers += 1

instructor1 = Instructor("Ruth", "Nairobi")
instructor1.display('python')
instructor1.update_followers('Liz')
print(instructor1.followers)
instructor2 = Instructor("Liv", "Karen")
instructor2.display('java')