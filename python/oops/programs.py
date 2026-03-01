'''class c2dvec:
    def __init__(self, i, j):
        self.icap=i
        self.jcap=j
    def __str__(self):
        return f'{self.icap}i+{self.jcap}j'
class c3dvec(c2dvec):
    def __init__(self, i, j, k):
        super().__init__(i, j)
        self.kcap=k
    def __str__(self):
        return f'{self.icap}i+{self.jcap}j+{self.kcap}k'
v2d=c2dvec(20, 10)
v3d=c3dvec(20, 10,30)
print(v2d)
print(v3d) '''

'''class animals:
    animaltype='mammale'
class pets:
    color='white'
class dog:
    @staticmethod
    def bark():
        print('bow bow!')
d=dog()
d.bark()    '''

'''class employee():
    salary=1000
    increment=1.5
    @property
    def salaryafterincement(self):
        return self.salary*self.increment   
    @salaryafterincement.setter
    def salaryafterincememnt(self, sai):
        self.increment = sai/self.salary  

e=employee()
print(e.salaryafterincememnt)
print(e.increment)
e.salaryafterincememnt=2000
print(e.increment)'''

'''class complex():
    def __init__(self,r,i):
        self.real=r
        self.imaginary=i
    def __add__(self,c):
        return complex(self.real + c.real, self.imaginary + c.imaginary)
    def __mul__(self,c):
        mulr=self.real*c.real - self.imaginary*c.imaginary
        muli=self.real*c.imaginary + self.imaginary*c.real
        return complex(mulr,muli)
    def __str__(self):
        if self.imaginary<0:
            return f'{self.real} - {-self.imaginary}i'
        else:
            return f'{self.real} + {self.imaginary}i'
c1=complex(1, -4)
c2=complex(331, -37)  
print(c1 + c2)
print(c1 * c2)'''

class vector():
    def __init__(self,vec):
        self.vec=vec
    def __str__(self):
        return f'{self.vec[0]}i + {self.vec[1]}j + {self.vec[2]}k'
v1=vector([1, 2, 3])
v2=vector([4, 5, 6])
v3=vector([7, 8, 9])
print(v1)
print(v2)
print(v3)   

        
            
    


