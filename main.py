import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import sqlite3

# ---------- DATABASE CONNECTION ----------

conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

# ---------- FUNCTIONS ----------

def add_expense():

    date = date_entry.get()
    category = category_combo.get()
    amount = amount_entry.get()
    note = note_entry.get()

    if date == "" or category == "" or amount == "":
        messagebox.showerror("Error", "Please fill all required fields")
        return

    cursor.execute(
        "INSERT INTO expenses(date,category,amount,note) VALUES (?,?,?,?)",
        (date, category, amount, note)
    )

    conn.commit()

    clear_fields()
    load_expenses()


def delete_expense():

    selected = table.selection()

    if not selected:
        messagebox.showerror("Error", "Select an expense to delete")
        return

    item = table.item(selected)

    expense_id = item["values"][0]

    cursor.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    conn.commit()

    load_expenses()


def load_expenses():

    for row in table.get_children():
        table.delete(row)

    cursor.execute("SELECT * FROM expenses")

    rows = cursor.fetchall()

    total = 0

    for row in rows:
        table.insert("", tk.END, values=row)
        total += row[3]

    total_label.config(text="Total Expense: ₹ " + str(total))


def clear_fields():

    date_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    note_entry.delete(0, tk.END)
    category_combo.set("")


# ---------- MAIN WINDOW ----------

root = tk.Tk()
root.title("Student Expense Tracker")
root.geometry("750x500")
root.configure(bg="#f4f6f7")

title = tk.Label(root, text="Student Expense Tracker", font=("Arial",18,"bold"), bg="#f4f6f7")
title.pack(pady=10)

# ---------- INPUT FRAME ----------

frame = tk.Frame(root, bg="#f4f6f7")
frame.pack(pady=10)

tk.Label(frame, text="Date", bg="#f4f6f7").grid(row=0, column=0, padx=10, pady=5)
date_entry = tk.Entry(frame)
date_entry.grid(row=0, column=1)

tk.Label(frame, text="Category", bg="#f4f6f7").grid(row=1, column=0)

category_combo = ttk.Combobox(frame)
category_combo['values'] = ("Food","Travel","Books","Shopping","Entertainment","Other")
category_combo.grid(row=1, column=1)

tk.Label(frame, text="Amount", bg="#f4f6f7").grid(row=2, column=0)
amount_entry = tk.Entry(frame)
amount_entry.grid(row=2, column=1)

tk.Label(frame, text="Note", bg="#f4f6f7").grid(row=3, column=0)
note_entry = tk.Entry(frame)
note_entry.grid(row=3, column=1)

# ---------- BUTTONS ----------

button_frame = tk.Frame(root, bg="#f4f6f7")
button_frame.pack(pady=10)

add_btn = tk.Button(button_frame, text="Add Expense", bg="#27ae60", fg="white", width=15, command=add_expense)
add_btn.grid(row=0, column=0, padx=10)

delete_btn = tk.Button(button_frame, text="Delete Expense", bg="#e74c3c", fg="white", width=15, command=delete_expense)
delete_btn.grid(row=0, column=1, padx=10)

# ---------- TABLE ----------

columns = ("ID","Date","Category","Amount","Note")

table = ttk.Treeview(root, columns=columns, show="headings")

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=120)

table.pack(pady=20, fill="both", expand=True)

# ---------- TOTAL LABEL ----------

total_label = tk.Label(root, text="Total Expense: ₹ 0", font=("Arial",12,"bold"), bg="#f4f6f7")
total_label.pack()

load_expenses()

root.mainloop()