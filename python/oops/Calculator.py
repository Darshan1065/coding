'''class calculator():
    def __init__(self,num1):
        self.number=num1
        
    def square(self):
        print(f"the value is {self.number} square is {self.number**2}")
    def squareroot(self):
        print(f"the value is {self.number} squareroot is {self.number**0.5}")    
    def cube(self):
        print(f"the value is {self.number} cube is {self.number**3}")  

    @staticmethod
    def greet():
       print(f"*******hello there welcome to the best calcutare of the world*******")

a=calculator(2)
a.greet()
a.square()
a.squareroot()
a.cube()'''

'''class sample():
    a="darshan"
obj=sample()
obj.a="Drashan"

print(sample.a)
print(obj.a)'''

'''class train():
    def __init__(self, name, fare, seats):
        self.name=name
        self.fare=fare
        self.seats=seats
    def getstatus(self):
        print(f"*********************")
        print(f"the name of the train is {self.name}")
        print(f"the seats availeble in the train are {self.seats}")    
        print(f"*********************")
    def fareinfo(self):
        print(f"the price of the ticket is: Rs{self.fare}")
    def booktickets(self):
        if(self.seats>0):
            print(f"you are ticket as been bookd! and seat number is {self.seats}")     
            self.seats=self.seats-1
        else:
            print(f"sorry train tickets are fulled")
    def cancelticket(self,seatno):
        pass
intercity=train("intercity express", 90, 3)
intercity.getstatus()
intercity.booktickets()
intercity.booktickets()
intercity.booktickets()
intercity.getstatus()'''

class sample():
    def __init__(self,  name):
        self.name=name

object = sample("darshan")
print(object.name)        
        