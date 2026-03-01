import random
randnumber=random.randint(1,100)
userguess=None
guesses=0

while(userguess != randnumber):
    userguess=int(input('enter your guess:'))
    guesses +=1
    if (userguess==randnumber):
        print('your guess is right!')
    else: 
        if(userguess>randnumber):
            print('your guessed it wrong! enter a small number')
        else:
            print('your guessed it wrong! enter a large number') 
print(f'you guessed the number in {guesses} guesses')
with open('sample.txt' 'r') as f:
    sample=int(f.read())
if(guesses<sample): 
  print('you have just broken high score!')
  with open('sample.txt' 'w') as f:
      f.write(str(guesses))                     
