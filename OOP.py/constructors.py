"""A constructor is a special method in a class used to create and initialize an object of a class.
It is invoked automatically when an object of a class is created.
It gets called when an object is created and is used to initialize
or assign values to the data members of that class.
It cant return any value other than None"""

# TYPES OF CONSTRUCTORS:
# 1. Defult constructor: It doesnt accept any arguments from the object and has only one argument, self in the constructor

class Details:
    def __init__(self): #  init is a dunder method which is automatically called when an object is created
        print("This will be auto called or printed")
obj1= Details()

# 2. Parameterized constructor: It accepts arguments along with self and cant be used inside the class to assign the values to the data members.

class Details:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    obj1= -Details("John", 11)
    print(f"Name is {obj1.name} and age is {obj1.age}")