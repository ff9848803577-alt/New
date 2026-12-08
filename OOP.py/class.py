class car:
    def __init__(self, name, model, color, year): # intialization
        self.name = name
        self.color = color
        self.model = model
        self.year = year

    def introduce(self):
        print(f"Car name is {self.name}, model {self.model}, mfg in {self.year} and its color is {self.color}")

car1 = car("Mustang", "GT6", "red", 2010)
car1.introduce()

# A class is a blueprint or a template for creating objects
# An objest is the instance of the class used to acess the properties of the class
# Self prameter is a reference to the current instance of the class, and is used to acesss variables thet belongs to the class

"""A constructor is a special method in a class used to create and initialize an object of a class.
It is invoked automatically when an object of a class is created.
It gets called when an object is created and is used to initialize
or assign values to the data members of that class.
It cant return any value other than None"""