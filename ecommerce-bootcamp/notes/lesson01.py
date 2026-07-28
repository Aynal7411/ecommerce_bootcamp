class Product:

    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

product1 = Product("MacBook Pro", 250000, 8)

product2 = Product("Dell XPS", 180000, 12)   

print(product1.name)
print(product2.name)

class Customer:

    def __init__(self,name,email,phone,address):
        self.name =name
        self.email =email
        self.phone =phone
        self.address=address


customer1 =Customer("Rahim","rahim@gmail.com",  "01712345678","Dhaka")  
customer2=Customer("Karim","karim@gmail.com",  "01712345678","Bogura")

print(customer1.name,customer1.phone)
print(customer2.name,customer2.phone)











      