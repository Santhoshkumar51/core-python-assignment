class E_commerce_cart():
    def __init__(self):
        self.cart={}
        self.tot_price=0
    def add_item(self,item,price):
        self.cart[item]=price
        self.tot_price+=price
    def remove_item(self,item):
        item_price=self.cart.pop(item,0)
        self.tot_price-=item_price
    def calc_price(self):
        if(len(self.cart)>5):
            return self.tot_price-self.tot_price*0.1
        return self.tot_price
    def cart_items(self):
        print(list(self.cart.keys()))
customer1=E_commerce_cart()
customer1.add_item("Laptop", 50000)
customer1.add_item('Headphones', 2000)
customer1.add_item('Mouse', 500)
customer1.add_item('Keyboard', 1500)
customer1.remove_item('Keyboard')
customer1.add_item( 'USB Cable', 750)
customer1.add_item( 'Cooling Pad', 950)
print(f"Total price: {customer1.calc_price()}")
customer1.cart_items()

