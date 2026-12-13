''''' Write a class train which has methods to book a ticket,
get status(no of seats) and get fare info of train running under railway'''


class Myclass:
    def __init__(self, value):
        self._value = value

    @property
    def value(self):
        return self._value