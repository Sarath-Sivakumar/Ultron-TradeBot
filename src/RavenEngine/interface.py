from tkinter import scrolledtext
from tkinter import *
import tkinter as tk
from Auth.apiAuth import login, logout, codeSetter, getToken, codeGetter, getInstruments, tokenGetter, tokenSetter, getResult
from stoxSockets.webSockett import client

def inits():
    Title.set("Stox Auth setup")
    Code.set("Auth Code")
    Token.set("Token")
    Result.set("Nothing to show here...")
    Title2.set("Output:")
    c = codeGetter()
    if(c!=""):
        Code.set(codeGetter())

    t = tokenGetter()
    if(t!=""):
        Token.set(tokenGetter())

def marketData():
    s:str = client.initClient()
    print(s)
    Result.set("\n"+s)

def setUserCode(Code: StringVar):
    if(Code.get()!=""):
        codeSetter(Code.get())
        Result.set("\n"+f"Code set to: {codeGetter()}")
        setResult()

def setUserToken(Code: StringVar):
    if(Code.get()!=""):
        tokenSetter(Code.get())
        Result.set("\n"+f"Token set to: {tokenGetter()}")
        setResult()

def setResult():
    Result.set(getResult())
    text_widget.insert(tk.INSERT, Result.get())

def Tokens():
    getToken()
    setResult()

x = tk.Tk()

x.title('Stox Auth')
x.geometry("600x485")

Title = StringVar()
Code = StringVar()
Token = StringVar()
Result = StringVar()
Title2 = StringVar()

left_frame = tk.Frame(x, bg="#FFFFFF")
left_frame.pack(side="left")

right_frame = tk.Frame(x, bg="#000000")
right_frame.pack(side="right", expand= True, fill='both')

inits()

view = Label(left_frame, bg = "white", fg="black", textvariable=Title, font=("Ariel",12), justify= 'center')
view.pack(pady=5)

loginBtn = Button(left_frame, text="Login",height=2,command=lambda: login(),border=4)
loginBtn.pack(pady=5)

codeGet = Entry(left_frame,font=("Ariel",12),textvariable= Code)
codeGet.pack(pady=5)

setCode = Button(left_frame, text="Set Code",height=2,command=lambda: setUserCode(Code=Code),border=4)
setCode.pack(pady=5)

codeGet = Entry(left_frame,font=("Ariel",12),textvariable= Token)
codeGet.pack(pady=5)

setCode = Button(left_frame, text="Set Token",height=2,command=lambda: setUserToken(Code=Token),border=4)
setCode.pack(pady=5)

tokenGet = Button(left_frame, text="Get New Token",height=2,command=lambda: Tokens() ,border=4)
tokenGet.pack(pady=5)

logoutBtn = Button(left_frame, text="Logout",height=2,command=lambda: logout(),border=4)
logoutBtn.pack(pady=5)

logoutBtn = Button(left_frame, text="Get instruments",height=2,command=lambda: getInstruments(),border=4)
logoutBtn.pack(pady=5)

logoutBtn = Button(left_frame, text="Get Market Data",height=2,command=lambda: marketData(),border=4)
logoutBtn.pack(pady=5)

view = Label(right_frame, bg = "black", fg="white", textvariable=Title2, font=("Ariel",12), justify= 'left')
view.pack(pady=5)

# result = Label(right_frame, bg = "black", fg="white", textvariable=Result, font=("Ariel",6), justify= 'left')
# result.pack(pady=5,anchor=W)

text_widget = scrolledtext.ScrolledText(right_frame, wrap=tk.WORD)
text_widget.pack(pady=5,anchor=W)
setResult()

x.mainloop()