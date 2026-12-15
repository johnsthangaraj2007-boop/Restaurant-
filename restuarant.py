class FoodItem:
    def __init__(self, name, price, quantity):
        self.name = name
        self.__price = price  
        self.quantity = quantity
    def get_price(self):
        return self.__price
    def set_price(self, price):
        self.__price = price
    def subtotal(self):
        return self.__price * self.quantity
class Order:
    def __init__(self, customer):
        self.customer = customer
        self.items = [ ]
    def add_item(self, item):
        self.items.append(item)
    def generate_bill(self, discount):
        total = 0
        for item in self.items:
            total += item.subtotal()
        discount_amount = total * discount / 100
        final_amount = total - discount_amount
        print("\n---------------------------------------")
        print("\nRestaurant Order Receipt")
        print("\n---------------------------------------")
        print("Customer Name:", self.customer)
        for item in self.items:
            print("Food Item:", item.name)
            print("Price:", item.get_price())
            print("Quantity:", item.quantity)
        print("Subtotal:", total)
        print("Discount:", discount_amount)
        print("Final Amount:", final_amount)
        try:
            with open("order.txt", "a") as f:
                f.write("Customer: " + self.customer + "\n")
                f.write("Food: " + item.name + "\n")
                f.write("Final Amount: " + str(final_amount) + "\n")
            print("Order saved successfully.")
        except Exception:
            print("File Error!")
try:
    name = input("Enter Customer Name: ")
    food = input("Enter Food Item: ")
    price = float(input("Enter Price: "))
    quantity = int(input("Enter Quantity: "))
    discount = float(input("Enter Discount Percentage: "))
    if price < 0 or quantity <= 0 or discount < 0 or discount > 100:
        raise ValueError
    item = FoodItem(food, price, quantity)
    order = Order(name)
    order.add_item(item)
    order.generate_bill(discount)
except ValueError:
    print("Please Enter Valid Input!")