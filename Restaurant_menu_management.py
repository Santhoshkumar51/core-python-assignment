class Restaurant_menu_management():
    def __init__(self):
        self.menu=[]
    def add_item(self,item):
        self.menu.append(item)
    def remove_item(self,item):
        if(item in self.menu):
            item_index=self.menu.index(item)
            del self.menu[item_index]
        else:
            print("item is not available in menu")
    def check_menu(self,item):
        if(item in self.menu):
            print(f"Availability : {item} is available")
        else:
            print(f"{item} is not available")
    def menu_items(self):
        print("Updated menu:",self.menu)
customer1=Restaurant_menu_management()
customer1.add_item("Burger")
customer1.add_item('Pizza')
customer1.add_item('French Fries')
customer1.add_item('Wings')
customer1.menu_items()
customer1.remove_item('Wings')
customer1.menu_items()
customer1.check_menu("Pizza")

