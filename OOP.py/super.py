# super() method is used to acess the methods of a super class in the derived class

class Employee:
    def __init__(self):
        print("Constructor of Employee")
    a = 1

class Programmer(Employee):
    def __init__(self):
        print("Constructor of Programmer")
    b = 2

class Manager(Programmer):
    def __init__(self):
        super(). __init__() # it prints the constructor of its parent
        print("Constructor of Manager")
    c = 3

o = Manager()
print(o.a, o.b, o.c)