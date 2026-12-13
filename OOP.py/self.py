class employee:
    language = "Python" # this is a class attribute 
    salary = 12000

    def getinfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")



bikki = employee()
bikki.language = "Java" # this is instance attribute
print(bikki.language, bikki.salary)

bikki.getinfo() 