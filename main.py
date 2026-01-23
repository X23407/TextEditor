# from assets.window import Window
from tkinter import messagebox

import tkinter as tk
from AppState import AppState
from assets.FileMenu import FileMenu
from assets.EditMenu import EditMenu
from assets.ColorProvider import ColorProvider
from assets.TagDealer import TagDealer
import ctypes
ctypes.windll.shcore.SetProcessDpiAwareness(1)
import os


class Window:
    def __init__(self,file_to_open = True):
        ### dataHandler
        self.STATE = AppState()
        ### important widget
        self.root = tk.Tk()
        self.title_bar = tk.Label(self.root, text="  My Notepad !", pady=1, font=("helvetica", 9), anchor="w")
        self.title_bar.pack(fill="x")
        my_frame = tk.Frame(self.root)
        my_frame.pack(fill = "both" ,expand = True)
        root_frame = tk.Frame(my_frame)
        root_frame.pack(fill = "both",expand = True)
        self.text_scroll = tk.Scrollbar(root_frame,width = 15,orient="vertical")
        self.text_scroll.pack(side="right", fill="y")
        self.my_text = tk.Text(
            root_frame,
            selectbackground="yellow",
            selectforeground="black",
            undo=True, 
            bg="orange", 
            yscrollcommand=self.text_scroll.set, 
            wrap="word", 
            padx=5,
            font="{Times New Roman} 11"
            )
        self.my_text.pack(fill = "both",expand = True)
            # text_frame = tk.Frame(root_frame)
            # text_frame.pack(fill="both", expand=True)

            # self.text_scroll = tk.Scrollbar(text_frame, width=15, orient="vertical")
            # self.text_scroll.pack(side="right", fill="y")

            # self.my_text = tk.Text(
            #     text_frame,
            #     selectbackground="yellow",
            #     selectforeground="black",
            #     undo=True,
            #     bg="orange",
            #     wrap="word",
            #     padx=5,
            #     yscrollcommand=self.text_scroll.set
            # )
            # self.my_text.pack(side="left", fill="both", expand=True)

            # self.text_scroll.config(command=self.my_text.yview)

        self.text_scroll.config(command=self.my_text.yview)
        self.status_bar = tk.Label(root_frame,text = "Nothing :)     ",anchor = "e",font = ("helvetica",9))
        self.status_bar.pack(fill = "x",side = "bottom",ipady = 5)
        # self.my_text.tag_config("<apple>",font="Hello 9",overstrikefg=)


        ## Adding Menu Bar
        self.my_menu = tk.Menu(self.root,tearoff=0)
        self.root.config(menu=self.my_menu)
        ### add binding <Pending>
        self.decor_widget()
        self.remove_default()
        self.update()
        


        ### module
        self.color_provider = ColorProvider(self.STATE)
        self.tag_dealer = TagDealer(self.STATE)
        ## File Menu
        self.file_menu = FileMenu(self.color_provider,self.STATE,self.tag_dealer)
        self.file_menu.dark_mode = self.dark_mode
        self.file_menu.light_mode = self.light_mode

        ## EditMenu
        self.edit_menu = EditMenu(self.STATE)


        ### adding the new value
        self.menu_updater()
        self.file_menu.new_file()
        if file_to_open == False:
            self.open_default_file()
        else:
            self.file_menu.new_file()
            pass
    
    def update(self):
        self.STATE.status_bar = self.status_bar
        self.STATE.title_bar = self.title_bar
        self.STATE.my_text = self.my_text
        self.STATE.root = self.root
    
    def menu_updater(self):
        file_menu = tk.Menu(self.my_menu,font = ("Seogoe UI",12),tearoff=0)
        self.my_menu.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="New", command=self.file_menu.new_file)
        file_menu.add_command(label="Rename", command=self.file_menu.rename_file)
        file_menu.add_command(label="Open", command=self.file_menu.open_file)
        file_menu.add_command(label="Save", command=self.file_menu.save_file)
        file_menu.add_command(label="Save As", command=self.file_menu.save_as_file)
        file_menu.add_separator()
        file_menu.add_command(label="History", command=lambda : self.file_menu.open_file(mode = "recent"))
        file_menu.add_command(label="open old", command=lambda : self.file_menu.open_file(mode = "old"))
        file_menu.add_command(label="Exit", command=self.root.destroy)
        file_menu.add_separator()
        file_menu.add_command(label="Import File Setting", command=lambda : self.file_menu.open_file(mode = "recent"))
        file_menu.add_command(label="Export File Setting", command=lambda : self.file_menu.open_file(mode = "old"))

        ### Edit Menu Functions
        #Adding edit menu
        edit_menu = tk.Menu(self.my_menu, tearoff=0)
        self.my_menu.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Cut", command=self.edit_menu.cut_text)
        edit_menu.add_command(label="Paste", command=self.edit_menu.paste_text)
        edit_menu.add_command(label="Copy", command=self.edit_menu.copy_text)
        edit_menu.add_command(label="Select All", command=self.edit_menu.select_all)
        edit_menu.add_command(label="Clear", command=self.edit_menu.clear_text)
        edit_menu.add_separator()
        edit_menu.add_command(label="Undo", command=self.edit_menu.undo_text)
        edit_menu.add_command(label="Redo", command=self.edit_menu.redo_text)

        #Adding Format menu
        format_menu = tk.Menu(self.my_menu, tearoff=0)
        self.my_menu.add_cascade(label="Tag", menu=format_menu)
        format_menu.add_command(label="Underline", command= lambda : self.tag_dealer.TagFunction(mode = "_Underline"))
        format_menu.add_command(label="Overstrike", command= lambda : self.tag_dealer.TagFunction(mode = "_Overstrike"))
        format_menu.add_command(label="Italics", command= lambda : self.tag_dealer.TagFunction(mode = "_Italics"))
        format_menu.add_separator()
        format_menu.add_command(label="Code", command= lambda : self.tag_dealer.TagFunction(mode = "_Code"))
        format_menu.add_command(label="Comment", command= lambda : self.tag_dealer.TagFunction(mode = "_Comment"))
        format_menu.add_command(label="Quote", command= lambda : self.tag_dealer.TagFunction(mode = "#quote"))
        format_menu.add_command(label="heading1", command= lambda : self.tag_dealer.pool_tag(mode = "_heading1"))
        format_menu.add_command(label="Demo", command= lambda : self.tag_dealer.TagFunction(mode = "demo"))

    
    def decor_widget(self):
        self.root.title("Text Editor")
    
    def changeFontSize(self,mode="increase"):
        if (mode == "increase"):
            self.STATE.fontCustom["font"]["fontSize"] += 2
            if (self.STATE.fontCustom["font"]["fontSize"] >72):
                self.STATE.fontCustom["font"]["fontSize"] =72
            
        else:
            self.STATE.fontCustom["font"]["fontSize"] -= 2
            if (self.STATE.fontCustom["font"]["fontSize"] <5):
                self.STATE.fontCustom["font"]["fontSize"] =5
            
        self.file_menu.reLoad()
    
    def open_default_file(self):
        del_index = "default"
        default_file = False
        ###Identifying the default files
        for index ,List in enumerate(self.STATE.recent_files):
            if List[1]:
                default_file = List[0]
                del_index = index
        ### Checking and loading default file
        if (os.path.exists(default_file)):
            try:
                self.file_menu.open_file(file_path = default_file)
            except Exception as e:
                self.file_menu.new_file()
                confirm = messagebox.askyesno(
                    title="Error Warning",
                    message="Some error has occured while opening the file. Do you want to see the error?"
                    ,parent=self.root
                    )
                if confirm:
                    self.my_text.insert("end",f"{e}")
                else:
                    # self.STATE.recent_files.pop(del_index)
                    self.STATE.update_recent_files()
        else:
            messagebox.showinfo("Information",f'file path \n"{default_file}"\n do not exist or the location of file has been changed',parent=self.root)
            self.file_menu.new_file()
            self.STATE.recent_files.pop(del_index)
            self.STATE.update_recent_files()
            # self.my_text.focus_set()



    def quit(self):
        ### Logic to save and then quit
        self.file_menu.save_file()
        self.root.destroy()
    
    def remove_default(self):
        self.root.bind_class("Text", "<Control-a>", lambda e: "break")
        self.my_text.unbind("<Control-o>") #remove default finding of line break
        self.my_text.bind_class("Text", "<Control-t>", lambda e: "break")
        self.my_text.bind_class("Text", "<Control-k>", lambda e: "break")
        # for key in ["<Control-h>","<Control-d>","<Control-i>","<Control-m>","Control-?","Control-a"]:
        #     self.my_text.unbind_class("Text",key)
        # self.root.bind("<Escape>", lambda e: self.quit())
        self.root.bind("<Control-w>",lambda e: self.quit())
        #BindingVariousFunction inspect
        root = self.root
        root.bind("<Control-s>",lambda event : self.file_menu.save_file())
        root.bind("<Control-S>",lambda event : self.file_menu.save_as_file())
        root.bind("<Control-n>",lambda event : self.file_menu.new_file())
        root.bind("<Control-h>",lambda event : self.file_menu.open_file(mode = "recent"))
        self.my_text.bind("<Control-o>",lambda event : self.file_menu.open_file(mode = "old"))
        self.my_text.bind("<Control-i>",lambda event : self.file_menu.inspect())
        root.bind("<Control-d>",lambda event : self.dark_mode())
        root.bind("<Control-l>",lambda event : self.light_mode())
        root.bind("<Control-H>",lambda event : self.file_menu.open_file(mode="recentFolder"))
        root.bind("<F5>",lambda event : self.file_menu.reLoad())
        root.bind("<Control-=>",lambda event : self.changeFontSize())
        root.bind("<Control-+>",lambda event : self.changeFontSize(mode="decrease"))
        self.my_text.bind("<Control-Key-1>",lambda event : self.tag_dealer.pool_tag(mode = "_heading1"))
        self.my_text.bind("<Control-Key-2>",lambda event : self.tag_dealer.pool_tag(mode = "_heading2"))
        self.my_text.bind("<Control-Key-3>",lambda event : self.tag_dealer.pool_tag(mode = "_heading3"))
        self.my_text.bind("<Control-Key-4>",lambda event : self.tag_dealer.pool_tag(mode = "_heading4"))
        self.my_text.bind("<Control-Key-5>",lambda event : self.tag_dealer.pool_tag(mode = "_heading5"))
        self.my_text.bind("<Control-u>",lambda event : self.tag_dealer.TagFunction(mode = "_Underline"))
        self.my_text.bind("<Control-t>",lambda event : self.tag_dealer.TagFunction(mode = "_demo"))
        self.my_text.bind("<Alt-a>",lambda event : self.tag_dealer.colorSwitcher())

        # root.bind("<Control-r>",lambda event : view_menu_functions.reading_mode())
        # root.bind("<Control-E>",lambda event : encryption.topLevelCreater(mode = "encoder"))
        # root.bind("<Control-D>",lambda event : encryption.topLevelCreater(mode = "decoder"))
        # root.bind("<Control-f>",lambda event : search_menu_functions.search_word())
        # root.bind("<Control-l>",lambda event : sc.select_line())
        # root.bind("<Alt-Up>",lambda event : sc.line_up())
        # root.bind("<Alt-Shift-Up>",lambda event : sc.line_shift_up())
        # root.bind("<Alt-Shift-Down>",lambda event : sc.line_shift_down())
        # root.bind("<Alt-Down>",lambda event : sc.line_down())
        # root.bind("<Alt-b>",lambda event : sc.capitalizer())
    
    def dark_mode(self):
        self.STATE.custom_dict["dark mode"] = True
        self.STATE.title_bar_color =  ["#titlebarcolor","cyan","red"]
        self.root.config(bg = "#1a1a1a")
        self.my_text.config(
            bg="#1E1E1E",
            fg="lime",#778899","#D4D4D4"
            highlightbackground= "#264F78",#"#00FF00",# Border color when not focused
            highlightcolor="pink",# Border color when focused
            relief="solid",           # Solid relief to show border clearly
            insertbackground="cyan",selectbackground="orange", selectforeground="crimson",)
        self.title_bar.config(
            bg="#1C1C1C",  # Background color
            fg="cyan"   # Foreground (text) color
        )#cyan when import notice
        self.status_bar.config(
            bg="#121212",  # Background color
            fg="cyan"   # Foreground (text) color
        )    
        self.text_scroll.config(
            bg="#1E1E1E",#3A3A3A",  # Background color
            troughcolor="black",  # Trough (background) color
            activebackground="cyan",  # Active slider (thumb) color
            highlightbackground="#2E2E2E",
            highlightthickness=5,
            bd = 5,
            relief="solid"
        )

        self.my_menu.config(
            bg="#121212",  # Background color
            fg="#00FF00",  # Foreground (text) color
            activebackground="#333333",  # Selected menu item color
            activeforeground="#FFD700",# Active menu item text color
            bd = 2, 
            relief = "solid"
    
        )
        for menu in self.my_menu.winfo_children():
            menu.config(
                bg="#1C1C1C",  # Background color of the cascade menu
                fg="#00FF00",  # Text color of the cascade menu
                activebackground="#333333",  # Background color of the active item
                activeforeground="#FFD700",  # Text color of the active item
                tearoff=0, # Remove the tear-off option
                font = ("Seogoe UI",11)
            )
   
    def light_mode(self):
        self.STATE.custom_dict["dark mode"] = False
        self.STATE.title_bar_color = ["#titlebarcolor", "black", "green"]

        self.root.config(bg="#D9D9D9")

        self.my_text.config(
            bg="orange", #orange 87CEEB
            fg="#000000",
            highlightbackground="#acacac",
            highlightcolor="#809fbd",
            relief="sunken",
            insertbackground="#000000",
            selectbackground="yellow",
            selectforeground="black"
        )

        self.title_bar.config(
            bg="#d9d9d9",
            fg="#000000"
        )

        self.status_bar.config(
            bg="#d9d9d9",
            fg="#000000"
        )

        self.text_scroll.config(
            bg="#d9d9d9",
            troughcolor="#b3b3b3",
            activebackground="#d9d9d9",
            highlightbackground="#d9d9d9",
            highlightthickness=0,
            bd=2,
            relief="sunken"
        )

        # self.hor_scroll.config(
        #     bg="#d9d9d9",
        #     troughcolor="#b3b3b3",
        #     activebackground="#d9d9d9",
        #     highlightbackground="#d9d9d9",
        #     highlightthickness=0,
        #     bd=2,
        #     relief="sunken"
        # )

        self.my_menu.config(
            bg="#d9d9d9",
            fg="#000000",
            activebackground="#ececec",
            activeforeground="#000000",
            bd=2,
            relief="raised"
        )

        for menu in self.my_menu.winfo_children():
            menu.config(
                bg="#d9d9d9",
                fg="#000000",
                activebackground="#ececec",
                activeforeground="#000000",
                tearoff=0
            )
        


def run_window(open_file = False):
    # messagebox.showinfo("!")
    w = Window(open_file)
    w.root.bind("<Control-N>",lambda e : run_window("1"))

    ### This should be at the end. Everthing after this will not get executed
    w.root.mainloop()

run_window()


