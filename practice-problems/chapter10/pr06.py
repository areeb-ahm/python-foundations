"""
Can you change the self-parameter inside a class to something else (say
“harry”). Try changing self to “slf” or “harry” and see the effects.
"""

import random

class Train:
    def __init__(harry, id):
        harry.id = id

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