def deposit(balance):
    deposit_amount= float(input("Enter deposit amount: "))
    if deposit_amount<0:
        print("please enter a positive amount")
        return 0
    else:
        return deposit_amount