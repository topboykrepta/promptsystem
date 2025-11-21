Object-Oriented Programming (OOP) in Python

This project provides simple examples demonstrating Object-Oriented Programming (OOP) concepts in Python.
It includes:

A basic example using a Car class

A more advanced example simulating an ATM system using a BankAccount class

What is OOP?

Object-Oriented Programming (OOP) is a programming paradigm that uses objects and classes to structure code.

✔ Class

A class is a blueprint for creating objects. It defines properties (variables) and behaviors (methods).

✔ Object

An object is an instance of a class created using that blueprint.

1. Car Class Example

This example demonstrates how to create a simple class and object.

Code Example
class Car:
    def __init__(self, color, brand, year):
        self.color = color
        self.brand = brand
        self.year = year
    
    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")

# creating an object
my_car = Car("red", "Toyota", 2020)

my_car.start()
my_car.stop()

print(my_car.color)
print(my_car.brand)

What It Demonstrates

Class creation

Constructor (__init__)

Methods

Creating and using objects

Accessing attributes

2. BankAccount Class (ATM Simulation)

This part of the project uses OOP to simulate ATM operations such as:

Logging in using PIN

Checking account balance

Depositing money

Withdrawing money

It also demonstrates:

Encapsulation (using private variable __balance)

Data validation

User interaction through a menu

Code Example
class BankAcccount:
    def __init__(self, owner, pin, balance=0):
        self.owner = owner
        self.pin = pin
        self.__balance = balance

    def check_pin(self, pin):
        return self.pin == pin

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance is {self.__balance}")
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
    print("Logged in successfully")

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

Features

Encapsulation using private attributes

PIN verification system

Deposit and withdrawal functionality

ATM-style interactive menu

Error handling for invalid inputs

How to Run

Install Python (3.x recommended)

Save the script in a .py file

Run the file:

python filename.py

Future Enhancements

You can upgrade this project by adding:

PIN change feature

More than one user

Transaction history

Savings vs Current account types

Database storage