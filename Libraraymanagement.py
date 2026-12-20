class Library:
    def __init__(self):
        self.books=[]

    def add_book(self):
        book=input("Enter book name: ")
        self.books.append(book)
        print("Book added successfully")

    def remove_book(self):
        book=input("Enter book name to remove: ")
        if book in self.books:
            self.books.remove(book)
            print("Book removed successfully")
        else:
            print("Book not found")

    def issue_book(self):
        book=input("Enter book name to issue: ")
        if book in self.books:
            self.books.remove(book)
            print("Book issued successfully")
        else:
            print("Book is not available")

    def return_book(self):
        book=input("Enter book name to return: ")
        self.books.append(book)
        print("Book returned successfully")

    def display_books(self):
        print("\nAvailable books: ")
        for book in self.books:
            print(book)

l=Library()

while True:
    print("\n1. ADD BOOK")
    print("2. REMOVE BOOK")
    print("3. ISSUE BOOK")
    print("4. RETURN BOOK")
    print("5. DISPLAY BOOKS")
    print("6. EXIT")

    choice=int(input("Enter your choice: "))

    if choice==1:
        l.add_book()
    elif choice==2:
        l.remove_book()
    elif choice==3:
        l.issue_book()
    elif choice==4:
        l.return_book()
    elif choice==5:
        l.display_books()
    elif choice==6:
        print("Thank you")
        break
    else:
        print('Invalid choice')
