class Bank_Account:
    def __init__(self, account_number, sobstvenik, balance):
        self.account_number = account_number
        self.sobstvenik = sobstvenik
        self.balance = balance

    def depozit(self, suma):
        if suma > 0:
            self.balance += suma
            print(f"{suma} leva are added to the account.")
        else:
            print("Please, enter correct info.")

    def teglene(self, suma):
        if suma > 0:
            if self.balance >= suma:
                self.balance -= suma
                print(f"You have {suma} leva less.")
            else:
                print("Not enough money in your account.")
        else:
            print("Please, enter correct info.")

    def display_balance(self):
        print(f"Your balans is: {self.balance} leva.")

    def print_info(self):
        print(f"Owner: {self.sobstvenik}")
        print(f"Account number: {self.account_number}")
        print(f"Balans: {self.balance} leva")


account1 = Bank_Account("BG6489324", "Galya Ivanova", 700)
account1.print_info()
account1.depozit(300)
account1.teglene(250)
account1.display_balance()
print() 

account2 = Bank_Account("BG8140459", "Katya Genova", 200)
account2.print_info()
account2.depozit(200)
account2.teglene(100)
account2.display_balance()