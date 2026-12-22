class A:
    def display(self):
        print("display in A")
class B(A):
   def display(self):
       print("display in B")
class C(A):
    def show(self):
        print("Hi from C class")
    def display(self):
        print("display in C")
class D(B,C):
    pass
   # def display(self):
      #  print("D")

d1 = D()
d1.display()