class Report:

   def total_customers(self):
      count=0
      with open("customers.csv","r")as file:
         for line in file:
            if line.strip():
               count+=1
      print("\n========== REPORT ==========")
      print("Total Customers :", count)

   def total_accounts(self):
      count = 0
      with open("accounts.csv", "r") as file:
         for line in file:
             if line.strip():
                count += 1
      print("\n========== REPORT ==========")
      print("Total Accounts :", count)

   def total_bank_balance(self):
        total = 0

        with open("accounts.csv", "r") as file:
            for line in file:
                data = line.strip().split(",")
                total += int(data[3])

        print("\n========== REPORT ==========")
        print("Total Bank Balance : ₹", total)

   def highest_balance_account(self):
        highest = None

        with open("accounts.csv", "r") as file:
            for line in file:
                data = line.strip().split(",")

                if highest is None or int(data[3]) > int(highest[3]):
                    highest = data
        if highest:
            print("\n========== HIGHEST BALANCE ACCOUNT ==========")
            print("Account Number :", highest[0])
            print("Customer ID    :", highest[1])
            print("Account Type   :", highest[2])
            print("Balance        :", highest[3])

   def lowest_balance_account(self):
        lowest = None

        with open("accounts.csv", "r") as file:
            for line in file:
                data = line.strip().split(",")

                if lowest is None or int(data[3]) < int(lowest[3]):
                    lowest = data
        if lowest:
            print("\n========== LOWEST BALANCE ACCOUNT ==========")
            print("Account Number :", lowest[0])
            print("Customer ID    :", lowest[1])
            print("Account Type   :", lowest[2])
            print("Balance        :", lowest[3])

   def total_deposits(self):
        total = 0

        with open("transactions.csv", "r") as file:
            for line in file:
                data = line.strip().split(",")

                if data[2] == "Deposit":
                    total += int(data[3])

        print("\nTotal Deposits : ₹", total)

   def total_withdrawals(self):
        total = 0

        with open("transactions.csv", "r") as file:
            for line in file:
                data = line.strip().split(",")

                if data[2] == "Withdraw":
                    total += int(data[3])

        print("\nTotal Withdrawals : ₹", total)

   def total_transfers(self):
        total = 0

        with open("transactions.csv", "r") as file:
            for line in file:
                data = line.strip().split(",")

                if data[2] == "Transfer":
                    total += int(data[3])

        print("\nTotal Transfers : ₹", total)

   def daily_report(self):
        date = input("Enter Date (YYYY-MM-DD): ")

        found = False

        with open("transactions.csv", "r") as file:
            for line in file:
                data = line.strip().split(",")

                if data[4].startswith(date):
                    found = True
                    print("-" * 40)
                    print("Transaction ID :", data[0])
                    print("Account Number :", data[1])
                    print("Type           :", data[2])
                    print("Amount         :", data[3])
                    print("Date & Time    :", data[4])

        if not found:
            print("No Transactions Found!")

   def monthly_report(self):
        month = input("Enter Month (MM): ")
        year = input("Enter Year (YYYY): ")

        found = False

        with open("transactions.csv", "r") as file:
            for line in file:
                data = line.strip().split(",")

                if data[4][:4] == year and data[4][5:7] == month:
                    found = True
                    print("-" * 40)
                    print("Transaction ID :", data[0])
                    print("Account Number :", data[1])
                    print("Type           :", data[2])
                    print("Amount         :", data[3])
                    print("Date & Time    :", data[4])

        if not found:
            print("No Transactions Found!")

   def account_statement(self):
        account_number = input("Enter Account Number: ")

        found = False

        with open("transactions.csv", "r") as file:
            for line in file:
                data = line.strip().split(",")

                if data[1] == account_number:
                    found = True
                    print("-" * 40)
                    print("Transaction ID :", data[0])
                    print("Type           :", data[2])
                    print("Amount         :", data[3])
                    print("Date & Time    :", data[4])

        if not found:
            print("No Transactions Found!")