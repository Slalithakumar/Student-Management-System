import sqlite3
from tkinter import *
from tkinter import messagebox
import subprocess

# Initialize user table
def init_user_db():
    con = sqlite3.connect("Employee.db")
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)
    # Add default admin user if not exists
    cur.execute("SELECT * FROM users WHERE username = ?", ("admin",))
    if not cur.fetchone():
        cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", ("admin", "admin123"))
    con.commit()
    con.close()

def login():
    uname = username.get()
    pwd = password.get()

    if uname == "" or pwd == "":
        messagebox.showerror("Error", "All fields are required")
        return

    con = sqlite3.connect("Employee.db")
    cur = con.cursor()
    cur.execute("SELECT * FROM users WHERE username=? AND password=?", (uname, pwd))
    row = cur.fetchone()
    con.close()

    if row:
        messagebox.showinfo("Success", "Login successful")
        root.destroy()
        subprocess.Popen(["python", "main.py"])  # Opens EMS
    else:
        messagebox.showerror("Error", "Invalid username or password")

# Create default user if not exists
init_user_db()

# GUI Setup
root = Tk()
root.title("Login - Employee Management System")
root.geometry("500x400+600+250")
root.config(bg="#2c3e50")
root.resizable(False, False)

# Login Frame
frame = Frame(root, bg="white")
frame.place(x=50, y=50, width=400, height=300)

title = Label(frame, text="User Login", font=("Calibri", 20, "bold"), bg="white", fg="#2c3e50")
title.pack(pady=20)

username = StringVar()
password = StringVar()

lbl_user = Label(frame, text="Username", font=("Calibri", 14), bg="white", anchor="w")
lbl_user.pack(fill='x', padx=40)
txt_user = Entry(frame, textvariable=username, font=("Calibri", 14))
txt_user.pack(fill='x', padx=40, pady=5)

lbl_pass = Label(frame, text="Password", font=("Calibri", 14), bg="white", anchor="w")
lbl_pass.pack(fill='x', padx=40)
txt_pass = Entry(frame, textvariable=password, font=("Calibri", 14), show="*")
txt_pass.pack(fill='x', padx=40, pady=5)

btn_login = Button(frame, text="Login", font=("Calibri", 14, "bold"), bg="#16a085", fg="white", command=login)
btn_login.pack(pady=20)

root.mainloop()
