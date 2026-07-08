from customer import Customer
from account import Account
from transaction import Transaction
from reports.report import Report


class Bank:
   def __init__(self):
      pass

   def create_customer(self,name,age,phone,email,address):
      customer=Customer(name,age,phone,email,address)
      customer.store()
   def show_customers(self):
        customer = Customer("", 0, "", "", "")
        customer.show_data()
   def search_customer(self):
        customer = Customer("", 0, "", "", "")
        customer.customer_exist()
   def update_customer(self):
        customer = Customer("", 0, "", "", "")
        customer.update_customer()
   def delete_customer(self):
        customer = Customer("", 0, "", "", "")
        customer.delete_customer()

   def create_account(self, customer_id, account_type, balance):
        account = Account(customer_id, account_type, balance)
        account.store()
   def show_accounts(self):
        account = Account("", "", 0)
        account.show()
   def update_account(self):
        account = Account("", "", 0)
        account.update_account()
   def delete_account(self):
        account = Account("", "", 0)
        account.delete_account()

   def show_transactions(self):
        transaction = Transaction("", "", 0)
        transaction.show_transaction()
   def search_transaction(self):
        transaction = Transaction("", "", 0)
        transaction.search_transaction()  
   def deposit(self):
        transaction = Transaction("", "", 0)
        transaction.deposit()
   def withdraw(self):
        transaction = Transaction("", "", 0)
        transaction.withdraw()  
   def transfer(self):
        transaction = Transaction("", "", 0)
        transaction.transfer()
   def transaction_history(self):
        transaction = Transaction("", "", 0)
        transaction.transaction_history()
   def balance(self):
        transaction = Transaction("", "", 0)
        transaction.balance()

   def show_total_customers(self):
        report=Report()
        report.total_customers()

   def show_total_accounts(self):
        report=Report()
        report.total_accounts()

   def show_total_bank_balance(self):
        report=Report()
        report.total_bank_balance()

   def show_highest_balance_account(self):
        report=Report()
        report.highest_balance_account()

   def show_lowest_balance_account(self):
        report=Report()
        report.lowest_balance_account()

   def show_total_deposit(self):
        report=Report()
        report.total_deposits()

   def show_total_withdraw(self):
        report=Report()
        report.total_withdrawals()

   def show_total_transfer(self):
        report=Report()
        report.total_transfers()

   def show_daily_report(self):
        report=Report()
        report.daily_report()
 
   def show_monthly_report(self):
        report=Report()
        report.monthly_report()

   def show_account_statement(self):
        report=Report()
        report.account_statement()