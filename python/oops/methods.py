'''class employee():
    company='google'
    salary=1000000
    location='banglore'

    @classmethod
    def changesalary(cls,sal):   # we using class method
        cls.salary = sal
e=employee()
print(e.salary)
e.changesalary(1500000)
print(e.salary)
print('salary of employee is changed' )'''


'''class employee():
    company='google'
    salary=5600
    salarybonus=400

    @property
    def totalsalary(self):
        return self.salary +  self.salarybonus
    
    @totalsalary.setter
    def totalesalary(self,val):
        self.salarybonus = val - self.salary

e=employee()
print(e.totalsalary)
e.totalesalary=5800
print(e.salary)
print(e.salarybonus)'''

'''class number():
    def __init__(self,num):
        self.num=num 
    def __add__(self,num2):
        print('lets add') 
        return self.num + num2.num
    def __mul__(self,num2):
        print('lets multiply')                   #Instance methode
        return self.num * num2.num
n1=number(20)
n2=number(5)
sum=n1+n2
mul=n1*n2
print(sum)
print(mul)            '''

'''class student():
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def avg(self):               #Instance methode
        return (self.a+self.b)/2
s1=student(10,20)
print(s1.avg())'''

class Student():
    name='darshan'
    def __init__(self,a,b):
        self.a=a
        self.b=b
    @staticmethod
    def info():
     return 'student.name'
print(Student.info())
            
        

               

