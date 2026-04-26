def withdraw(balance):
    amount= float(input("Enter withdraw amount: "))
    if balance < amount:
        print("Insufficient funds")
        return 0
    elif amount<0:
       print("amount can't be negative")
       return 0
    else:
        print(f"withdraw amount is ${withdraw}")
        return withdraw