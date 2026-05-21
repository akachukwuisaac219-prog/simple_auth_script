import tkinter as tk
from tkinter import messagebox

credentials = {"isaac": "1234"}


# ---------- SIGN IN ----------
def sign_in_screen():
    clear_window()

    tk.Label(root, text="Are you a new user?", font=("Arial", 14)).pack(pady=10)
    tk.Button(root, text="Yes", width=15, command=new_user_screen).pack(pady=5)
    tk.Button(root, text="No", width=15, command=login_screen).pack(pady=5)


# ---------- NEW USER ----------
def new_user_screen():
    clear_window()

    tk.Label(root, text="Create a new account", font=("Arial", 14)).pack(pady=10)
    tk.Label(root, text="Username:").pack()
    username_entry = tk.Entry(root)
    username_entry.pack()

    tk.Label(root, text="Password:").pack()
    password_entry = tk.Entry(root, show="*")
    password_entry.pack()

    def create_account():
        username = username_entry.get().strip().lower()
        password = password_entry.get().strip()

        if username in credentials:
            messagebox.showwarning("Exists", "Username already exists. Try logging in.")
            login_screen()
        else:
            credentials[username] = password
            messagebox.showinfo("Success", "Account created successfully!")
            login_screen()

    tk.Button(root, text="Create Account", command=create_account).pack(pady=10)
    tk.Button(root, text="Back", command=sign_in_screen).pack()


# ---------- LOGIN ----------
def login_screen():
    clear_window()

    tk.Label(root, text="Login", font=("Arial", 14)).pack(pady=10)
    tk.Label(root, text="Username:").pack()
    username_entry = tk.Entry(root)
    username_entry.pack()

    tk.Label(root, text="Password:").pack()
    password_entry = tk.Entry(root, show="*")
    password_entry.pack()

    def attempt_login():
        username = username_entry.get().strip().lower()
        password = password_entry.get().strip()

        if username not in credentials:
            messagebox.showerror("Error", "Username not found.")
        elif credentials[username] != password:
            messagebox.showerror("Error", "Wrong password.")
        else:
            home_screen(username)

    tk.Button(root, text="Login", command=attempt_login).pack(pady=10)
    tk.Button(root, text="Back", command=sign_in_screen).pack()


# ---------- HOME ----------
def home_screen(username):
    clear_window()

    tk.Label(root, text=f"Welcome, {username}!", font=("Arial", 16)).pack(pady=15)
    tk.Label(root, text="Choose a service:").pack(pady=5)

    tk.Button(root, text="Deposit", width=20, command=lambda: messagebox.showinfo("Deposit", "Depositing...")).pack(pady=2)
    tk.Button(root, text="Withdraw", width=20, command=lambda: messagebox.showinfo("Withdraw", "Withdrawing...")).pack(pady=2)
    tk.Button(root, text="Transfer", width=20, command=lambda: messagebox.showinfo("Transfer", "Transferring...")).pack(pady=2)
    tk.Button(root, text="Logout", width=20, command=sign_in_screen).pack(pady=10)


# ---------- UTIL ----------
def clear_window():
    for widget in root.winfo_children():
        widget.destroy()


# ---------- MAIN ----------
root = tk.Tk()
root.title("Simple Login System")
root.geometry("300x400")
root.resizable(False, False)

sign_in_screen()

root.mainloop()
