from utils import generate_account_number,log
class Account:
   def __init__(self,customer_id,account_type,balance):
      self.account_number=generate_account_number()
      self.customer_id=customer_id
      self.account_type=account_type
      self.balance=balance

   def customer_exists(self):
      with open("customers.csv","r")as file:
         for line in file:
            data=line.strip().split(",")
            if data[0]==str(self.customer_id):
               return True
      return False
   
   def store(self):
      if self.customer_exists():
           row=f"{self.account_number},{self.customer_id},{self.account_type},{self.balance}\n"
           with open("accounts.csv","a")as file:
                file.write(row)
           print("Account Created Successfully!")
           print("Account Number:", self.account_number)
           log("ACCOUNT CREATED" ,self.account_number)

      else:
         print("Customer doesnot exist. Create the Customer First!")
   
   def show(self):
      with open("accounts.csv","r")as file:
         for line in file:
            data=line.strip().split(",")
            print("Account Details: ")
            print("-" *30)
            print("Account Number :", data[0])
            print("CustomerID     :", data[1])
            print("Account Type   :", data[2])
            print("Balance        :", data[3])
            print()

   def update_account(self):
      account_number=input("Enter Account Number to Update: ")
      updated_list=[]
      found=False
      with open("accounts.csv","r")as file:
         for line in file:
            data=line.strip().split(",")
            if data[0]==account_number:
               print("Enter Account details:")
               print("-" *30)
               account_type=input("Type: ")
               balance=input("Balance: ")
               row=f"{data[0]},{data[1]},{account_type},{balance}\n"
               updated_list.append(row)
               found=True
            else:
               updated_list.append(line)
      if found:
         with open("accounts.csv","w")as file:
            file.writelines(updated_list)
            print("Account Updated Successfully!")
            log("ACCOUNT UPDATED",account_number)
      else:
         print("Account Not Found!")
   
   def delete_account(self):
      account_number=input("Enter Account Number to Delete: ")
      updated_list=[]
      found=False
      with open("accounts.csv","r")as file:
         for line in file:
            data=line.strip().split(",")
            if data[0]==account_number:
               found=True
               pass
            else:
               updated_list.append(line)
      if found:
         with open("accounts.csv","w")as file:
            file.writelines(updated_list)
            print("Account Deleted Successfully!")
            log("ACCOUNT DELETED",account_number)
      else:
         print("Account Not Found!")
         