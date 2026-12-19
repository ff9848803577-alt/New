''' Operator in py can br overloded using dunder methods.
 There methods are called when a given operator is used on the objects.
 '''

class Number:
    def __init__(self, n):
        self.n = n

    def __add__(self, num):
        return self.n + num.n

n = Number(1)
m = Number(4)

print(n + m)

# p1+p2 = p1.__add__(p2)
# p1-p2 = p1.__sub__(p2)
# p1*p2 = p1.__mul__(p2)
# p1/p2 = p1.__truediv__(p2)
# p1//p2 = p1.__floordiv__(p2)
# == = __eq__
# len(x) = __len__
# str(x) = __str__  
# x in y = __contains__
# -x = __neg__

# str__() # used to set what gets displayed upon calling str(obj)
# __len__() # used to set what gets displayed upon calling .__Len__() or len(obj)
