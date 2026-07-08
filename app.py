import streamlit as st
import csv
from utils import generate_customer_id,is_valid_age,is_valid_phone,is_valid_email,generate_account_number,is_valid_account_type,generate_transaction_id,get_current_datetime,log
import pandas as pd


st.set_page_config(
    page_title="Bank Management System",
    page_icon="🏦",
    layout="wide"
)

# Sidebar
st.sidebar.title("🏦 Bank Menu")

menu = st.sidebar.selectbox(
    "Select Module",
    [
        "Home",
        "Customer",
        "Account",
        "Transaction",
        "Reports"
    ]
)

# Home Page
if menu == "Home":
    st.title("🏦 Bank Management System")

    st.markdown("---")

    st.header("Welcome")

    st.write("""
    This Bank Management System allows you to:

    - 👤 Manage Customers
    - 💳 Manage Accounts
    - 💰 Perform Transactions
    - 📊 Generate Reports

    Select a module from the sidebar to continue.
    """)

    st.success("System Ready")





elif menu == "Customer":
    st.title("👤 Customer Management")

    operation = st.selectbox(
        "Select Operation",
        [
            "Create Customer",
            "Show Customers",
            "Search Customer",
            "Update Customer",
            "Delete Customer"
        ]
    )

    if operation == "Create Customer":

      name = st.text_input("Name")
 
      age = st.number_input(
            "Age",
            min_value=18,
            max_value=100,
            step=1
        )

      phone = st.text_input("Phone Number")

      email = st.text_input("Email")

      address = st.text_area("Address")

      if st.button("Create Customer"):

         if not name:
            st.error("Please enter Name.")

         elif not is_valid_age(age):
            st.error("Invalid Age.")

         elif not is_valid_phone(phone):
            st.error("Invalid Phone Number.")

         elif not is_valid_email(email):
            st.error("Invalid Email.")
 
         elif not address:
            st.error("Please enter Address.")

         else:
            customer_id=generate_customer_id()
            with open("customers.csv", "a", newline="") as file:
                 writer = csv.writer(file)
                 writer.writerow([customer_id, name,age,phone,email,address])
            st.success("Customer Created Successfully!") 
            log("CUSTOMER CREATED",f"{customer_id} | {name}")

    if operation == "Show Customers":

      try:
        df = pd.read_csv("customers.csv",header=None,names=[ "CustomerID","Name","Age","Phone","Email","Address"])

        if df.empty:
            st.warning("No Customers Found!")
        else:
            st.subheader("📋 Customer List")

            st.dataframe(df, use_container_width=True)
            

      except FileNotFoundError:
        st.error("customers.csv file not found!")

    if operation == "Search Customer":

       customer_id = st.text_input("Enter Customer ID")

       if st.button("Search"):

          df = pd.read_csv(
            "customers.csv",
            header=None,
            names=[
                "CustomerID",
                "Name",
                "Age",
                "Phone",
                "Email",
                "Address"
            ]
          )

          result = df[df["CustomerID"] == customer_id]

          if result.empty:
            st.error("Customer Not Found!")

          else:
            st.success("Customer Found!")
            st.dataframe(result, use_container_width=True)

    if operation == "Update Customer":

       customer_id = st.text_input("Enter Customer ID")

       name = st.text_input("Name")

       age = st.number_input(
        "Age",
        min_value=18,
        max_value=100
      )

       phone = st.text_input("Phone Number")

       email = st.text_input("Email")

       address = st.text_area("Address")

       if st.button("Update Customer"):

          df = pd.read_csv(
            "customers.csv",
            header=None,
            names=[
                "CustomerID",
                "Name",
                "Age",
                "Phone",
                "Email",
                "Address"
            ]
          )

          if customer_id in df["CustomerID"].values:

            df.loc[df["CustomerID"] == customer_id, "Name"] = name
            df.loc[df["CustomerID"] == customer_id, "Age"] = age
            df.loc[df["CustomerID"] == customer_id, "Phone"] = phone
            df.loc[df["CustomerID"] == customer_id, "Email"] = email
            df.loc[df["CustomerID"] == customer_id, "Address"] = address

            df.to_csv(
                "customers.csv",
                index=False,
                header=False
            )

            st.success("Customer Updated Successfully!")
            log("CUSTOMER UPDATED",f"{customer_id}")

          else:

            st.error("Customer Not Found!")

    if operation == "Delete Customer":

       customer_id = st.text_input("Enter Customer ID")

       if st.button("Delete Customer"):

          df = pd.read_csv(
            "customers.csv",
            header=None,
            names=[
                "CustomerID",
                "Name",
                "Age",
                "Phone",
                "Email",
                "Address"
            ]
           )

          if customer_id in df["CustomerID"].values:

            df = df[df["CustomerID"] != customer_id]

            df.to_csv(
                "customers.csv",
                index=False,
                header=False
            )

            st.success("Customer Deleted Successfully!")
            log("CUSTOMER DELETED",f"{customer_id}"
)

          else:

            st.error("Customer Not Found!")




