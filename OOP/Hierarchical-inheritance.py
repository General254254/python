class Human(object):
   def __init__(self,name,age):
       self.name = name
       self.age = age
   def showDetails(self):
       print(f"Hi ,I am {self.name} and I am {self.age} years old")
   def eat(self):
       print("i can eat")
class Male(Human):
    def __init__(self,name,age,location):
        super().__init__(name,age)
        self.location = location
    def sleep(self):
        print("i can sleep")
class Female(Human):
    def __init__(self,name,age,can_dance):
        super().__init__(name,age)
        self.can_dance = can_dance
    def showDetails(self):
        print(f"Hi ,I am {self.name} and I am {self.age} years old")
        print(f"I can dance {self.can_dance}")
    def work(self):
        print("I can code")

female = Female("Ruth",20, "yes")
female.showDetails()