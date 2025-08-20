import sqlite3
from tkinter import *
from tkinter import messagebox, ttk

# ---------- DATABASE SETUP ----------
conn = sqlite3.connect("student.db")
cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS result (
        roll_no TEXT,
        subject TEXT,
        marks INTEGER
    )
''')
conn.commit()
conn.close()

# ---------- MAIN WINDOW ----------
def login_screen():
    root = Tk()
    root.title("Student Result Management System")
    root.geometry("400x300")

    title = Label(root, text="Login As", font=("Arial", 20, "bold"))
    title.pack(pady=30)

    Button(root, text="Teacher", font=("Arial", 14), width=15, command=teacher_login).pack(pady=10)
    Button(root, text="Student", font=("Arial", 14), width=15, command=student_dashboard).pack(pady=10)

    root.mainloop()

# ---------- TEACHER LOGIN ----------
def teacher_login():
    login_win = Toplevel()
    login_win.title("Teacher Login")
    login_win.geometry("350x250")

    Label(login_win, text="Teacher Login", font=("Arial", 16, "bold")).pack(pady=20)

    Label(login_win, text="Username:").pack()
    username_entry = Entry(login_win)
    username_entry.pack(pady=5)

    Label(login_win, text="Password:").pack()
    password_entry = Entry(login_win, show="*")
    password_entry.pack(pady=5)

    def check_login():
        if username_entry.get() == "teacher" and password_entry.get() == "admin123":
            login_win.destroy()
            teacher_dashboard()
        else:
            messagebox.showerror("Login Failed", "Invalid credentials")

    Button(login_win, text="Login", command=check_login).pack(pady=20)

# ---------- TEACHER DASHBOARD ----------
def teacher_dashboard():
    win = Toplevel()
    win.title("Teacher Dashboard")
    win.geometry("600x400")

    Label(win, text="Add Student Result", font=("Arial", 18, "bold")).pack(pady=20)

    Label(win, text="Roll No:").pack()
    roll_entry = Entry(win)
    roll_entry.pack(pady=5)

    Label(win, text="Subject:").pack()
    subject_entry = Entry(win)
    subject_entry.pack(pady=5)

    Label(win, text="Marks:").pack()
    marks_entry = Entry(win)
    marks_entry.pack(pady=5)

    def add_result():
        roll = roll_entry.get()
        subject = subject_entry.get()
        marks = marks_entry.get()

        if not roll or not subject or not marks:
            messagebox.showerror("Error", "All fields are required!")
            return

        try:
            conn = sqlite3.connect("student.db")
            cursor = conn.cursor()
            cursor.execute("INSERT INTO result VALUES (?, ?, ?)", (roll, subject, int(marks)))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Result added successfully.")
            roll_entry.delete(0, END)
            subject_entry.delete(0, END)
            marks_entry.delete(0, END)
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    Button(win, text="Add Result", font=("Arial", 14), command=add_result).pack(pady=20)

# ---------- STUDENT DASHBOARD ----------
def student_dashboard():
    student_win = Toplevel()
    student_win.title("Student Dashboard")
    student_win.geometry("700x500")

    Label(student_win, text="Student Result Viewer", font=("Arial", 20, "bold")).pack(pady=20)

    Label(student_win, text="Enter Roll Number:", font=("Arial", 14)).pack(pady=10)
    roll_entry = Entry(student_win, font=("Arial", 14))
    roll_entry.pack(pady=5)

    result_table = ttk.Treeview(student_win, columns=("Subject", "Marks"), show="headings")
    result_table.heading("Subject", text="Subject")
    result_table.heading("Marks", text="Marks")
    result_table.pack(pady=20, fill="both", expand=True)

    def fetch_result():
        roll = roll_entry.get()
        conn = sqlite3.connect('student.db')
        cursor = conn.cursor()
        cursor.execute("SELECT subject, marks FROM result WHERE roll_no=?", (roll,))
        rows = cursor.fetchall()
        result_table.delete(*result_table.get_children())
        if rows:
            for row in rows:
                result_table.insert("", "end", values=row)
        else:
            messagebox.showerror("Not Found", f"No result found for Roll No: {roll}")
        conn.close()

    Button(student_win, text="Fetch Result", font=("Arial", 14), command=fetch_result).pack(pady=10)

# ---------- START APP ----------
login_screen()
