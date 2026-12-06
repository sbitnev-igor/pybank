class Account():
    def __init__(self, name, balance, password):
        self.name = name
        self.balance = balance
        self.password = password

    def update_deposit(self, amountDeposit, password):
        if password != self.password:
            print("Sorry, incorrect password")
            return None
        if amountDeposit < 0:
            print("You cannot deposit a negative amount")
            return None
        self.balance += amountDeposit
        return self.balance

def main():
    print("\n>>>>>>>>>>>>>>>> $ PyBank $ <<<<<<<<<<<<<<<<<<<")

    client1 = Account(name="Oleg", balance=1000, password="12345")
    print("\nClient №1 Name: " + client1.name)
    print("\nClient №1 Balance: " + client1.password)

    amount = int(input("\nInput amount="))
    password = input("\nInput password=")
    new_balance = client1.update_deposit(amountDeposit=amount, password=password)
    if new_balance != None:
        print("\nNew Balance:" + str(new_balance) + "\n")
    
main()