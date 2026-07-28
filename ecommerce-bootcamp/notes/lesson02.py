class Product:

    def __init__(self,name,price,stock):

        self.name = name
        self.price=price
        self.stock=stock

    def display_info(self):
        print(f"Name :{self.name}")
        print(f"Price :{self.price}")
        print(f"Stck :{self.stock}")

    def update_price(self,new_price):
        if new_price <= 0:
          print("Price must be greater than zero.")
          return
        self.price = new_price

    def add_stock(self,quantity):
        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return
        self.stock+=quantity    

    def reduce_stock(self,quantity):
        if quantity <=0:
            print("Quantity must be greater than zero.")
            return
        if quantity > self.stock:
            print("Not enough stock.")
            return
        self.stock -= quantity    

    def __str__(self):
      return f"{self.name} - {self.price} - Stock: {self.stock}"


product1= Product("MacBook Pro",250000,15) 

product1.update_price(50000)

product1.add_stock(300)

product1.reduce_stock(50)

product1.display_info()

print(product1)

    
           