def ATM():
    PASSWORD = 9999
    balance = 10000
    attempt = 3

    print("\n----------ATM----------\n\n")
    while True:
        if attempt == 0 :
            print("No attempt left")
            break

        user_input = int(input("Enter your password: "))
        if user_input != PASSWORD:
            attempt -= 1
            print(f"Wrong Password\n Remaining attempt:{attempt}")
            continue
        else:
            while True:
                print("\n\n1. deposit money\n2. withdraw money\n3. check balance\n4. exit")

                try:
                    user_choise = int(input("choose option from 1-4: "))
                except ValueError:
                    print("Please choose from 1-4 ")
                    continue
                
                if user_choise == 1:
                    while True:
                        try:
                            amount = float(input("Enter amount to deposite: ₹"))
                        except ValueError:
                            print("Please Enter valid amount")
                            continue
                        balance += amount
                        print(f"₹{amount} is deposited\nUpdated Balance: {balance}")
                        break
                    
                elif user_choise == 2:
                    while True:
                        try:
                            amount = float(input("Enter amount to withdraw: ₹"))
                        except ValueError:
                            print("Please Enter valid amount")
                            continue
                        if balance < amount:
                            print("insuffeciet balance")
                            break
                        balance -= amount
                        print(f"{amount} is withdrawn\nUpdated balance: {balance}")
                        break
                
                elif user_choise == 3:
                    print(F"Current Balance: {balance}")

                else:
                    print("\nThanks to use our atm")
                    return
                



if __name__ == "__main__":
    ATM()
                


                
            