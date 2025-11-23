import tkinter as tk
from tkinter import ttk, messagebox
import csv
from datetime import datetime
FILE_NAME = "attendance.csv"
def initialize_file():
    try:
        with open(FILE_NAME, "x", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Roll No", "Name", "Date", "Status"])
    except FileExistsError:
        pass
def add_student():
    roll = roll_entry.get()
    name = name_entry.get()
    if roll == "" or name == "":
        messagebox.showwarning("Input Error", "Please fill all fields")
        return
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([roll, name, "", ""])
    messagebox.showinfo("Success", "Student Added Successfully")
    roll_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
def mark_attendance():
    roll = roll_entry.get()
    status = status_var.get()
    date = datetime.now().strftime("%d-%m-%Y")
    rows = []
    found = False
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == roll:
                row[2] = date
                row[3] = status
                found = True
            rows.append(row)
    if not found:
        messagebox.showwarning("Not Found", "Roll number not found")
        return
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)
    messagebox.showinfo("Success", "Attendance Marked Successfully")
    show_records()
def show_records():
    for item in table.get_children():
        table.delete(item)
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            table.insert("", tk.END, values=row)
def search_student():
    roll = roll_entry.get()
    found = False
    for item in table.get_children():
        table.delete(item)
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            if row[0] == roll:
                table.insert("", tk.END, values=row)
                found = True
                break
    if not found:
        messagebox.showwarning("Not Found", "Student Not Found")
initialize_file()
root = tk.Tk()
root.title("Attendance Tracker System")
root.geometry("800x500")
root.config(bg="#cce0ff")
title = tk.Label(root, text="ATTENDANCE TRACKER", font=("Arial", 20, "bold"), bg="#0047b3", fg="white")
title.pack(fill=tk.X)
frame = tk.Frame(root, bg="#cce0ff")
frame.pack(pady=10)
tk.Label(frame, text="Roll No:", font=("Arial", 12), bg="#cce0ff").grid(row=0, column=0, padx=5)
roll_entry = tk.Entry(frame, font=("Arial", 12))
roll_entry.grid(row=0, column=1, padx=5)

tk.Label(frame, text="Name:", font=("Arial", 12), bg="#cce0ff").grid(row=1, column=0, padx=5)
name_entry = tk.Entry(frame, font=("Arial", 12))
name_entry.grid(row=1, column=1, padx=5)

tk.Label(frame, text="Status:", font=("Arial", 12), bg="#cce0ff").grid(row=2, column=0, padx=5)
status_var = tk.StringVar()
status_dropdown = ttk.Combobox(frame, textvariable=status_var, values=["P", "A"], width=5)
status_dropdown.grid(row=2, column=1, pady=5)
status_dropdown.current(0)

button_frame = tk.Frame(root, bg="#cce0ff")
button_frame.pack(pady=10)

tk.Button(button_frame, text="Add Student", width=15, command=add_student).grid(row=0, column=0, padx=10)
tk.Button(button_frame, text="Mark Attendance", width=15, command=mark_attendance).grid(row=0, column=1, padx=10)
tk.Button(button_frame, text="View Records", width=15, command=show_records).grid(row=0, column=2, padx=10)
tk.Button(button_frame, text="Search", width=15, command=search_student).grid(row=0, column=3, padx=10)

table_frame = tk.Frame(root)
table_frame.pack()

table = ttk.Treeview(table_frame, columns=("Roll", "Name", "Date", "Status"), show="headings", height=10)
table.heading("Roll", text="Roll No")
table.heading("Name", text="Name")
table.heading("Date", text="Date")
table.heading("Status", text="Status")
table.pack()

root.mainloop()
