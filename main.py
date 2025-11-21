# oop in python 

# class - a blueprint of an object
# an object is an instance class 

# class Car:
#     def __init__(self,color,brand,year):
#         self.color = color
#         self.brand = brand
#         self.year = year
    
#     def start (self):
#         print("Car started")
#     def stop (self):
#         print("Car stopped")

#     # creating an object
# my_car = Car("red","Toyota",2020)

# my_car.start()
# my_car.stop()

# print (my_car.color)
# print (my_car.brand)


class BankAcccount:
    def __init__(self, owner, pin, balance=0):
        self.owner = owner
        self.pin = pin
        self.__balance = balance
    def check_pin(self,pin):
        return self.pin == pin
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"deposited {amount}. New balance is {self.__balance}")
        else:
            print("Invalid amount")
    def withdraw(self, amount, pin):
        if self.check_pin(pin):
            if amount > 0 and amount <= self.__balance:
                self.__balance -= amount
                print(f"Withdrew {amount}. New balance is {self.__balance}")
            else:
                print("Insufficient funds or invalid amount")
        else:
            print("Invalid PIN")
    def get_balance(self, pin):
        return self.__balance if self.check_pin(pin) else "Invalid PIN"

# creating an object
account = BankAcccount("Antony", pin=1234, balance=1000)

entered_pin = int(input("Enter your PIN: "))

if account.check_pin(entered_pin):
    print("logged in successfully")

    while True:
        print("\n --- ATM MENU --- ")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Choose an option: ")
        if choice == '1':
            print(f"Your balance is: {account.get_balance(entered_pin)}")
        elif choice == '2':
            amount = float(input("Enter amount to deposit: "))
            account.deposit(amount)
        elif choice == '3':
            amount = float(input("Enter amount to withdraw: "))
            account.withdraw(amount, entered_pin)
        elif choice == '4':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")