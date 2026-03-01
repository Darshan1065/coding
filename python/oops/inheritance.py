'''class Employee():
    company='google'
    def showdetailes(self):
        
        print(f'this is an employee ')
class programmer(Employee):
    language ='python'
    def getlanguage(self):
        print(f'the language is {self.language}')
    def showdetailes(self):
        print(f'this is an programmer')
e=Employee()
e.showdetailes()
p=programmer()
p.showdetailes()
print(p.company)'''

'''class person:
    country="india"
    def takebreath(self):
        print('I am breathing....')
class employee(person):
    company="google"         
    def getsalary(self):
        print(f'salary is {self.salary}')
    def takebreath(self):
       print(f'I am an employee so I am lukiy breathing..')
class programmer(employee):
    company='fiverr'
    def getsalary(self):
        print(f'no salry to programmers')
    def takebreath(self):
        print(f'I am a programmer so y=i am breathinkg++..')
p=person()
p.takebreath()

e=employee()
e.takebreath()
print(e.company)

pr=programmer()
pr.takebreath()
print(pr.company)
print(pr.country)'''

class person():
    country='India'
    def __init__(self):
        print('initializing person...\n')
    def takebreath(self):
        print('I am breathing....')   
class employee(person):
    company='google'
    def __init__(self):
        super().__init__()
        print('initializing employee..\n')
    def getsalary(self):
        print(f'salary is {self.salary}')
    def takebreath(self):                                          #using super() method
        super().takebreath()  
        print('I am an employee lso I am luckily breathing')
class programmer(employee):
    company='fiverr'
    def __init__(self):
        print('initializing programmer...\n')
    def getsalary(self):
        print(f'the programmer not get any salary')
    def takebreath(self):
        super().takebreath()
        print('I am programmer so I am lucily breathing')

p=person()
p.takebreath()

e=employee()
e.takebreath()

pr=programmer()
pr.takebreath()


