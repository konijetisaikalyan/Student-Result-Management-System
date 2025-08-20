import sqlite3
from tkinter import *
from tkinter import messagebox
from tkinter import ttk

# Connect to SQLite database (or create if it doesn't exist)
conn = sqlite3.connect('student_result.db')
cursor = conn.cursor()

# Create the results table
cursor.execute('''
CREATE TABLE IF NOT EXISTS results (
    roll_no TEXT PRIMARY KEY,
    name TEXT,
    maths INTEGER,
    computers INTEGER,
    electronics INTEGER
)
''')
conn.commit()

# Function to clear all entry fields
def clear_entries():
    entry_roll.delete(0, END)
    entry_name.delete(0, END)
    entry_maths.delete(0, END)
    entry_computers.delete(0, END)
    entry_electronics.delete(0, END)

# Function to add a student's result
def add_result():
    roll = entry_roll.get().strip()
    name = entry_name.get().strip()
    maths = entry_maths.get().strip()
    computers = entry_computers.get().strip()
    electronics = entry_electronics.get().strip()

    if not roll or not name or not maths or not computers or not electronics:
        messagebox.showerror("Input Error", "All fields are required")
        return

    try:
        cursor.execute("INSERT INTO results VALUES (?, ?, ?, ?, ?)",
                       (roll, name, int(maths), int(computers), int(electronics)))
        conn.commit()
        messagebox.showinfo("Success", "Result added successfully!")
        clear_entries()
    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Roll Number already exists!")
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid integer marks.")

# Function to search a result by roll number
def search_result():
    roll = entry_search.get().strip()
    if not roll:
        messagebox.showerror("Input Error", "Enter Roll Number to Search")
        return

    cursor.execute("SELECT * FROM results WHERE roll_no = ?", (roll,))
    result = cursor.fetchone()

    if result:
        show_result_table(result)
    else:
        messagebox.showinfo("Not Found", "No result found for the given Roll Number")

# Function to show result in a new window using Treeview
def show_result_table(result):
    new_window = Toplevel(root)
    new_window.title("Student Result")
    new_window.geometry("500x200")

    columns = ('Roll No', 'Name', 'Maths', 'Computers', 'Electronics')
    tree = ttk.Treeview(new_window, columns=columns, show='headings')

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=90)

    tree.pack(expand=True, fill='both')
    tree.insert('', END, values=result)

# ------------------------ GUI ------------------------
root = Tk()
root.title("Student Result Management System")
root.geometry("400x500")

Label(root, text="Add Student Result", font=("Arial", 14, "bold")).pack(pady=10)

Label(root, text="Roll No:").pack()
entry_roll = Entry(root)
entry_roll.pack()

Label(root, text="Name:").pack()
entry_name = Entry(root)
entry_name.pack()

Label(root, text="Maths Marks:").pack()
entry_maths = Entry(root)
entry_maths.pack()

Label(root, text="Computers Marks:").pack()
entry_computers = Entry(root)
entry_computers.pack()

Label(root, text="Electronics Marks:").pack()
entry_electronics = Entry(root)
entry_electronics.pack()

Button(root, text="Add Result", command=add_result, bg='green', fg='white').pack(pady=10)

Label(root, text="Search Result by Roll No:").pack(pady=(20, 0))
entry_search = Entry(root)
entry_search.pack()

Button(root, text="Search Result", command=search_result, bg='blue', fg='white').pack(pady=10)

root.mainloop()
