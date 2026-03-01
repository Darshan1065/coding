'''class number:
    def add(self):
        return self.num1 + self.num2
    def subtract(self):
        return self.num1 - self.num2
    def multiplay(self):
        return self.num1 * self.num2
    def divid(self):
        return self.num1 / self.num2
n=number()
n.num1=10
n.num2=2
s=n.add(),n.subtract(),n.multiplay(),n.divid
print(s)   '''

a=int(input('Enter first number:'))
b=int(input('Enter second number:'))
print('sum of numbers is :',a+b)
print('subtraction of numbers is :',a-b)
print('multiplication of numbers is :',a*b)
print('divesion of this number is:',a/b)