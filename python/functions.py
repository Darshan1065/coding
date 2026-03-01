'''def greet(name):
    print(f"Hello, {name}!")
    greet("Alice")'''


'''def add(a, b=0):
    return a + b
result = add(5, 3) 
print(result)'''

'''def greet_user(name="Guest"):
    print(f"hello, {name}!")

# Call the function with and without arguments
greet_user("darshan")'''
 

'''def calculate(a,b):
   return a+b,a-b,a*b,a/b  
add,multiply,subtract,divide=calculate(10,2)
print(f"Add={add},Multiply={multiply},Subtract={subtract},Divide={divide}")'''

def maximum(num1,num2,num3):
    if(num1>num2):
        if(num2>num3):
            return num1
        else:
            return num3
    else:
        if(num2>num3):
            return num2
        else:
            return num3
        
m=maximum(20,50,30)
print("the value of the maximum is "+str(m))   

    