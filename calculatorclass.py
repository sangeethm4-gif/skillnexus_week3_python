class Calculator:
    def add(self):
        try:
            a=float(input("Enter first number: "))
            b=float(input("Enter second number: "))
            print("Addition: ",a+b)
        except ValueError:
            print("Please enter valid numbers!")

    def subtract(self):
        try:
            
            a=float(input("Enter first number: "))
            b=float(input("Enter second number: "))
            print("Suntraction: ",a-b)
        except ValueError:
            print("Please enter valid numbers!")

    def multiply(self):
        try:
                    
            a=float(input("Enter first number: "))
            b=float(input("Enter second number: "))
            print("Multiplication: ",a*b)
        except ValueError:
            print("Please enter valid numbers!")

    def division(self):
        try:
                            
            a=float(input("Enter first number: "))
            b=float(input("Enter second number: "))
            print("Division: ",a/b)
        except ValueError:
            print("Please enter valid numbers!")
        except ZeroDivisionError:
            print("Cannot divide by zero")

c=Calculator()

while True:
    print('1. ADDITION')
    print('2. SUBTRACTION')
    print('3. MULTIPLICATION')
    print("4. DIVISION")
    print('5. EXIT')

    choice=int(input("Enter your choice: "))
    if choice==1:
        c.add()
    elif choice==2:
        c.subtract()
    elif choice==3:
        c.multiply()
    elif choice==4:
        c.division()
    elif choice==5:
        print("Thank you")
        break
    else:
        print("Invalid choice")
