#  Bank Management System

## Project Overview

The **Bank Management System** is a Python-based console application developed to automate basic banking operations. It allows users to manage customers, accounts, and transactions efficiently using CSV files for data storage. The project follows an object-oriented approach and is organized into multiple modules for better maintainability and readability.

---

## Features

### Customer Management

* Create Customer
* View All Customers
* Search Customer
* Update Customer Details
* Delete Customer

### Account Management

* Create Bank Account
* View All Accounts
* Update Account Details
* Delete Account

### Transaction Management

* Deposit Money
* Withdraw Money
* Transfer Money
* Check Account Balance
* View Transaction History
* Search Transaction

### Reports

* Total Customers
* Total Accounts
* Total Bank Balance
* Highest Balance Account
* Lowest Balance Account
* Total Deposits
* Total Withdrawals
* Total Transfers
* Daily Transaction Report
* Monthly Transaction Report
* Account Statement

### Validation

* Age Validation
* Email Validation
* Phone Number Validation
* Account Type Validation

### Logging

* Customer Creation
* Account Creation
* Deposits
* Withdrawals
* Transfers
* Updates and Deletions

---

## Technologies Used

* Python 3
* Object-Oriented Programming (OOP)
* File Handling
* CSV Files
* Functions
* Modules
* Date & Time Module

---

##  Project Structure

```text
BankManagementSystem/
│
├── main.py
├── bank.py
├── customer.py
├── account.py
├── transaction.py
├── reports.py
├── utils.py
│
├── customers.csv
├── accounts.csv
├── transactions.csv
│
├── logs/
│   └── bank.log
│
└── README.md
```

---

## Description of Files

### main.py

Displays menus and controls the complete application.

### bank.py

Acts as the controller that connects all modules.

### customer.py

Contains all customer-related operations.

### account.py

Contains all account-related operations.

### transaction.py

Handles deposits, withdrawals, transfers, balance inquiry, and transaction history.

### reports.py

Generates reports and summaries.

### utils.py

Contains utility functions such as:

* Customer ID generation
* Account Number generation
* Transaction ID generation
* Date & Time
* Validation Functions
* Logging


##  How to Run

1. Install Python 3.
2. Download or clone the project.
3. Open the project folder.
4. Run:

```bash
python main.py
```

---

##  Sample Menu

```text
========== BANK MANAGEMENT SYSTEM ==========

1. Customer Management
2. Account Management
3. Transaction Management
4. Reports
5. Exit
```

---

## 💾 Data Storage

The application stores data in CSV files:

* customers.csv
* accounts.csv
* transactions.csv

Application logs are stored in:

* logs/bank.log

---

## Concepts Used

* Classes & Objects
* Constructors
* Encapsulation
* Functions
* File Handling
* CSV Data Storage
* Validation
* Modular Programming
* Object-Oriented Programming

---

## Future Enhancements

* Database Integration (MySQL/SQLite)
* User Authentication
* Password Encryption
* Graphical User Interface (Tkinter/PyQt)
* Interest Calculation
* Loan Management
* ATM Simulation
* Online Banking Features

---

##  Developer

**Garima Gupta**

---

## 📄 License

This project is developed for learning and educational purposes.
