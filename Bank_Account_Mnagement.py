print("\t\tWelcome to ABC Bank\n\n")

while True:
    havAcc = input("Do you already have an account? (Yes/No): ").strip().lower()

    # Read data from files
    try:
        with open("C:/Project/account.txt", "r") as file1:
            account_data = file1.read().strip().split("\n")
        with open("C:/Project/balance.txt", "r") as file2:
            balance_data = file2.read().strip().split("\n")

        # Convert balances to integers
        balance_integer = [int(i) if i.isdigit() else 0 for i in balance_data]

        # Create account dictionary
        dict1 = dict(zip(account_data, balance_integer))
    except FileNotFoundError:
        dict1 = {}  # Initialize empty if files don't exist

    if havAcc == "yes":
        AccNo = input("Enter your Account Number: ").strip()

        if AccNo in dict1:
            print("Account found!")

            while True:
                dec = input("\n1. Check Balance\n2. Deposit\n3. Withdraw\n4. Exit\nEnter 1, 2, 3, or 4: ").strip()

                if not dec.isdigit() or int(dec) not in [1, 2, 3, 4]:
                    print("Invalid input. Please enter a number between 1 and 4.")
                    continue

                dec = int(dec)

                if dec == 1:
                    print("Your Balance is", dict1[AccNo])

                elif dec == 2:
                    amt = input("Enter Amount to Deposit: ").strip()
                    if not amt.isdigit() or int(amt) <= 0:
                        print("Deposit amount must be a positive number.")
                        continue
                    amt = int(amt)
                    dict1[AccNo] += amt
                    print(f"Successfully deposited {amt}. Updated Balance: {dict1[AccNo]}.")

                elif dec == 3:
                    amt = input("Enter Amount to Withdraw: ").strip()
                    if not amt.isdigit() or int(amt) <= 0:
                        print("Withdrawal amount must be a positive number.")
                        continue
                    amt = int(amt)
                    if dict1[AccNo] >= amt:
                        dict1[AccNo] -= amt
                        print(f"Successfully withdrew {amt}. Updated Balance: {dict1[AccNo]}.")
                    else:
                        print("Not Enough Balance!")

                elif dec == 4:
                    print("Exiting... Thank you for using ABC Bank.")
                    break

                # Update the balance file after each transaction
                with open("C:/Project/balance.txt", "w") as file2:
                    for item in dict1.values():
                        file2.write(str(item) + "\n")

        else:
            print("Account not found.")

    else:
        print("Please sign up to create an account.")

        while True:
            AccNo = input("Enter a new Account Number to sign up: ").strip()
            if AccNo in dict1:
                print("This account number already exists. Please choose a different number.")
            else:
                dict1[AccNo] = 0
                print("Account Created Successfully with an initial balance of 0.")
                break

        # Save the new account immediately
        with open("C:/Project/account.txt", "w") as file1:
            for item in dict1.keys():
                file1.write(item + "\n")
        with open("C:/Project/balance.txt", "w") as file2:
            for item in dict1.values():
                file2.write(str(item) + "\n")

    continue_choice = input("\nDo you want to perform another operation? (Yes/No): ").strip().lower()
    if continue_choice != "yes":
        print("Thank you for using ABC Bank. Goodbye!")
        break
