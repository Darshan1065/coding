'''def factoriyal(n):
    
     if n==0 or n==1:
        return 1
     else:
        return n * factoriyal(n-1)
f=factoriyal(5)
print(f)'''


def fibonacci(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)
        for i in range(10):
                          print(fibonacci(i), end="")  