
''' Write a class train which has methods to book a ticket,
get status(no of seats) and get fare info of train running under railway'''


from random import randint  # randint(a, b) returns a random integer in [a, b], inclusive


class Train:
    def __init__(self, trainNo, seats=50):
        self.trainNo = trainNo
        self.seats = seats

    def book(self, fro, to):
        if self.seats == 0:
            print(f"Sorry, train no: {self.trainNo} is full")
            return
        self.seats -= 1
        print(f"Ticket is booked in train no: {self.trainNo} from {fro} to {to}")

    def getStatus(self):
        print(f"Train no: {self.trainNo} has {self.seats} seats available")

    def getFareInfo(self, fro, to):
        print(f"Ticket fare in train no: {self.trainNo} from {fro} to {to} is {randint(222, 555)}")


t = Train(1234)
t.book("ktm", "Dhn")
t.getStatus()
t.getFareInfo("ktm", "Dhn")