elif menu == "Account":
   st.title("💳 Account Management")

   operation = st.selectbox(
    "Select Operation",
    [
        "Create Account",
        "Show Accounts",
        "Update Account",
        "Delete Account"
    ]
)
   if operation == "Create Account":

      customer_id = st.text_input("Enter Customer ID")
      account_type = st.selectbox(
    "Account Type",
    ["Savings", "Current"]
)
      balance = st.number_input(
    "Balance",
    min_value=0.0,
    step=100.0
)

      if st.button("Create Account"):
         df = pd.read_csv( "customers.csv",
                            header=None,names=[
                            "CustomerID","Name","Age","Phone","Email","Address"])

         if customer_id in df["CustomerID"].values:
               account_number=generate_account_number()
               row=f"{account_number},{customer_id},{account_type},{balance}\n"
               with open("accounts.csv","a")as file:
                    file.write(row)
                    st.success("Account Created Successfully!") 
                    log("ACCOUNT CREATED",f"{account_number}")
         else:
            st.error("Customer Not Found")

   if operation == "Show Accounts":

    try:
        df = pd.read_csv(
            "accounts.csv",
            header=None,
            names=["AccountNumber", "CustomerID", "AccountType", "Balance"]
        )

        if df.empty:
            st.warning("No Accounts Found!")

        else:
            st.subheader("Account List")
            st.dataframe(df, use_container_width=True)

    except FileNotFoundError:
        st.error("accounts.csv not found!")

   if operation == "Search Account":

    account_number = st.text_input("Enter Account Number")

    if st.button("Search"):

        df = pd.read_csv(
            "accounts.csv",
            header=None,
            names=["AccountNumber", "CustomerID", "AccountType", "Balance"]
        )

        result = df[df["AccountNumber"] == account_number]

        if result.empty:
            st.error("Account Not Found!")

        else:
            st.success("Account Found!")
            st.dataframe(result, use_container_width=True)

   if operation == "Update Account":

       account_number = st.text_input("Enter Account Number")

       account_type = st.selectbox(
        "Account Type",
        ["Savings", "Current"]
    )

       balance = st.number_input(
        "Balance",
        min_value=0.0,
        step=100.0
    )

       if st.button("Update"):

           df = pd.read_csv(
            "accounts.csv",
            header=None,
            names=["AccountNumber", "CustomerID", "AccountType", "Balance"])

           if account_number in df["AccountNumber"].values:

            df.loc[df["AccountNumber"] == account_number, "AccountType"] = account_type
            df.loc[df["AccountNumber"] == account_number, "Balance"] = balance

            df.to_csv("accounts.csv", index=False, header=False)

            st.success("Account Updated Successfully!")
            log( "ACCOUNT UPDATED",f"{account_number}")

           else:
            st.error("Account Not Found!")


   if operation == "Delete Account":

        account_number = st.text_input("Enter Account Number")

        if st.button("Delete"):

           df = pd.read_csv(
            "accounts.csv",
            header=None,
            names=["AccountNumber", "CustomerID", "AccountType", "Balance"])

           if account_number in df["AccountNumber"].values:

              df = df[df["AccountNumber"] != account_number]

              df.to_csv("accounts.csv", index=False, header=False)

              st.success("Account Deleted Successfully!")
              log("ACCOUNT DELETED", f"{account_number}")

           else:
            st.error("Account Not Found!")



