import json
import random
import string
from pathlib import Path

class Bank:
    database = 'data.json'
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
    except Exception as err:
         print(f"an exception occured as {err}") 

    @staticmethod
    def update():
        with open(Bank.database, 'w') as fs:
            fs.write(json.dumps(Bank.data))

    @classmethod
    def __accountNumberGenerator(cls):
        digits = random.choices(string.digits, k=10)
        return "".join(digits)

    def CreateAccount(self):
        info = {
            "name": input("Enter your name: "),
            "age": int(input("Enter your age:")),
            "email": input("Enter your Email: "),
            "pin": int(input("Enter your Pin: ")),
            "accountNumber": Bank.__accountNumberGenerator(),
            "balance": 0
        }

        if info['age'] < 18:
            print("Your are less than 18 years, cannot open account")
        if  len(str(info['pin'])) <= 4:
            print("Your Pin is too short")
        else:
            print("Account has been created sucessfully")

            for i in info:
                print(f"{i}: {info[i]}")
                print("Please note down your account number")
        Bank.data.append(info)
        Bank.update()

    def depositmoney(self):
        account = input("Please Tell your account number: ")
        pin = int(input("Please tell your Pin: "))

        userdata = [i for i in Bank.data if i['accountNumber'] == account and i['pin'] == pin]

        if userdata == []:
            print("Sorry Account not found")

        else: 
            amount = int(input("How much you want to deposit:"))
            if amount > 200000 or amount == 0:
                print("Sorry limit reached or you have enter invalid amount")
            else:
                userdata[0]['balance'] += amount
                Bank.update()
                print("Amount is Deposit sucessfully")

    def withdrawMoney(self):
        account = input("Please Tell your account number: ")
        pin = int(input("Please tell your Pin: "))

        userdata = [i for i in Bank.data if i['accountNumber'] == account and i['pin'] == pin]
        
        if userdata == []:
            print("Sorry Account not found")
        
        else: 
            amount = int(input("How much you want to withdraw:"))
            if amount > userdata[0]['balance']:
                print("Sorry! Insufficent Balance")
            elif amount == 0:
                print("Invalid amount Enter")
            else:
                userdata[0]['balance'] -= amount
                Bank.update()
                print("Amount Withdraw sucessfully")

    def checkBalance(self):
            account = input("Please Tell your account number: ")
            pin = int(input("Please tell your Pin: "))
    
            userdata = [i for i in Bank.data if i['accountNumber'] == account and i['pin'] == pin]
            
            if userdata == []:
                print("Sorry Account not found")
            
            else: 
               print(f"Your account balance is: {userdata[0]['balance']}")

    def updateAccount(self):
        account = input("Please Tell your account number: ")
        pin = int(input("Please tell your Pin: "))

        userdata = [i for i in Bank.data if i['accountNumber'] == account and i['pin'] == pin]

        if userdata == []:
            print("Sorry Account not found")

        else:
            print("Press Enter to keep the old value")
            name = input("Enter new name: ")
            email = input("Enter new Email: ")
            newpin = input("Enter new Pin: ")

            if name != "":
                userdata[0]['name'] = name
            if email != "":
                userdata[0]['email'] = email
            if newpin != "":
                userdata[0]['pin'] = int(newpin)

            Bank.update()
            print("Account updated sucessfully")

    def deleteAccount(self):
        account = input("Please Tell your account number: ")
        pin = int(input("Please tell your Pin: "))

        userdata = [i for i in Bank.data if i['accountNumber'] == account and i['pin'] == pin]

        if userdata == []:
            print("Sorry Account not found")

        else:
            confirm = input("Are you sure you want to delete your account? (y/n): ")
            if confirm == "y":
                Bank.data.remove(userdata[0])
                Bank.update()
                print("Account deleted sucessfully")
            else:
                print("Account not deleted")



user = Bank()

while True:
    print("\n----------- MENU -----------")
    print("press 1 for creating an account")
    print("press 2 for depositing money")
    print("press 3 for withdrawing the money")
    print("press 4 for checking the balance")
    print("press 5 for updating the account")
    print("press 6 for deleting the account")
    print("press 0 to exit")

    try:
        check = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input, please enter a number")
        continue

    if check == 0:
        print("Thank you for using our bank. Goodbye!")
        break
    elif check == 1:
        user.CreateAccount()
    elif check == 2:
        user.depositmoney()
    elif check == 3:
        user.withdrawMoney()
    elif check == 4:
        user.checkBalance()
    elif check == 5:
        user.updateAccount()
    elif check == 6:
        user.deleteAccount()
    else:
        print("Invalid choice, please try again")