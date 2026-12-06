class Account():
    def __init__(self, name, balance, password):
        self.name = name
        self.balance = balance
        self.password = password

def main():
    print("\n>>>>>>>>>>>>>>>> $ PyBank $ <<<<<<<<<<<<<<<<<<<")
    client1 = Account(name="Oleg", balance=1000, password="12345")
    print("\nClient №1 Name: " + client1.name)
    print("\nClient №1 Balance: " + client1.password + "\n")

main()