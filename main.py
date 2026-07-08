from bank import Bank
from utils import is_valid_age,is_valid_email,is_valid_phone,is_valid_account_type

bank=Bank()
while True:
     print("\n========== BANK MANAGEMENT SYSTEM ==========")
     print("1. Customer Management")
     print("2. Account Management")
     print("3. Transaction Management")
     print("4. Report")
     print("5. Exit")


       
     User_input=int(input("Enter your Choice: "))

     if User_input == 1:
        while True:
            print("\n========== CUSTOMER MANAGEMENT ==========")
            print("1. Create Customer")
            print("2. Show Customers")
            print("3. Search Customer")
            print("4. Update Customer")
            print("5. Delete Customer")
            print("6. Back to Main Menu")

            choice=int(input("Enter your Choice:"))

            if choice == 1:
               name=input("Enter Name :")
               age=input("Enter Age :")
               while not is_valid_age(age):
                     print("Invalid Age! Age must be between 18 and 120.")
                     age = input("Enter Age: ")
               age = int(age)
               phone=input("Phone :")
               while not is_valid_phone(phone):
                     print("Invalid Phone Number!")
                     phone = input("Enter Phone Number: ")
               email=input("Enter Email :")
               while not is_valid_email(email):
                     print("Invalid Email Address!")
                     email = input("Enter Email: ")
               address=input("Enter Address :")
               bank.create_customer(name,age,phone,email,address)

            elif choice == 2:
               bank.show_customers()

            elif choice == 3:
               bank.search_customer()

            elif choice == 4:
               bank.update_customer()

            elif choice == 5:
               bank.delete_customer()

            elif choice == 6:
               break
            else:
               print("Invalid Choice")
               

     elif User_input == 2:
        while True:
            print("\n========== ACCOUNT MANAGEMENT ==========")
            print("1. Create Account")
            print("2. Show Accounts")
            print("3. Update Account")
            print("4. Delete Account")
            print("5.Back to Main Menu")

            choice=int(input("Enter your Choice: "))

            if choice == 1:
                id=input("Enter Customer ID: ")
                type=input("Enter Account Type: ")
                while not is_valid_account_type(type):
                    print("Invalid Account Type")
                    type=input("Enter Account Type")
                balance=int(input("Enter Balance: "))
                bank.create_account(id,type,balance)
            
            elif choice == 2:
                bank.show_accounts()
            
            elif choice == 3:
                bank.update_account()

            elif choice == 4:
                bank.delete_account()
            elif choice == 5:
                break
            else:
                print("Invalid Choice")


     elif User_input == 3:
        while True:
          print("\n========== TRANSACTION MANAGEMENT ==========")
          print("1. Show Transactions")
          print("2. Search Transaction")
          print("3. Deposit")
          print("4. Withdraw")
          print("5. Transfer")
          print("6. Transaction History")
          print("7. Balance")
          print("8. Exit")

          choice = int(input("Enter Your Choice: "))
          if choice == 1:
              bank.show_transactions()

          elif choice == 2:
              bank.search_transaction()

          elif choice == 3:
              bank.deposit()

          elif choice == 4:
              bank.withdraw()
         
          elif choice == 5:
              bank.transfer()

          elif choice == 6:
              bank.transaction_history()

          elif choice == 7:
              bank.balance()

          elif choice == 8:
              break
          
          else:
              print("Invalid Choice")



     elif User_input == 4:
         while True:
             print("\n========== REPORT ==========")
             print("1. Total Customers")
             print("2. Total Accounts")
             print("3. Total Bank Balance")
             print("4. Highest Bank Balance")
             print("5. Lowest Bank Balance")
             print("6. Total Deposits")
             print("7. Total Withdrawls")
             print("8. Total Transfer")
             print("9. Daily Report")
             print("10. Monthly Report")
             print("11. Account Statement")
             print("12. Back to Main Menu")

             choice=int(input("Enter Your Choice: "))

             if choice == 1:
                 bank.show_total_customers()

             elif choice == 2:
                 bank.show_total_accounts()

             elif choice == 3:
                 bank.show_total_bank_balance()

             elif choice == 4:
                 bank.show_highest_balance_account()

             elif choice == 5:
                 bank.show_lowest_balance_account()

             elif choice == 6:
                 bank.show_total_deposit()

             elif choice == 7:
                 bank.show_total_withdraw

             elif choice == 8:
                 bank.show_total_transfer()

             elif choice == 9:
                 bank.show_daily_report()

             elif choice == 10:
                 bank.show_monthly_report()

             elif choice == 11:
                 bank.show_account_statement()
               
             elif choice == 12:
                 break
             
             else:
                 print("Invalid Choice")

     elif User_input == 5:
         print("Thankyou for Visiting the Bank Management System!")


     else:
         print("Invalid Input!")
