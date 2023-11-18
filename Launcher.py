import tkinter as tk
from tkinter import ttk
from tkinter import *
from ttkthemes import ThemedStyle

class Launcher:

    status = None
    balance = None
    returns = None

    def __init__(self, root):
        self.title = "Raider"
        self.consoles = "Console: "
        self.status = StringVar()
        self.balance = StringVar()
        self.returns = StringVar()
        self.ret = "Returns: ₹"
        self.bal = "Wallet: ₹"
        self.sTitle = "Status: "
        
        self.setStatus("StandBy")
        self.setBalance("0.00")
        self.setReturns("+/- 0.00")

        self.root = root
        self.root.title("Raider UI")
        self.root.geometry("808x528")
        self.root.iconbitmap("src\icons\Raider.ico")

        style = ThemedStyle(root)
        style.set_theme("equilux")

        # Left Frame with Buttons
        left_frame = ttk.Frame(root, padding="10")
        left_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        label = ttk.Label(left_frame, text=self.title, font=("Helvetica", 24))
        label.grid(row=0, column=0, pady=10, padx=5)

        login_button = ttk.Button(left_frame, text="Login", command=self.login)
        login_button.grid(row=1, column=0, pady=10, padx=5, sticky=tk.W+tk.E)

        launch_button = ttk.Button(left_frame, text="Launch All Engines", command=self.launch_engines)
        launch_button.grid(row=2, column=0, pady=10, padx=5, sticky=tk.W+tk.E)

        train_button = ttk.Button(left_frame, text="Training Mode", command=self.trainMode)
        train_button.grid(row=3, column=0, pady=10, padx=5, sticky=tk.W+tk.E)

        predict_button = ttk.Button(left_frame, text="Predict Mode", command=self.predictMode)
        predict_button.grid(row=5, column=0, pady=10, padx=5, sticky=tk.W+tk.E)

        buy_button = ttk.Button(left_frame, text="Buy", command=self.buy)
        buy_button.grid(row=6, column=0, pady=10, padx=5, sticky=tk.W+tk.E)

        sell_button = ttk.Button(left_frame, text="Sell", command=self.sell)
        sell_button.grid(row=7, column=0, pady=10, padx=5, sticky=tk.W+tk.E)

        label = ttk.Label(left_frame, textvariable=self.balance, font=("Helvetica", 12))
        label.grid(row=8, column=0, pady=6, padx=5, sticky=(tk.W))

        label = ttk.Label(left_frame, textvariable=self.returns, font=("Helvetica", 12))
        label.grid(row=9, column=0, pady=6, padx=5, sticky=(tk.W))

        # Right Frame with Text Field
        right_frame = ttk.Frame(root, padding="5")
        right_frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))

        self.console_text = tk.Text(right_frame, height=28, wrap="word", state="disabled")
        self.console_text.grid(row=0, column=0, sticky=(tk.W, tk.N, tk.E, tk.S))

        rbottom_frame = ttk.Frame(root, padding="10")
        rbottom_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))

        lbottom_frame = ttk.Frame(root, padding="10")
        lbottom_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        label = ttk.Label(lbottom_frame, text=f"{self.consoles}All", font=("Helvetica", 12))
        label.grid(row=0, column=0, pady=10, padx=5, sticky=(tk.E))

        aConsole_button = ttk.Button(rbottom_frame, text="All", command=self.login)
        aConsole_button.grid(row=0, column=0, pady=10, padx=5, sticky=tk.W+tk.E)

        bConsole_button = ttk.Button(rbottom_frame, text="Broker", command=self.login)
        bConsole_button.grid(row=0, column=1, pady=10, padx=5, sticky=tk.W+tk.E)

        hConsole_button = ttk.Button(rbottom_frame, text="Hawk Eye", command=self.login)
        hConsole_button.grid(row=0, column=2, pady=10, padx=5, sticky=tk.W+tk.E)

        rConsole_button = ttk.Button(rbottom_frame, text="Raven", command=self.login)
        rConsole_button.grid(row=0, column=3, pady=10, padx=5, sticky=tk.W+tk.E)

        dConsole_button = ttk.Button(rbottom_frame, text="Data", command=self.login)
        dConsole_button.grid(row=0, column=4, pady=10, padx=5, sticky=tk.W+tk.E)

        state_label = ttk.Label(rbottom_frame, textvariable = self.status, font=("Helvetica", 9))
        state_label.grid(row=0, column=5, pady=10, padx=5, sticky=(tk.E))

        # Example: Display a message in the text field
        self.display_message("Welcome to Raider!\nTo get started login, then launch all engines..")

    def setStatus(self, status):
        self.status.set(f"{self.sTitle}{status}...")

    def setBalance(self, balance):
        self.balance.set(f"{self.bal}{balance}")

    def setReturns(self, returns):
        self.returns.set(f"{self.ret}{returns}")

    def login(self):
        self.display_message("Login button clicked")
        self.setStatus("Auth progress")

    def launch_engines(self):
        self.display_message("Launch All Engines button clicked")
        self.setStatus("Launching Engines")

    def buy(self):
        self.display_message("Buy button clicked")
        self.setStatus("Buying! Please wait")

    def sell(self):
        self.display_message("Sell button clicked")
        self.setStatus("Selling! Please wait")

    def trainMode(self):
        self.display_message("Switching Broker to Training mode!")
        self.setStatus("Learning")

    def predictMode(self):
        self.display_message("Switching Broker to Predict mode!")
        self.setStatus("Live")

    def display_message(self, message):
        # Enable the text widget and insert a message
        self.console_text.config(state="normal")
        self.console_text.insert(tk.END, f"{message}\n")
        # Scroll to the bottom
        self.console_text.yview(tk.END)
        # Disable the text widget again to prevent editing
        self.console_text.config(state="disabled")

if __name__ == "__main__":
    root = tk.Tk()
    app = Launcher(root)
    root.mainloop()
