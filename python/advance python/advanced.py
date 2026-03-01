'''sum=lambda a,b,c:a*b*c
d=sum(5,3,4)                   #using lambda keyword
print(d)'''


'''name='darshan'
gender='boy'
a="{} is a good {}".format(name,gender)   # using formet
print(a)'''
'''
l=['computer','laptop','mous','mobile','cpu','keyboard','charger']    #join and bin method
a="\n".join(l)      
print(a)
print(type(a))'''

'''fun=lambda a:a+5
squar=lambda a:a*a
sum=lambda a,b,c:a+b+c
a=int(input('Enter a value:'))      # using lambda keyword
print(fun(a))
print(squar(a))
print(sum(a,5,10))'''

'''def squar(num):
    return num*num
l=[1,2,4]
l2=[]
l3=[2,4,6]
for item in l:                        # map method
    l2.append(squar(item))
    
print(list(map(squar,l)))
print(l2)
print(list(map(squar,l3))) '''   

'''name=input('Enter student name:')
marks=int(input('Enter student marks:'))
phoneno=int(input('Enter student phone number:'))
templat='Tha name of the student is {},his marks are {} and phone number is {} '
output=templat.format (name,marks,phoneno)
print(output)'''

'''l = [str(i*7) for i in range (1,11)]

verticletable="\n".join(l)
print(verticletable) '''

l=[2,5,20,36,35,40,50,51]
a = filter(lambda a: a%5==0,l)
print(list(a))