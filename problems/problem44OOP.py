# Create a class "Programmer" for storing info of few programmers working at microsoft

class Programmer:
    company = "Microsoft"
    def __init__(self, name, salary, pin):
        self.name = name
        self.salary = salary
        self.pin = pin


p = Programmer("Bikki", 12000, 1243)
print(f"Name is {p.name}, Salary is {p.salary}, Pin is {p.pin}, Company is {p.company}")

r = Programmer("Ilen", 12000, 1243)
print(f"Name is {r.name}, Salary is {r.salary}, Pin is {r.pin}, Company is {r.company}")