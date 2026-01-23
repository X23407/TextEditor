from tkinter import messagebox
from tkinter import simpledialog

class Infobox:
    @staticmethod
    def showInfoDetail(title,message,parent):
        ### display info in details
        messagebox.showinfo(title,message,parent=parent)
    
    @staticmethod
    def yesno(title = "confirmation",message = "Are you sure to proceed?",parent = None):
        msg = messagebox.askyesno(title,message,parent=parent)
        return msg
    
    @staticmethod
    def showinfo(title = "Info !!! ",message = "This is a message a b c"*20,parent = None):
        messagebox.showinfo(title,message,parent=parent)
        return
    @staticmethod
    def takeinput(title = "Enter here",message = "Enter a string",parent = None,itype = "string"):
        user_input = simpledialog.askstring(title,message,parent=parent)
        return user_input

import tkinter as tk
from tkinter.simpledialog import askstring

# root = tk.Tk()
# root.withdraw()  # hide the main window

# user_input = Infobox.takeinput("Input","Write your name")
# res = Infobox.yesno()
# print(res)
# print("You entered:", user_input)
