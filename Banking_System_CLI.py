# Python Banking System CLI App

class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmounts
        else:
            self._balance += amount        

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmounts
        elif self._balance - amount < 0:
            raise ExceedingWithdraw
        else:
            self._balance -= amount

    @property
    def balance(self):
        return self._balance

    def __str__(self):
        return f"Account -> Owner: {self.owner}, Balance: ${self._balance:.2f}"

class SavingsAccount(Account):

    # assume interest rate cannot be determined by the user
    def apply_interest(self):
        self._balance += self._balance * 0.02

class CheckingAccount(Account):

    overdraft_limit = -500
    
    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmounts
        elif self._balance - amount < self.overdraft_limit:
            raise ExceedingWithdraw
        else:
            self._balance -= amount

class InvalidAmounts(Exception):
    pass

class ExceedingWithdraw(Exception):
    pass


def menu():
    
    print(" ### WELCOME TO THE BANKING PROGRAM ### ")

    accounts = {}

    running = True
    while running:
        print("Your options are as follows:")
        print("1. Create Savings Account")
        print("2. Create Checking Account")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Show Account Info")
        print("6. Apply Interest to Savings")
        print("7. Exit")
        
        try:
            choice = int(input("What would you like to do? Choose by entering a number: "))

            if choice == 1:
                owner_name = input("Please enter the account owner's name: ")
                while owner_name in accounts:
                    print("An account already belongs to this name.")
                    owner_name = input("Please enter another name: ")

                current_balance = float(input("Please enter your current balance: "))
                saving = SavingsAccount(owner=owner_name, balance=current_balance)       
                accounts[owner_name] = saving

            elif choice == 2:
                owner_name = input("Please enter the account owner's name: ")
                while owner_name in accounts:
                    print("An account already belongs to this name.")
                    owner_name = input("Please enter another name: ")

                current_balance = float(input("Please enter your current balance: "))
                checking = CheckingAccount(owner=owner_name, balance=current_balance)       
                accounts[owner_name] = checking

            elif choice == 3:
                name = input("For whose account would you like to deposit money?: ")
                if name not in accounts:
                    print("No account found with that name.")
                    continue

                try:
                    amount = float(input("Please specify the amount: "))
                    accounts[name].deposit(amount)
                    print("Deposit successful.")
                    print(f"Your account balance is ${accounts[name].balance}")
                except InvalidAmounts:
                    print("Invalid amount. Must be greater than zero.")
                except ValueError:
                    print("You should specify the amount in the correct format.")

            elif choice == 4:
                name = input("From whose account would you like to withdraw money?: ")
                if name not in accounts:
                    print("No account found with that name.")
                    continue

                try:
                    amount = float(input("Please specify the amount: "))
                    accounts[name].withdraw(amount)
                    print("Withdrawal successful.")
                    print(f"Your account balance is ${accounts[name].balance}")
                except InvalidAmounts:
                    print("Invalid amount. Must be greater than zero.")
                except ExceedingWithdraw:
                    print("Overdraft limit exceeded.")
                except ValueError:
                    print("You should specify the amount in the correct format.")

            elif choice == 5:
                owner_name = input("Please enter the account owner's name: ")
                if owner_name in accounts:
                    print(accounts[owner_name])
                else:
                    print("No account found with that name.")

            elif choice == 6:
                name = input("Which account would you like to apply interest to?: ")
                if name not in accounts:
                    print("No account found with that name.")
                    continue
                
                account = accounts[name]
                if isinstance(account, SavingsAccount):
                    account.apply_interest()
                    print("Interest with rate %2 applied successfully.")
                else:
                    print("This account is not eligible for interest (only savings accounts are).")

            elif choice == 7:
                running = False
                print("Exiting the program. Bye... 👋👋")
            
            else:
                print("An invalid input is entered. Please enter only between 1-6.")

        except ValueError:
            print("You need to enter an integer only.")
        

if __name__ == '__main__':
    menu()