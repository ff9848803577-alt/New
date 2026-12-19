''' If e = Employee() is an object to class employee, we can print (e.name) to print 
the ename by internally calling name() function'''

''' The property decorator lets you define a method that you access like an attribute (no parentheses).
It is used to  add logic around getting, setting, or deleting a value while keeping a clean interface.'''



class Square:
    def __init__(self, side):
        self.side = side

    @property
    def area(self):
        return self.side * self.side

s = Square(4)
print(s.area)    # 16  (no brackets!)
s.side = 10
print(s.area) 
s.side = -1
print(s.area)   # 100 (automatically updated)


class Employee:
    a = 1

    @classmethod
    def show(cls):
        print(f"The class attibute of a is {cls.a}")


    @property
    def name(self):
        return f"{self.fname} {self.lname}"

    @name.setter
    def name(self, value):
        self.fname = value.split(" ")[0]
        self.lname = value.split(" ")[1]

e = Employee()
e.a = 45

e.name = "Bikki Bola"
print(e.fname, e.lname)

e.show