import tkinter as tk
from AppState import AppState
import ctypes
ctypes.windll.shcore.SetProcessDpiAwareness(1)

class Window:
    def __init__(self):
        ### important widget
        self.root = tk.Tk()
        self.title_bar = tk.Label(self.root, text="  My Notepad !", pady=1, font=("helvetica", 9), anchor="w")
        self.title_bar.pack(fill="x")
        my_frame = tk.Frame(self.root)
        my_frame.pack(fill = "both" ,expand = True)
        root_frame = tk.Frame(my_frame)
        root_frame.pack(fill = "both",expand = True)
        text_scroll = tk.Scrollbar(root_frame,width = 15)
        text_scroll.pack(side="right", fill="y")
        self.my_text = tk.Text(
            root_frame,
            selectbackground="yellow",
            selectforeground="black",
            undo=True, 
            bg="orange", 
            yscrollcommand=text_scroll.set, 
            wrap="word", 
            padx=5
            )
        self.my_text.pack(fill = "both",expand = True)
        text_scroll.config(command=self.my_text.yview)
        self.status_bar = tk.Label(root_frame,text = "Nothing :)     ",anchor = "e",font = ("helvetica",9))
        self.status_bar.pack(fill = "x",side = "bottom",ipady = 5)

        ## Adding Menu Bar
        self.my_menu = tk.Menu(self.root)
        self.root.config(menu=self.my_menu)
        file_menu = tk.Menu(self.my_menu,font = ("Seogoe UI",12))
        self.my_menu.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="New")
        ### add binding <Pending>
        self.decor_widget()
        self.remove_default()

    
    def decor_widget(self):
        self.root.title("Text Editor")
        ### Logic to apply font size
        # my_font = font.Font(family = curFont,size =  18,slant = "italic")
        # my_text.config(font=(Font_dict[0],8))
        # my_text.config(font = my_font)
    
    def remove_default(self):
        self.root.bind_class("Text", "<Control-a>", lambda e: "break")
        # for key in ["<Control-h>","<Control-d>","<Control-i>","<Control-m>","Control-?","Control-a"]:
        #     self.my_text.unbind_class("Text",key)

from tkinter import messagebox
def run_window():
    # messagebox.showinfo("!")
    w = Window()
    w.root.bind("<Control-N>",lambda e : run_window())

    ### This should be at the end. Everthing after this will not get executed
    w.root.mainloop()

run_window()


