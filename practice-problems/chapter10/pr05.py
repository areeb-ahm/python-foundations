"""
Write a Class ‘Train’ which has methods to book a ticket, get status (no of seats)
and get fare information of train running under Indian Railways.
"""

import random

class Train:
    def __init__(self, id):
        self.id = id

    def bookTicket(self):
        print(f"Train with train id {self.id} is booked.")

    def getStatus(self):
        print(f"Train ID: {self.id}.")

    def getInfo(self):
        print(f"Fare: {random.randint(100, 1000)}.")

t1 = Train(3421)

t1.bookTicket()
t1.getStatus()
t1.getInfo()