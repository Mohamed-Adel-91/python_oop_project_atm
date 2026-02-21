
class User():
    def __init__(self, name, email, password=None):
        self.name = name
        self.email = email
        self.__password = password

    def display_info(self):
            print(f"Name: {self.name}, Email: {self.email}")

class Customer(User):
    def __init__(self, name, email, password, balance):
        super().__init__(name, email, password)
        self.balance = balance

    def display_info(self):
        password = input(f"Enter password to view info of {self.name}: ")
        if password == self._User__password:
            super().display_info()
            print(f"Customer Balance: {self.balance}")
        else:
            print("Incorrect password. Cannot display customer info.")

    def make_withdrawal(self, amount):
        password = input(f"Enter password to make withdrawal for {self.name}: ")
        if password == self._User__password:
            if amount > 0 and amount <= self.balance:
                self.balance -= amount
                print(f"Withdrawal of {amount} successful. New balance: {self.balance}")
            else:
                print("Invalid withdrawal amount")
        else:
            print("Incorrect password. Cannot make withdrawal.")

    def make_deposit(self, amount):
        password = input(f"Enter password to make deposit for {self.name}: ")
        if password == self._User__password:
            if amount > 0:
                self.balance += amount
                print(f"Deposit of {amount} successful. New balance: {self.balance}")
            else:
                print("Invalid deposit amount")
        else:
            print("Incorrect password. Cannot make deposit.")

user1 = User("Ali", "ali@example.com")
customer1 = Customer("Sara", "sara@example.com", "password123", 1000)

user1.display_info()
print("-----------------------------")
customer1.display_info()
print("-----------------------------")
customer1.make_withdrawal(900)
print("-----------------------------")
customer1.make_deposit(20)
print("-----------------------------")
customer1.display_info()

