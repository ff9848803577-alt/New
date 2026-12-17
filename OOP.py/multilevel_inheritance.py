# A chain: grandparent → parent → child.

class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"Iam {self.name}")


class Employee(Person):
    def __init__(self, name, salary):
        super(). __init__(name)   # call person's __init__
        self.salary = salary

    def show_salary(self):
        print(f"Salary: {self.salary}")


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super(). __init__(name, salary)   #call Employee's __init__

    def show_team(self):
        print(f"Teams size: {self.team_size}")


m = Manager("Bikki", 400000, 6)
m.introduce()   # from Person (grandparent)
m.show_salary() #from Employee (grandparent)
m.show_team()  #from Manager


# Another example:

class Employee:
    a = 1

class Programmer(Employee):
    b = 2 

class Manager(Programmer):
    c = 3

o = Employee()
print(o.a) # prints the attribute
 # print(0.b) # shows an error as there i no b attribute in Employee

o = Programmer()
print(o.a, o.b) # prints a and b bcz it has both attributes

o = Manager()
print(o.a, o.b, o.c) #prints all of them


# super() calls the parent's version of a method. Each level passes its share of the data upward, so every __init__ in the chain runs.