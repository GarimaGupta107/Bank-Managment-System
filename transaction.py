from utils import generate_transaction_id,get_current_datetime,log
class Transaction:
   def  __init__(self,account_number,transaction_type,amount):
      self.transaction_id=generate_transaction_id()
      self.account_number=account_number
      self.transaction_type=transaction_type
      self.amount=amount
      self.date_time=get_current_datetime()

   def store(self):
      row=f"{self.transaction_id},{self.account_number},{self.transaction_type},{self.amount},{self.date_time}\n"
      with open("transactions.csv","a")as file:
           file.write(row)
           print("Transaction Stored Successfully!")

   def show_transaction(self):
       with open("transactions.csv","r")as file:
           for line in file:
               data=line.strip().split(",")
               print("Transaction Details: ")
               print("-" *30)
               print("TransactionID    :", data[0])
               print("Account Number   :", data[1])
               print("Transaction Type :", data[2])
               print("Amount           :", data[3])
               print("Date-Time        :", data[4])
               print()

   def search_transaction(self):
       transaction_id=input("Enter TransactionID :")
       found=False
       with open("transactions.csv","r")as file:
           for line in file:
               data=line.strip().split(",")
               if transaction_id == str(data[0]):
                   print("Transaction Details: ")
                   print("-"*30)
                   print("TransactionID    :", data[0])
                   print("Account Number   :", data[1])
                   print("Transaction Type :", data[2])
                   print("Amount           :", data[3])
                   print("Date-Time        :", data[4])
                   found=True
                   break
           if found==False:
               print("Transaction Not Found!")
           
   def deposit(self):
       found=False
       updated_list=[]
       account_number=input("Enter Account Number  to Deposit:")
       with open("accounts.csv","r")as file:
           for line in file:
               data=line.strip().split(",")
               if account_number == str(data[0]):
                   found=True
                   amount=int(input("Enter the Amount to Deposit:"))
                   new_balance=amount+int(data[3])
                   updated_row=f"{data[0]},{data[1]},{data[2]},{new_balance}\n"
                   updated_list.append(updated_row)
               else:
                   updated_list.append(line)
       if found:
           with open("accounts.csv","w")as file:
               file.writelines(updated_list)
           transaction_type="Deposit"
           transaction = Transaction(
           account_number,
           transaction_type,
           amount,
           
    )

           transaction.store()
           print("Deposit Successfully!")
           log("DEPOSIT",f"{account_number} | {amount}")
                                                    

       else: 
         print("Account Not Found")
                                 

   def withdraw(self):
       found=False
       updated_list=[]
       withdraw_success=False
       account_number=input("Enter the Account Number Withdraw :")
       with open("accounts.csv","r")as file:
           for line in file:
               data=line.strip().split(",")
               if account_number == str(data[0]):
                   found=True
                   amount=int(input("Enter the amount to Withdraw:"))
                   if amount <= int(data[3]):
                       new_balance=int(data[3])-amount
                   else:
                       print("Not Sufficient Balance!")
                       updated_list.append(line)
                       break
                   updated_row=f"{data[0]},{data[1]},{data[2]},{new_balance}\n"
                   updated_list.append(updated_row)
                   withdraw_success=True
               else:
                   updated_list.append(line)
       if not found:
         print("Account Not Found!")
       elif withdraw_success:
           with open("accounts.csv","w")as file:
               file.writelines(updated_list)
               transaction_type="Withdraw"
               transaction=Transaction(account_number,transaction_type,amount)
               transaction.store()
               print("Withdraw Successfully!")
               log("WITHDRAW",f"{account_number} | {amount}")

   def transfer(self):
       found_sender=False
       found_receiver=False
       updated_list=[]
       sender_account=input("Enter Sender Account Number:")
       receiver_account=input("Enter Receiver Account Number:")

       if sender_account == receiver_account:
           print("Sender and Receiver Cannot be Same")
           return

       transfer_amount=int(input("Enter the Transfer Amount: "))

       with open("accounts.csv","r")as file:
           for line in file:
               data=line.strip().split(",")
               if sender_account == data[0]:
                   found_sender=True
                   if transfer_amount > int(data[3]):
                       print("Insufficient Balance!")
                       return
               if receiver_account == data[0]:
                   found_receiver=True
       if not found_sender:
           print("Sender Not Found!")
           return
       if not found_receiver:
           print("Receiver Not Found!")
           return
       
       with open("accounts.csv","r")as file:
           for line in file:
               data=line.strip().split(",")
               if sender_account == data[0]:
                   new_balance=int(data[3])-transfer_amount
                   new_row=f"{data[0]},{data[1]},{data[2]},{new_balance}\n"
                   updated_list.append(new_row)
               elif receiver_account == data[0]:
                   new_balance=int(data[3])+transfer_amount
                   new_row=f"{data[0]},{data[1]},{data[2]},{new_balance}\n"
                   updated_list.append(new_row)
               else:
                   updated_list.append(line)

       with open("accounts.csv","w")as file:
           file.writelines(updated_list)

           transaction_type="Transfer"
           transaction=Transaction(sender_account,transaction_type,transfer_amount)
           transaction.store()
           transaction_type="Credited"
           transaction=Transaction(receiver_account,transaction_type,transfer_amount)
           transaction.store()
           print("Transfer Successfully!")
           log("TRANSAFER",f"{sender_account} -> {receiver_account} | {transfer_amount}")

   def transaction_history(self):
       account_number=input("Enter Account Number:")
       found=False
       with open("transactions.csv","r")as file:
           for line in file:
               data=line.strip().split(",")
               if account_number == data[1]:
                   found=True
                   print("Transaction Details: ")
                   print("-"*30)
                   print("TransactionID    :", data[0])
                   print("Transaction Type :", data[2])
                   print("Amount           :", data[3])
                   print("Date-Time        5:", data[4])
       if not found:
           print("Account Not Found!")

   def balance(self):
       account_number=input("Enter Account Number:")
       found=False
       with open("accounts.csv","r")as file:
           for line in file:
               data=line.strip().split(",")
               if account_number == data[0]:
                   found=True
                   print("Account Balance:",data[3])
       if not found:
           print("No Transaction History Found!")
       
                   
                