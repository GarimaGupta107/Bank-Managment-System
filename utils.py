from datetime import date, datetime
import re

def get_current_datetime():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def generate_transaction_id():
    last_id = 0

    try:
        with open("transactions.csv", "r") as file:
            for line in file:
                if line.strip() == "":
                    continue

                data = line.strip().split(",")
                last_id = int(data[0][3:])   # TXN000001 → 1

    except FileNotFoundError:
        pass

    return f"TXN{last_id + 1:06d}"
         
def generate_customer_id():
    last_id = 0

    try:
        with open("customers.csv", "r") as file:
            for line in file:
                if line.strip() == "":
                    continue

                data = line.strip().split(",")
                last_id = int(data[0][3:])

    except FileNotFoundError:
        pass

    return f"CUS{last_id + 1:04d}"

def generate_account_number():
    last_no = 100000000

    try:
        with open("accounts.csv", "r") as file:
            for line in file:
                if line.strip() == "":
                    continue

                data = line.strip().split(",")
                last_no = int(data[0][3:])   # ACC100000001 → 100000001

    except FileNotFoundError:
        pass

    return f"ACC{last_no + 1}"

def is_valid_age(age):
    try:
        age = int(age)
        return 18 <= age <= 120
    except ValueError:
        return False
    
def is_valid_phone(phone):
    phone = str(phone)

    if len(phone) != 10:
        return False

    if not phone.isdigit():
        return False

    return True

def is_valid_email(email):
    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
    return re.match(pattern, email) is not None

def is_valid_account_type(account_type):
    account_type = account_type.strip().lower()

    if account_type in ["saving", "current"]:
        return True

    return False

def log(event,detail):
   with open("bank.log","a")as file:
      date_time=get_current_datetime()
      file.write(f"{date_time}| {event}| {detail}\n")




