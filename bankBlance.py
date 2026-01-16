def deposit(balance, amount):
    balance += amount
    return balance

def withdraw(balance, amount):
    if balance < amount:
        print("insifficient amount : ")
        return balance
    else:
        balance -= amount
        return balance
    
def check_balance(balance):
    print(balance)
    return balance

balance = 1000

balance = deposit(balance, 500)
balance = withdraw(balance, 300)
check_balance(balance)