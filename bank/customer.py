class Customer:
    def __init__(self,name,address,phone):
        self.name = name
        self.address = address
        self.phone = phone
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Address: {self.address}")
        print(f"Phone: {self.phone}")