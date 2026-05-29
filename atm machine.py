# atm machine 
from platform import machine


balance = 100000
def check_balance():
    print(f"Your current balance is: {balance}")
def withdraw(amount):
    global balance
    if amount > balance:
        print("Insufficient funds.")
    else:
        balance -= amount
        print(f"You have withdrawn: {amount}")
        check_balance()

def enter_your_pin():
    pin = int(input("Enter your ATM PIN: "))
    if pin == 1234:
        print("Login Successful")
        print("Your current balance is:", balance)
        return True
    else:
        print("Wrong PIN")
        return False

# main function
def main():
    if enter_your_pin():
        while True:
            print("\nMenu:")
            print("1. Check Balance")
            print("2. Withdraw")
            print("3. Exit")
            choice = input("Please select an option: ")
            if choice == "1":
                check_balance()
            elif choice == "2":
                amount = float(input("Enter the amount to withdraw: "))
                withdraw(amount)
            elif choice == "3":
                print("Thank you for using the ATM. Goodbye!")
                break
            else:
                print("Invalid option. Please try again.")
print("successfully withdrawn amount.")