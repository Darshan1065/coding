class programmer():
    company="Microsoft"
    def __init__(self, name, product):
        self.name=name
        self.product=product
    def getinfo(self):
        print(f"the name of the {self.company} progarammer is {self.name} and product is {self.product} ")

darshan=programmer("darshan","developer")
Darshan=programmer("Darshan","github")
darshan.getinfo()
Darshan.getinfo()        
