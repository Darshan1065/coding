sub1=int(input('enter first subject marks:'))
sub2=int(input('enter seconde subject marks:'))
sub3=int(input('enter therde subject marks:'))

if(sub1<33 or sub2<33 or sub3<33):
    print("You are fail because you have less than 33% in one of the subjects")
elif(sub1+sub2+sub3)/3 < 40:
    print("You are fail due to total percentage less than 40")
else:
    print("Congatulations! You passed the exam")