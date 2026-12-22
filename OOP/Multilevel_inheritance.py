class Human:
    def __init__(self,num_heart):
        self.eyes = 2
        self.heart = num_heart
    def eat(self):
        print("I can eat")
    def work(self):
        print("I can work")



class Male(Human):
    def __init__(self,name):
        super().__init__(name)
        self.name = name
    def sleep(self):
        print("I can sleep")
class Boy(Male):
    def work(self):
        #Human.work(self)
        super().work()
        print("I can code")

#class Programmer(Male):
 #   def work(self):
  #      print("I can write program")
boy = Boy(1)
#boy.eat()
#boy.sleep()
boy.work()

#prog = Programmer(1)
#prog.work()