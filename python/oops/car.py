'''class car:
    def __init__(self,model,year):
        self.model=model
        self.year=year
    def display__info(self):
        print(f"car:{self.model},{self.year}")
c1=car("bmw",2025)
c1.display__info()
'''

class car:
    def __init__(self,model,year,ownername):
      self.model=model
      self.year=year
      self.ownername=ownername
    def display__info(self):
       print(f"car: {self.model},{self.year},{self.ownername}")
c1=car("bmw",2030,"Darshan")
c1.display__info()      