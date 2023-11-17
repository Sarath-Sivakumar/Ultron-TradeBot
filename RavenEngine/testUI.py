import tkinter as tk
from tkinter import ttk

def login_action():
    response_label.config(text="Login button clicked")

def set_code_action():
    response_label.config(text="Set Code button clicked")

def get_token_action():
    response_label.config(text="Get Token button clicked")

def logout_action():
    response_label.config(text="Logout button clicked")

root = tk.Tk()
root.title("Creative UI Design")

# Create a left frame for buttons
left_frame = tk.Frame(root, bg="#1E90FF")  # Use a shade of blue
left_frame.pack(side="left", padx=20, pady=20)

entry = tk.Entry(left_frame, width=30)
entry.pack(pady=10)

# Create a custom style with rounded buttons
style = ttk.Style()
style.configure("Rounded.TButton", borderwidth=0, relief="flat", background="#00C853", foreground="white", font=("Helvetica", 12))
login_button = ttk.Button(left_frame, text="Login", command=login_action, style="Rounded.TButton")

style.configure("Rounded.TButton", background="#FF6F61")
set_code_button = ttk.Button(left_frame, text="Set Code", command=set_code_action, style="Rounded.TButton")

style.configure("Rounded.TButton", background="#FFD700")
get_token_button = ttk.Button(left_frame, text="Get Token", command=get_token_action, style="Rounded.TButton")

style.configure("Rounded.TButton", background="#654321")
logout_button = ttk.Button(left_frame, text="Logout", command=logout_action, style="Rounded.TButton")

login_button.pack(pady=5)
set_code_button.pack(pady=5)
get_token_button.pack(pady=5)
logout_button.pack(pady=5)

# Create a right frame for displaying JSON responses
right_frame = tk.Frame(root, bg="#f0f0f0")  # Light gray background
right_frame.pack(side="right", padx=20, pady=20)

response_label = tk.Label(right_frame, text="JSON Response", bg="#f0f0f0")  # Same light gray background
response_label.pack()

root.mainloop()
