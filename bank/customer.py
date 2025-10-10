class Customer:
    customer_counter = 1000
    def __init__(self,name,address,phone):

        self.customer_id = Customer.customer_counter
        Customer.customer_counter += 1
        self.name = name
        self.address = address
        self.phone = phone
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Address: {self.address}")
        print(f"Phone: {self.phone}")