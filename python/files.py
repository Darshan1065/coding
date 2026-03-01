'''f=open("age.py","r")
text=f.read()     #Reading a file
print(text)
f.close()'''

'''f=open("age.py","w")
text=f.write("n=18 if n>=18: print('he is adult') else: print('he is child')")
print(text)     #Writeing a file
f.close()'''
 
'''with open("sample.txt","r") as f:
  a=f.read()
with open("sample.txt","w") as f: #useing with in file
  a=f.write("I am Darshan") 
print(a)'''

'''f=open("sample.txt")
t=f.read()
if "twincle" in t:
    print("twincle is present")
else:
    print("twincle is not present")  
f.close()'''

'''i=int(input("enter i value:"))
for i in range (i):
  with open(f"sample.txt", "w") as f:
     for j in range (1,11):             #Tables 
          f.write(f"{i}X{j}={i*j}")
          if j!=10:
              f.write("\n")'''

'''with open("sample.txt") as f:
   content = f.read()
content=content.replace("donkey","#$%^&#") #replaceing words in file
with open("sample.txt","w") as f:
    f.write(content)'''

'''with open("sample.txt") as f:
  content = f.read()
with open("copy.txt","w") as f:  #creating file as same content
  f.write(content)'''

'''file1="sample.txt"
file2="copy.txt"
with open("sample.txt") as f:
  f1=f.read()
with open("copy.txt") as f:
  f2=f.read()                   #finding fils have similer content
  if f1==f2:
    print("files are identical")
  else:
    print("files are not identical")'''

'''with open("copy.txt","w") as f: #To make file as empty
    f.write("")'''              

import os
oldname="Example.txt"
newname="copy.txt"
with open("Example.txt") as f:    #renameing a file name
  content=f.read()
with open("copy.txt", "w") as f:
  f.write(content)
  os.remove(oldname)