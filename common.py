
import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("PawVet Veterinary Clinic Management System")
root.geometry("700x500")

title = tk.Label(
    root,
    text="PawVet Veterinary Clinic Management System",
    font=("Arial", 18, "bold")
)
title.pack(pady=20)

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=20, pady=10)

# GUI 1: Pet Registration
page1 = ttk.Frame(notebook)
notebook.add(page1, text="Pet Registration")

fields1 = [
    "Owner ID", "Owner Name", "Contact Number",
    "Pet ID", "Pet Name", "Species",
    "Age", "Medical History"
]

for field in fields1:
    ttk.Label(page1, text=field).pack()
    ttk.Entry(page1).pack()

ttk.Button(page1, text="Register").pack(pady=10)

# GUI 2: Appointment Scheduling
page2 = ttk.Frame(notebook)
notebook.add(page2, text="Appointment")

fields2 = [
    "Pet ID", "Veterinarian",
    "Appointment Date", "Time Slot", "Service"
]

for field in fields2:
    ttk.Label(page2, text=field).pack()
    ttk.Entry(page2).pack()

ttk.Button(page2, text="Book Appointment").pack(pady=10)

# GUI 3: Billing and Payment
page3 = ttk.Frame(notebook)
notebook.add(page3, text="Billing")

fields3 = [
    "Pet ID", "Service Charges",
    "Medicine Charges", "Discount",
    "Total Bill", "Amount Paid",
    "Outstanding Balance"
]

for field in fields3:
    ttk.Label(page3, text=field).pack()
    ttk.Entry(page3).pack()

ttk.Button(page3, text="Generate Receipt").pack(pady=10)

root.mainloop()
