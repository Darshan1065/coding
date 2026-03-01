'''class Employee():
    company="google"
    def getsalary(self,signeture):
        print(f"the salary of this employee in {self.company} is {self.salary} \n{signeture}")

    @staticmethod
    def greet():
        print("good morning, sir!")

    @staticmethod
    def  time():
        print("the time is 9am in the mornign")   
darshan =Employee()
darshan.salary=100000
darshan.getsalary("Thanks!")
darshan.greet()
darshan.time()'''

class employee():
    campany = "google"
    def __init__(self, name, salary, subunit):
        self.name=name
        self.salary=salary
        self.subunit=subunit
        print("employee is created!")
    def getdetails(self):
        print(f"Tha name of the employee is {self.name}")
        print(f"the salaru=y of employee is {self.salary}")
        print(f"the sununit of employee is {self.subunit}")

    def getsalary(self,signeture):
        print(f"salary for this employee working in {self.company} is {self.salary}\n{signeture}")

    @staticmethod
    def greet():
        print("Good Morning!,sir")

    @staticmethod
    def time():
        print("the time is 9am in the morning")  

darshan=employee("darshan", 1000000, "youtube" )
darshan.getdetails()
darshan.greet()
darshan.time()


