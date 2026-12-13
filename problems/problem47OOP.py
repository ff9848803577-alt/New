# Add a static method in problem 2 to greet the user with hello 
class Calculator:
    def __init__(self, n):
        self.n = n

    def square(self):
        print(f"The sqaure of {self.n*self.n}")

    def cube(self):
        print(f"The cube is {self.n*self.n*self.n}")

    def squareroot(self):
        print(f"The square root is {self.n*1/2}")

    @staticmethod
    def greet():
        print("Hey nga!")


a = Calculator(5)
a.square()
a.cube()
a.squareroot()
a.greet()
