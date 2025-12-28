import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import importlib

try:
    import library_data
    records = library_data.records
except:
    records = []

# Menu for Issue or Submit
print("=== Library Management System ===")
print("1. Issue a Book")
print("2. Submit a Book")
choice = input("Enter your choice (1 or 2): ")

name = input("Enter Student Name: ")
roll = input("Enter Roll Number: ")
book = input("Enter Book Title: ")

if choice == "1":
    # Issue Book
    issue_date = datetime.now()
    print(f"Book issued on: {issue_date.date()}")
    
    record = {
        "Name": name,
        "Roll": roll,
        "Book": book,
        "IssueDate": issue_date.date(),
        "ReturnDate": "Not Submitted",
        "DelayDays": 0,
        "Fine": 0,
        "Status": "Issued"
    }

    
    records.append(record)
    
    with open("library_data.py", "w") as f:
        f.write("records = " + str(records))
    
    print("Book issued successfully!")
    print(record)

elif choice == "2":
    # Submit Book
    issue_date = input("Enter Issue Date (YYYY-MM-DD): ")
    issue_date = datetime.strptime(issue_date, "%Y-%m-%d")
    
    return_date = datetime.now()
    
    due_date = issue_date + timedelta(days=7)
    delay_days = (return_date - due_date).days
    
    fine = 0
    status = ""
    
    if delay_days <= 0:
        status = "Appreciated"
    else:
        fine = delay_days * 5
        status = "Late Submission"
    
    record = {
        "Name": name,
        "Roll": roll,
        "Book": book,
        "IssueDate": issue_date.date(),
        "ReturnDate": return_date.date(),
        "DelayDays": max(0, delay_days),
        "Fine": fine,
        "Status": status
    }
    
    records.append(record)
    
    with open("library_data.py", "w") as f:
        f.write("records = " + str(records))
    
    print("Book submitted successfully!")
    print(record)
    
    # Show graph only when submitting
    df = pd.DataFrame(records)
    
    print("\n=== Submission Records ===")
    print(df.tail(1))
    
    fine_data = df["Fine"].to_numpy()
    plt.plot(np.arange(len(fine_data)), fine_data, marker='o')
    plt.xlabel("Students")
    plt.ylabel("Fine Amount")
    plt.title("Library Fine Analysis")
    plt.show()
else:
    print("Invalid choice. Please enter 1 or 2.")
