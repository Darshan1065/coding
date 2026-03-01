class library:
    def __init__(self,bookname):
        self.books=bookname
    def displayAvailablebooks(self):
        print('books are pressent in linrary')
        for book in self.books:
            print(' * ' + book)
    def borrowbook(self,bookname):
        if bookname in self.books:
            print(f'you have been issued {bookname} book,please return it before 30 days')
            self.books.remove(bookname)
            return True
        else:
            print(f'sorry this book is not thier in this library or it is alrady issused to someone')
            return False
    def returnbook(self,bookname):
        self.books.append(bookname)  
        print('thanks! for takeing book and returnd it on time')
        
class Student:
    def requestbook(self):
        self.books=input('Enter the name of the books:')
        return self.books
    
    def returnbook(self):
        self.books=input('Enter the name of the book you want to return:')
        return self.books
    
if __name__== '__main__':
    centralibrary=library(['algorithms','dsa book','basic java','computer networks'])
    student=Student()
    while(True):
        print('welcoming')
        a=int(input('enter a choice:'))
        if a==1:
           centralibrary.displayAvailablebooks()
        elif a==2:
            centralibrary.borrowbook(student.requestbook())
        elif a==3:
            centralibrary.returnbook(student.returnbook())
        elif a==4:
            print('thanks! for useing this library for your studeies')
            exit()
        else:
            print('invalid choice!')            


                    