class Product:
    def __init__(self,name,price,quantity):
        self.name=name
        self.price=price
        self.quantity=quantity

    def calculate_amount(self):
        return self.price * self.quantity

class Bill:
    def __init__(self):
        self.products=[]

    def add_product(self):
        try:
            name=input('Enter product name: ')
            if not name:
                print('Product name cannot be empty')
                return
            price=float(input('Enter product price: '))

            if price<=0:
                print('Price must be greater than zero!')
                return
            quantity=int(input('Enter quantity: '))

            if quantity<=0:
                print('Quantity must be greater than zero!')
                return
            product=Product(name,price,quantity)
            self.products.append(product)

            print("Product added successfully!")

        except ValueError:
            print('Invalid input! Enter valid numbers.')

    def generate_bill(self):
       
        if not self.products:
            print('No products added')

            return
        total=0
        print('\n'+'='*65)
        print('                   CUSTOMER ADDED                ')
        print('='*65)

        print(f"{'Product':<20}{'Price':>12}{'Quantity':>12}{'Amount':>15}")
        print('-'*65)

        for product in self.products:
            amount=product.calculate_amount()
            total+=amount

            print(f"{product.name:<20}"f"{product.price:>12.2f}"f"{product.quantity:>12}"f"{amount:>15.2f}")
        tax=total*0.05
        final_amount=total+tax
        print('-'*65)
        print(f"{'Total Amount:':>44}{total:>15.2f}")
        print(f"{'Tax (5%):':>44}{tax:>15.2f}")
        print('='*65)
        print(f"{'Final Amount:':>44}{final_amount:>15.2f}")
        print('='*65)


bill=Bill()

while True:
    print("\n------------BILLING SYSTEM-------------")
    print("1. ADD PRODUCT")
    print("2. GENERATE BILL")
    print("3. EXIT")
    choice=int(input('Enter your choice: '))

    if choice==1:
        bill.add_product()
    elif choice==2:
        bill.generate_bill()
    elif choice==3:
        print("Thank you for using Billing system")
        break
    else:
        print("Invalid choice! Please select 1 or 2 or 3.")




    
        