elif menu == "Transaction":
   
   operation = st.selectbox(
    "Select Operation",
    [
        "Deposit",
        "Withdraw",
        "Transfer",
        "Transaction History",
        "Check Balance"])
   
   if operation == "Deposit":

       account_number = st.text_input("Enter Account Number")

       amount = st.number_input(
        "Enter Deposit Amount",
        min_value=1.0,
        step=100.0)

       if st.button("Deposit"):

          df = pd.read_csv(
            "accounts.csv",
            header=None,
            names=["AccountNumber","CustomerID","AccountType","Balance"])

          if account_number in df["AccountNumber"].values:

             df.loc[df["AccountNumber"] == account_number,"Balance"] += amount

             df.to_csv("accounts.csv",index=False,header=False)

             transaction_id = generate_transaction_id()
             date = get_current_datetime()

             row = f"{transaction_id},{account_number},Deposit,{amount},{date}\n"

             with open("transactions.csv","a") as file:
                file.write(row)

             st.success("Amount Deposited Successfully!")
             log("DEPOSIT",f"{account_number} | {amount}")

          else:
            st.error("Account Not Found!")

   if operation == "Withdraw":

       account_number = st.text_input("Enter Account Number")

       amount = st.number_input(
        "Enter Withdraw Amount",
        min_value=1.0,
        step=100.0)

       if st.button("Withdraw"):

          df = pd.read_csv(
            "accounts.csv",
            header=None,
            names=["AccountNumber","CustomerID","AccountType","Balance"] )

          if account_number in df["AccountNumber"].values:

             balance = df.loc[
                df["AccountNumber"] == account_number,
                "Balance"].values[0]

             if balance >= amount:

                df.loc[df["AccountNumber"] == account_number,"Balance"] -= amount

                df.to_csv("accounts.csv",index=False,header=False)

                transaction_id = generate_transaction_id()

                date = get_current_datetime()

                row = f"{transaction_id},{account_number},Withdraw,{amount},{date}\n"

                with open("transactions.csv","a") as file:
                    file.write(row)

                st.success("Withdrawal Successful!")
                log("WITHDRAW",f"{account_number} | {amount}")

             else:

                st.error("Insufficient Balance!")

          else:

            st.error("Account Not Found!")

   if operation == "Transfer":

       sender = st.text_input("Sender Account Number")

       receiver = st.text_input("Receiver Account Number")

       amount = st.number_input(
        "Transfer Amount",
        min_value=1.0,
        step=100.0)

       if st.button("Transfer"):

           if sender == receiver:
               st.error("Sender and Receiver cannot be the same.")
           else:

                df = pd.read_csv("accounts.csv",header=None,names=["AccountNumber","CustomerID","AccountType","Balance"] )

                if sender not in df["AccountNumber"].values:
                    st.error("Sender Account Not Found!")

                elif receiver not in df["AccountNumber"].values:
                     st.error("Receiver Account Not Found!")

                else:

                     sender_balance = df.loc[df["AccountNumber"] == sender,"Balance"].values[0]

                     if sender_balance < amount:
                        st.error("Insufficient Balance!")

                     else:

                        df.loc[df["AccountNumber"] == sender,"Balance"] -= amount

                        df.loc[df["AccountNumber"] == receiver,"Balance"] += amount

                        df.to_csv( "accounts.csv",index=False,header=False)

                        transaction_id = generate_transaction_id()

                        today = get_current_datetime()

                        row = f"{transaction_id},{sender},Transfer,{amount},{today}\n"

                        with open("transactions.csv","a") as file:
                             file.write(row)

                        transaction_id = generate_transaction_id()

                        row = f"{transaction_id},{receiver},Credited,{amount},{today}\n"

                        with open("transactions.csv","a") as file:
                             file.write(row)

                        st.success("Transfer Successful!")
                        log("TRANSFER",f"{sender} -> {receiver} | {amount}")

   if operation == "Transaction History":

       account_number = st.text_input("Enter Account Number")

       if st.button("Show History"):

          try:

             df = pd.read_csv("transactions.csv",header=None,names=[ "TransactionID","AccountNumber","TransactionType","Amount","Date"])

             result = df[df["AccountNumber"] == account_number]

             if result.empty:
                st.warning("No Transactions Found!")

             else:
                st.subheader("Transaction History")
                st.dataframe(result, use_container_width=True)

          except FileNotFoundError:
            st.error("transactions.csv not found!")

   if operation == "Check Balance":

       account_number = st.text_input("Enter Account Number")

       if st.button("Check Balance"):

          df = pd.read_csv( "accounts.csv", header=None,names=[ "AccountNumber","CustomerID","AccountType","Balance"])

          result = df[df["AccountNumber"] == account_number]

          if result.empty:

            st.error("Account Not Found!")

          else:

            balance = result.iloc[0]["Balance"]

            st.success(f"Current Balance : ₹ {balance}")


elif menu == "Reports":

    st.title("📊 Reports")

    operation = st.selectbox(
        "Select Report",
        [
            "Total Customers",
            "Total Accounts",
            "Total Transactions",
            "Total Bank Balance",
            "Highest Balance",
            "Lowest Balance"
        ]
    )

    if operation == "Total Customers":

       df = pd.read_csv("customers.csv", header=None)

       st.metric("Total Customers", len(df))

    if operation == "Total Accounts":

       df = pd.read_csv("accounts.csv", header=None)

       st.metric("Total Accounts", len(df))

    if operation == "Total Transactions":

       df = pd.read_csv("transactions.csv", header=None)

       st.metric("Total Transactions", len(df))

    if operation == "Total Bank Balance":

       df = pd.read_csv("accounts.csv",header=None,names=[ "AccountNumber", "CustomerID", "AccountType","Balance" ])

       total = df["Balance"].sum()

       st.metric("Total Balance", f"₹ {total}")

    if operation == "Highest Balance":

       df = pd.read_csv("accounts.csv",header=None,names=[ "AccountNumber", "CustomerID", "AccountType", "Balance"] )

       highest = df.loc[df["Balance"].idxmax()]

       st.subheader("Highest Balance Account")

       st.dataframe(highest.to_frame().T)

    if operation == "Lowest Balance":

       df = pd.read_csv(
        "accounts.csv",
        header=None,
        names=[
            "AccountNumber",
            "CustomerID",
            "AccountType",
            "Balance"
        ]
    )

       lowest = df.loc[df["Balance"].idxmin()]

       st.subheader("Lowest Balance Account")

       st.dataframe(lowest.to_frame().T)

    



