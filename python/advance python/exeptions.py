'''while True:
    print('press q to quet')
    a=input('enter value :')
    if a=='q':
     break   
    try:
       print('trying...')
       a=int(a)
       if a>6:
          print(f'your enterd value is greater then 6')
    except Exception as e:
       print(f'your enterd value in an errar {e}')
print(f'thankyou! for playing a game')  '''

'''try:
    a=int(input('Enter a number:'))
    c=1/a
    print(c)
except ValueError as e:
    print('please Enter valid value')        #handaling differant exception 
except ZeroDivisionError as e:
    print('make shor your not divisable by 0') 
print('thanks for using this code')  '''

'''try:
    i=int(input('Enter a number:'))
    c=1/i
except Exception as e:
    print(e)
else:                                       #useing else function
    print('we are successful')'''

'''try:
    i=int(input('Enter a number:'))
    c=1/i
except Exception as e:
    print(e)
    exit()
finally:                               #using finally key word
    print('we are done')
print('thanyou! for useing this code')         
'''                      
'''a=50                                 #global satament
def fun1():
      global a 
      print(f'print satatment {a}')
      a=4  
fun1()                            #locale satment
print(f'print statment two {a}')
print(f'print statment three {a}')'''
''''
list=[10,1.3,False,'darshan']
for index,item in enumerate(list):
    print(item,index)
'''
'''a=[3,6,7,8,9,12,15,16,20,21]
b=[i for i in a if i%2==0]
print(b)
t=[1,2,3,1,2,4,4,3]
s={i for i in t} 
print(s)'''

'''def readfile(filename):
    try:
        with open(filename,'r') as f:
            print(f.read())
    except FileNotFoundError:
        print(f'file{filename} is not found')
readfile('Example.txt')              '''

'''l=[1,2,3,4,5,6,7,8,9]
for index,item in enumerate(l):
    if index==2 or index==4 or index==6:
       # print(index,item)
        print(f'the {index+1}th element is {item}')'''

'''num=int(input('eneterv num value:'))
table=[num*i for i in range(1,11)]
print(table)'''
'''
a=int(input('Enter number a:'))
b=int(input('Enter number b:'))
try:
    print(a/b)
except:
    print('infinite')    '''

'''num=int(input('Enter number:'))
table=[num*i for i in range(1,11)]
print(table)
with open("sample.txt", "w") as f:
    f.write(str(table))
    f.write('\n')'''

'''i=int(input("enter i value:"))
for i in range (i):
  with open(f"sample.txt", "w") as f:
     for j in range (1,11):             #Tables 
          f.write(f"{i}X{j}={i*j}")
          if j!=10:
              f.write("\n")'''

def greet(name):
    print(f'good morning!,{name}')
if __name__=='__main__' :
    n=input('enter name:\n')
    greet(n)