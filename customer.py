from utils import generate_customer_id
from utils import log
class Customer:
   def __init__(self,name,age,phone,email,address):
      self.customerid = generate_customer_id()
      self.name=name
      self.age=age
      self.phone=phone
      self.email=email
      self.address=address

   def store(self):
      row=f"{self.customerid},{self.name},{self.age},{self.phone},{self.email},{self.address}\n"
      with open("customers.csv","a")as file:
         file.write(row)
      log("CUSTOMER CREATED",f"{self.customerid} | {self.name}")

   def show_data(self):
      with open("customers.csv","r")as file:
         for line in file:
             data=line.strip().split(",")

             print("Customer Details")
             print("-" * 30)
             print("CustomerID  :", data[0])
             print("Name        :", data[1])
             print("Age         :", data[2])
             print("Phone       :", data[3])
             print("Email       :", data[4])
             print("Address     :", data[5])
             print()

   def customer_exist(self):
      id=input("Enter CustomerID:")
      found=False
      with open("customers.csv","r")as file:
         for line in file:
            data=line.strip().split(",") 
            if id == data[0]:
               print("Customer Details:")
               print("-" * 30)
               print("CustomerID :", data[0])
               print("Name       :", data[1])
               print("Age        :", data[2])
               print("Phone      :", data[3])
               print("Email      :", data[4])
               print("Address    :", data[5])
               found=True
               break
      if found == False:
         print("Customer Not Found!")  

   def update_customer(self):
      updated_list=[]
      customer_id=input("Enter CustomerID to Update: ")
      found=False
      with open("customers.csv","r")as file:
         for line in file:
            data=line.strip().split(",")
            if data[0]==customer_id:
               name=input("Name: ")
               age=int(input("Age: "))
               phone=int(input("Phone: "))
               email=input("Email: ")
               address=input("Address: ")
               new_line=f"{customer_id},{name},{age},{phone},{email},{address}\n"
               updated_list.append(new_line)
               found=True
            else:
               updated_list.append(line)
      if found:
         with open("customers.csv","w")as file:
            file.writelines(updated_list)
            print("Customer Updated Successfully!")
            log("CUSTOMER UPDATED",customer_id)
      else:
         print("Customer Not Found! ")

   def delete_customer(self):
      customer_id=input("Enter CustomerID to Delete: ")
      updated_list=[]
      found=False
      with open("customers.csv","r")as file:
         for line in file:
            data=line.strip().split(",")
            if data[0]==customer_id:
               found=True
               pass
            else:
               updated_list.append(line)
               
      if found:
         with open("customers.csv","w")as file:
            file.writelines(updated_list)
            print("Deleted Successfully!")
            log("CUSTOMER DELETED",customer_id)
      else:
         print("Customer Not Found!")             
