class Human:
    def __init__(self,num_heart):
        self.num_eyes = 2
        self.num_nose = 1
        self.num_heart = num_heart
    def eat(self):
        print("i can eat")
    def work(self):
        print("i can work")

class Male:
    def __init__(self, name):
        self.name = name
    def flirt(self):
        print("i can flirt")
    def work(self):
        print("i can code")
class Boy(Human, Male):
    def __init__(self,name,language,num_heart):
        Human.__init__(self,num_heart)
        Male.__init__(self, name)
        self.language = language
    def work(self):
        print("i can test")
    def display(self,name,language):
        print(f"Hi ,i am {self.name} and I am {self.language} developer")
boy1 = Boy("Ruth","Python",1)
#print(boy1.name)
#print(boy1.num_nose)
#print(boy1.language)

boy1.display("Liv","Python")
#print(Boy.mro())
#Male.work(boy1)