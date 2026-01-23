import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox
from datetime import datetime
# from tool_list import ask_open_file
# from SaveAs import CustomFileDialogBox
import json
import os
from assets.InfoBox import Infobox
from pprint import pformat
# from window import Window



class FileMenu():
    def __init__(self,Format_color_static,appState,tagManager):
        self.color_provider = Format_color_static
        self.fileInfo = appState
        self.title_bar_color = False
        self.dark_mode = False
        self.encryption = False
        self.tagManager = tagManager
        self.lastOpenFileLocation = False
        self.doNotAskAutosave = False
        # self.customFiledialog = CustomFileDialogBox(self.root)
        # Infobox = Infobox(self.root)
        self.light_mode = False

        ### Parameter for debugging and heighlighting
        self.debug = False
        self.tempText = False
        self.prev_text = False

        ### Basic parameter
        self.root = self.fileInfo.root
        self.my_text = self.fileInfo.my_text
        self.title_bar = self.fileInfo.title_bar
        self.status_bar = self.fileInfo.status_bar


    def titleBarColorProvider(self):
        if self.fileInfo.custom_dict["dark mode"]:
            self.title_bar_color  = ["#titlebarcolor","cyan","red"]#Normal,Special
        else:
            self.title_bar_color = ["#titlebarcolor","black","green"]
    
        

    def open_file(self, file_path=False,mode = "none"):
        recent_file = self.fileInfo.recent_files
        if file_path:
            text_file = file_path
        elif mode == "recentFolder":
            text_file = self.folder_tracker(self.fileInfo,"Recent Folder",self.root)
        elif mode == "recent":
            result = history_maker(self.fileInfo,title = "Recent file",parent = self.root)
            if result:
                text_file,recent_file = result
        		#self.fileInfo.update_recent_files()
        		#del recent_file[text_file]
            else:
                self.fileInfo.update_recent_files()
                return
        	#text_file,recent_file = history_maker(recent_file,title = "Recent file",parent = self.root)
        elif mode == "old":
            text_file = filedialog.askopenfilename(parent=self.root, initialdir=self.lastOpenFileLocation)
        else:
            #text_file = ask_open_file(parent=self.root, initialdir= self.lastOpenFileLocation)
            text_file = filedialog.askopenfilename(initialdir = self.lastOpenFileLocation)
        if text_file :
            self.debug = False
            self.my_text.config(state = "normal")
            with open(text_file, "r",encoding = "utf-8") as read_text_file:
                stuff = read_text_file.read().strip()
                if self.fileInfo.separator.strip() in stuff:
                    parts = stuff.split(self.fileInfo.separator.strip())
                    #Infobox.showinfo(message = f"{self.fileInfo.separator.strip()}")
                    settingPart = parts[0].strip()
                    stuffPart = parts[1].strip()
                    try:
                        settingPart = json.loads(settingPart)
                    except Exception as e:
                        settingPart = {}
                    self.fileInfo.reset_setting()
                    self.fileInfo.contentSettler(settingPart)
                    self.my_text.delete("1.0",tk.END)
                    self.my_text.insert(tk.END, stuffPart)
                    print(settingPart)
                    if self.fileInfo.custom_dict["dark mode"]:
                        self.dark_mode()
                    else:
                        self.light_mode()
                	#updating system data
                    self.lastOpenFileLocation = os.path.dirname(text_file)
                    self.fileInfo.update_recent_folder(self.lastOpenFileLocation,text_file)
                    self.fileInfo.fileName = text_file.split("/")[-1]
                    self.fileInfo.filePath = text_file
                    self.status_bar.config(text=self.fileInfo.fileName + " " * 6)
                    self.title_bar.config(text=" " + self.fileInfo.fileName)
                    self.fileInfo.update_recent_files(text_file)
                    self.color_provider.update_temp_dict(self.fileInfo.temp_dict)
                    #Opening the required file
                    if self.fileInfo.inFileInfo["Encode"]:
                            return
                    self.color_provider.customDict = self.fileInfo.custom_dict
                    self.color_provider.key_highligthter()
                    self.tagManager.applyTag(self.fileInfo.TagDict)
                    self.titleBarColorProvider()
                    self.tagManager.applyingBind()
                    if self.fileInfo.inFileInfo["LastCursorLoc"]:
                        self.my_text.see(self.fileInfo.inFileInfo["LastCursorLoc"])                	
                else:
                    #File is not opened on this device
                    a = Infobox.yesno(message = "The file is been opening for the first time. Do you want to proceed ?")
                    if not a:
                        Infobox.showinfo(message = "File opening opperation cancelled!")
                        return
                    self.fileInfo.newOnThisDevice = True
                    #Updating Title bar
                    self.lastOpenFileLocation = os.path.dirname(text_file)
                    self.fileInfo.fileName = text_file.split("/")[-1]
                    self.fileInfo.filePath = text_file
                    self.status_bar.config(text=self.fileInfo.fileName + " " * 6)
                    self.title_bar.config(text=" " + self.fileInfo.fileName)
                    self.fileInfo.update_recent_files(text_file)
                    self.my_text.delete("1.0",tk.END)
                    self.my_text.insert(tk.END,stuff)
                    self.titleBarColorProvider()
            self.my_text.insert(tk.END, "\n\n\n\n\n\n\n\n\n"*3)
            font = "{"+self.fileInfo.fontCustom["font"]["Family"] + "} "+f"{self.fileInfo.fontCustom['font']['fontSize']}"
            self.my_text.config(font=font)
        return "break"
            
            
    def applyColorToDecriptedText(self):
        self.color_provider.update_temp_dict(self.fileInfo.temp_dict)
        self.color_provider.customDict = self.fileInfo.custom_dict
        self.color_provider.key_highligthter()
        self.tagManager.applyTag(self.fileInfo.TagDict)
        self.titleBarColorProvider()
        self.tagManager.applyingBind()
            
    
    def rename_file(self):
        if not self.fileInfo.filePath:
            Infobox.showinfo(message = "Save the file first !")
            return
        new_name = Infobox.takeinput(title = "rename",message = f"Enter a name to rename \n*{self.fileInfo.fileName}*",length = 3)
        if new_name:
            if ".txt" not in new_name:
                new_name += ".txt"
            oldName = os.path.join(self.lastOpenFileLocation,self.fileInfo.fileName)
            newName = os.path.join(self.lastOpenFileLocation, new_name)
            os.rename(oldName,newName)
            del_index = "a"
            for index,List in enumerate(self.fileInfo.recent_files):
                if List[0] == oldName:
                    del_index = index
            if del_index != "a":
                self.fileInfo.recent_files.pop(del_index)
            self.fileInfo.update_recent_files(newName)
            self.fileInfo.fileName = new_name
            self.fileInfo.filePath = newName
            Infobox.showinfoDetails(title = "Rename Succesfull !" ,message = f"Name : {self.fileInfo.fileName}\nFile Path : {self.fileInfo.filePath}")
            self.title_bar.config(text=" " + self.fileInfo.fileName)
            pass



    def new_file(self):
        self.debug = False
        self.my_text.config(state = "normal")
        self.my_text.delete("1.0", tk.END)
        self.title_bar.config(text="New File TextPad !!!")
        self.status_bar.config(text="new file")
        self.title_bar.config(text="new file")
        self.fileInfo.fileName = "new file"
        self.fileInfo.filePath = False
        self.fileInfo.newOnThisDevice = False
        self.doNotAskAutosave = False
        #Reseting tag to original config
        self.tagManager.applyTag({})
        if self.fileInfo.custom_dict:
            if self.fileInfo.custom_dict["dark mode"]:
                self.dark_mode()
            else:
                self.light_mode()
        else:
            self.fileInfo.custom_dict = self.fileInfo.custom_dict_default
            self.light_mode() #systemDefault
        self.fileInfo.new_file_default()
        self.color_provider.update_temp_dict(self.fileInfo.temp_dict)
        self.color_provider.customDict = self.fileInfo.custom_dict
        self.titleBarColorProvider()
        font = "{"+self.fileInfo.fontCustom["font"]["Family"] + "} "+f"{self.fileInfo.fontCustom['font']['fontSize']}"
        self.my_text.config(font=font)

    def save_file(self, mode=False):
        if self.debug:
            return
        if self.fileInfo.inFileInfo != False and mode != False :
            if self.fileInfo.inFileInfo["Encode"]:
                #Disabling auto save if file is encryted
                return
        if self.fileInfo.filePath:
            text_file = self.fileInfo.filePath
            name = self.fileInfo.fileName
            #messagebox.showinfo(1,name)
            content = self.my_text.get("1.0", tk.END)
            options = {}
            options["custom_dict"] = self.fileInfo.custom_dict
            options["temp_dict"] = self.fileInfo.temp_dict
            options["inFileInfo"] = self.fileInfo.inFileInfo
            options["helpList"] = self.fileInfo.helpList
            options["shortcutDict"] = self.fileInfo.shortcutDict
            self.fileInfo.inFileInfo["LastCursorLoc"] = self.fileInfo.my_text.index(tk.INSERT)
            options["fontCustom"] = self.fileInfo.fontCustom
            
            #print(self.fileInfo.inFileInfo)
            self.tagManager.resetSpoiler()
            if self.fileInfo.inFileInfo["Encode"]:
                #Disabling updation of tagDict if file is encrypted
                options["TagDict"] = self.fileInfo.TagDict
                print(self.fileInfo.TagDict)
                print("protecting tag dict")
            else:
                tagDict = {}
                for i in self.tagManager.specialTagList:
                    if i == "<__Temp__>":
                        continue
                    if self.tagManager.get_used_tag_params(i):
                        tagDict[i] = self.tagManager.get_used_tag_params(i)
                options["TagDict"] = tagDict
            if self.fileInfo.decodedCorectly == True:
                options = self.fileInfo.SettingED_Auto(self.fileInfo.encryptDict,options)
                content = self.fileInfo.encoderCore(content,self.fileInfo.encryptDict)
                #options["inFileInfo"]["Encode"] = True
                #self.fileInfo.inFileInfo["Encode"] = True #setting ecoding equal to true
            with open(text_file, "w",encoding = "utf-8") as text_file:
                if not  self.fileInfo.newOnThisDevice:
                    text_file.write(json.dumps(options, indent=None))
                    text_file.write(self.fileInfo.separator)
                text_file.write(content)
##            if self.fileInfo.decodedCorectly == True:
##                self.fileInfo.inFileInfo["Encode"] = False
            if mode : #justAestaticView self.fileInfo.inFileInfo["encode"]
                self.title_bar.config(text="[Auto sAved] ~~" + name + '      ', fg=self.fileInfo.title_bar_color[2])
            else:
                self.title_bar.config(text="saved ! " + name + '      ', fg=self.fileInfo.title_bar_color[2])
            self.status_bar.config(text="saved ! " + name + '      ', fg=self.fileInfo.title_bar_color[2])
        else:
            if not self.doNotAskAutosave:
                self.doNotAskAutosave = True
                self.save_as_file()
    def reLoad(self):
        if self.fileInfo.filePath:
            self.save_file()
            self.open_file(file_path=self.fileInfo.filePath)

    def inspect(self):
        color = ["#87CEEB","#6699CC","#00BFFF"]
        dict_temp = {"name": "Deafult_dark",
                  "Keyword 1": ["Keyword 1", "#00BFFF", "None"],
                  "Keyword 2": ["Keyword 2", "purple", "None"],
                  "Keyword 3": ["Keyword 3", "red", "black"],
                  "headline 1.an": ["headline 1.an", "#F0F0F0", "none"],
                  "headline a.an": ["headline a.an", "lime", "none"],
                  "@apple": ["@apple", "cyan", "None"],
                  "#apple": ["#apple", "gray", "none"],
                  "#quote" : ["#quote","pink","None"],
                  "date": ["date", "yellow", "None"],
                  "key_word_1": ["False","True", "None"],
                  "key_word_2": [],
                  "name_list": []}
        if True:
            if self.debug:
                self.my_text.config(state = "normal")
                if self.prev_text:
                    self.my_text.delete("1.0","end")
                    self.my_text.insert("end",self.prev_text)
                    self.applyColorToDecriptedText()
                    if self.fileInfo.custom_dict["dark mode"]:
                        self.dark_mode()
                    else:
                        self.light_mode()
                    self.prev_text = False
                    self.debug = False
                    return
                #self.open_file(file_path=self.fileInfo.filePath)
                return
            if self.fileInfo.inFileInfo["Encode"]:
                #Disabling updation of tagDict if file is encrypted
                pass
            else:
                tagDict = {}
                for i in self.tagManager.specialTagList:
                    if i == "<__Temp__>":
                        continue
                    if self.tagManager.get_used_tag_params(i):
                        tagDict[i] = self.tagManager.get_used_tag_params(i)
                self.fileInfo.TagDict= tagDict
            fm = self.fileInfo
            megaDict = {
                "FileName" : fm.fileName,
                "filePath" : fm.filePath,
                'Decoded-Corectly' : fm.decodedCorectly,
                "InFileInfo" : fm.inFileInfo,
                "fontCustom" : fm.fontCustom,
                "TagDict" : fm.TagDict,
                "HelpList" : fm.helpList,
                "shortcutDict" : fm.shortcutDict,
                "temp_dict" : fm.temp_dict,
                "custom_dict": fm.custom_dict,
                "encryptDict" : fm.encryptDict,
                "deCryptDict" : fm.decryptDict,
                
                }
            appSpecific = {
                "recentFiles" : fm.recent_files,
                "recentFolder" : fm.recent_folder,

                }
            text = "File Specific Data\n\n"
            for i,j in megaDict.items():
                dict_temp["key_word_2"].append(i)
                text += f"{i} : {pformat(j)}\n"
            text += "\n\nApp Specific Data\n\n"
            for i,j in appSpecific.items():
                dict_temp["key_word_2"].append(i)
                text += f"{i} : {pformat(j)}\n"
            #Updating tagDict
            self.prev_text = self.my_text.get("1.0","end")
            self.my_text.delete("1.0","end")
            self.my_text.insert("end",text)
            self.color_provider.update_temp_dict(dict_temp)
            self.color_provider.key_highligthter()
            # self.color_provider.single_quote_highlighter()
            #self.my_text.config(fg = "white")
            self.debug = True
            self.my_text.config(state = "disabled")
            return
            text_file = self.fileInfo.filePath
            with open(text_file, "r",encoding = "utf-8") as read_text_file:
                stuff = read_text_file.read().strip()
                if self.fileInfo.separator.strip() in stuff:
                    parts = stuff.split(self.fileInfo.separator.strip())
                    #Infobox.showinfo(message = f"{self.fileInfo.separator.strip()}")
                    settingPart = parts[0].strip()
                    stuffPart = parts[1].strip()
                    try:
                        settingPart = json.loads(settingPart)
                    except Exception as e:
                        settingPart = {}
            settingPart = pformat(settingPart)
            self.my_text.delete("1.0","end")
            self.my_text.insert("1.0",settingPart)
            self.debug = True
            self.my_text.config(state = "disabled")

    def save_as_file(self):
        #if self.lastSavedFileLocation :
#        	initi
        text_file = filedialog.asksaveasfilename(
        defaultextension=".txt",
        title="save file",
        initialdir = self.lastOpenFileLocation,
        filetypes=(("Text file", "*.txt"), ("Python file", "*.py"), ("All file", "*.*")))        
        if text_file :
            self.lastOpenFileLocation = os.path.dirname(text_file)
            options = {}
            options["custom_dict"] = self.fileInfo.custom_dict
            options["temp_dict"] = self.fileInfo.temp_dict
            options["inFileInfo"] = self.fileInfo.inFileInfo
            options["helpList"] = self.fileInfo.helpList
            options["shortcutDict"] = self.fileInfo.shortcutDict
            options["fontCustom"] = self.fileInfo.fontCustom
            self.fileInfo.inFileInfo["LastCursorLoc"] = self.fileInfo.my_text.index(tk.INSERT)
            tagDict = {}
            self.tagManager.resetSpoiler()
            for i in self.tagManager.specialTagList:
                if i == "<__Temp__>":
                    continue
                tagDict[i] = self.tagManager.get_used_tag_params(i)
            options["TagDict"] = tagDict
            self.fileInfo.fileName = text_file.split("/")[-1]
            self.fileInfo.filePath = text_file
            recent_file = self.fileInfo.recent_files
            self.fileInfo.update_recent_files(text_file)           	
            with open(text_file, "w",encoding = "utf-8") as text_file:
                if not  self.fileInfo.newOnThisDevice:
                    text_file.write(json.dumps(options, indent=None))
                    text_file.write(self.fileInfo.separator)
                #text_file.write(json.dumps(options, indent=None))
#                text_file.write(self.fileInfo.separator)
                text_file.write(self.my_text.get("1.0", tk.END))
            self.status_bar.config(text="saved ! " + self.fileInfo.filePath + '      ')
            self.title_bar.config(text="saved ! " + self.fileInfo.filePath + '      ', fg=self.fileInfo.title_bar_color[2])
    
    
    def folder_tracker(self,fileInfo,title = "Recent file",parent = None):
        selected = False
        selected_file = False
        recent_files = fileInfo.recent_folder
        delModeActivationMark = False
        x_offset = False
        y_offset = False
        def start_move(event):
            nonlocal x_offset , y_offset,top
            x_offset = event.x_root - top.winfo_x()
            y_offset = event.y_root - top.winfo_y()
        def on_move(event):
            nonlocal x_offset , y_offset,top
            x = event.x_root - x_offset
            y = event.y_root - y_offset
            top.geometry(f"+{x}+{y}")
        def search_opt(event):
            nonlocal frame
            nonlocal my_canvas
            text = event.widget.get()
            for widget in frame.winfo_children():
                widget.destroy()
            key_cheker = False		
            for List in recent_files:
                i = List[0].split("/")[-1]
                value = List[1]
                if text.lower() in i.lower():
                    button_settler(List[0],value)
                    key_cheker = True
            if not key_cheker :
                    tk.Button(frame, width = 30,text = "No record Found",font = ("TimesNewRoman",6),anchor = "w",bg = "red").pack()
        
        def on_focus(event):
            event.widget.delete(0,tk.END)
        def double_tap(key):
            nonlocal recent_files
            nonlocal top
            nonlocal frame
            text = key.split("/")[-1]
            del_index = False
            for i, List in enumerate(recent_files):
                if List[0] == key:
                    del_index = i
                    break
            warn = messagebox.askyesno("Delete message",f"Do you want to delete {text}\nfrom recent history",parent = top)
            if warn:
                recent_files.pop(del_index)
                # title_bar.config(text = f"deleted {text} !")
                for widget in frame.winfo_children():
                    widget.destroy()
                for List in recent_files:
                    button_settler(List[0],List[1])
            return
        
            
        def button_settler(key,value):
            nonlocal frame
            nonlocal my_canvas
            i = key.split("/")[-1]
            
            btn = tk.Button(frame,text = i.capitalize(),width=76,font = ("TimesNewRoman",9),command = lambda name = value : selection(name),anchor = "w",bg = "grey")
            btn.pack(fil = "x")
            if value == True:
                btn.config(bg = "cyan")
            if not os.path.exists(key):
                btn.config(fg = "lightgrey")
            frame.update_idletasks()
            my_canvas.configure(scrollregion = my_canvas.bbox("all"))
            pass
            
        def open_file():
            nonlocal selected
            selected = True
            top.destroy()
            pass
        def selection(i):
            nonlocal delModeActivationMark
            nonlocal selected_file
            if delModeActivationMark:
                double_tap(i)
                return
            selected_file = i
            if os.path.exists(selected_file):
                # title_bar.config(text = i)
                open_file()
            else:
                messagebox.showinfo(1,"It is not present, probabbly you deleted it!")
                double_tap(i)
        # if parent:
        # 	top =  tk.Toplevel(parent)
        # 	top.transient(parent)
        # else:
        # 	top = tk.Toplevel()
        
        top =  tk.Toplevel(parent)
        top.transient(parent)
        # top.grab_set()
        # top.overrideredirect(True)
        top.config(highlightthickness=10, highlightbackground="black",highlightcolor="black")
        top.geometry("300x550+100+200")
        top.title(title)
        

        my_frame = tk.Frame(top,padx = 10)
        my_frame.pack(fill="x")
        
        def del_mode(event):
            nonlocal delModeActivationMark
            delModeActivationMark = not delModeActivationMark
            if delModeActivationMark:
                event.widget.config(relief = "sunken",bg = "orange")
            else:
                event.widget.config(relief = "raised",bg = "#D9D9D9")
        
        
        #show directory
        # title_bar = tk.Label(my_frame,text = "directory",bg = "grey",width = 25,font = ("TimesNewRoman",9))
        # title_bar.pack(fill = "x")
                
        #create a search_bar
        frame_temp = tk.Frame(my_frame)
        frame_temp.pack(fill="x")
        tk.Button(frame_temp,width = 6,text = "Search",anchor = "w",pady = 5,font = ('TimesNewRoman',10)).grid(row = 1 , column = 0)
        e = tk.Entry(frame_temp,width = 20,bg = "grey",font = ("TimesNewRoman",7))
        e.grid(row = 1 , column = 1)
        
        
        #creating a canvas
        scroll = tk.Scrollbar(my_frame)
        scroll.pack(side = "right",fill = "y")
        my_canvas = tk.Canvas(my_frame,width = 700,height = 400,bg = "yellow",yscrollcommand = scroll.set)
        my_canvas.pack(side = "left",anchor = "ne")
        scroll.config(command = my_canvas.yview)
        frame = tk.Frame(my_canvas)
        my_canvas.create_window((0,0),window = frame,anchor = "nw")
        
        for List in recent_files:
            button_settler(List[0],List[1])	
        
        #Creating selecting file type
        new_frame = tk.Frame(top)
        new_frame.pack()
        file_var = tk.StringVar()	
        delBtn = tk.Button(new_frame,text = "Del Mode",width = 10,pady = 0)
        delBtn.grid(row = 2,pady = 0,column = 0)
        delBtn.bind("<Button-1>",del_mode)
        
        tk.Button(new_frame,text = "cancel",command = top.destroy,width = 10,pady = 0).grid(row = 2,pady = 0,column = 1)
        
        e.bind("<KeyRelease>", search_opt)
        e.insert(0,"Search here")
    ##	option_menu.bind("<FocusIn>",on_focus)
        e.bind("<FocusIn>",on_focus)
        
        ##Latest code
        if (fileInfo.custom_dict["dark mode"]):
            top.config(bg="black")
            my_frame.config(bg="black")
            frame_temp.config(bg="black")
            my_canvas.config(bg="grey")
            
        

        
        
        
        
        parent.wait_window(top)#Destroy
        if selected:
            print(selected_file)
            return selected_file



    
def history_maker(fileInfo,title = "Recent file",parent = None):
	selected = False
	selected_file = False
	recent_files = fileInfo.recent_files
	delModeActivationMark = False
	x_offset = False
	y_offset = False
	def start_move(event):
		nonlocal x_offset , y_offset,top
		x_offset = event.x_root - top.winfo_x()
		y_offset = event.y_root - top.winfo_y()
	def on_move(event):
		nonlocal x_offset , y_offset,top
		x = event.x_root - x_offset
		y = event.y_root - y_offset
		top.geometry(f"+{x}+{y}")
	def search_opt(event):
		nonlocal frame
		nonlocal my_canvas
		text = event.widget.get()
		for widget in frame.winfo_children():
			widget.destroy()
		key_cheker = False		
		for List in recent_files:
			i = List[0].split("/")[-1]
			value = List[1]
			if text.lower() in i.lower():
				button_settler(List[0],value)
				key_cheker = True
		if not key_cheker :
				tk.Button(frame, width = 30,text = "No record Found",font = ("TimesNewRoman",6),anchor = "w",bg = "red").pack()
	
	def on_focus(event):
		event.widget.delete(0,tk.END)
	def double_tap(key):
		nonlocal recent_files
		nonlocal top
		nonlocal frame
		text = key.split("/")[-1]
		del_index = False
		for i, List in enumerate(recent_files):
			if List[0] == key:
				del_index = i
				break
		warn = messagebox.askyesno("Delete message",f"Do you want to delete {text}\nfrom recent history",parent = top)
		if warn:
			recent_files.pop(del_index)
			# title_bar.config(text = f"deleted {text} !")
			for widget in frame.winfo_children():
				widget.destroy()
			for List in recent_files:
				button_settler(List[0],List[1])
		return
	
		
	def button_settler(key,value):
		nonlocal frame
		nonlocal my_canvas
		i = key.split("/")[-1]
		
		btn = tk.Button(frame,text = i.capitalize(),width=76,font = ("TimesNewRoman",9),command = lambda name = key : selection(name),anchor = "w",bg = "grey")
		btn.pack(fil = "x")
		if value == True:
			btn.config(bg = "cyan")
		if not os.path.exists(key):
			btn.config(fg = "lightgrey")
		frame.update_idletasks()
		my_canvas.configure(scrollregion = my_canvas.bbox("all"))
		pass
		
	def open_file():
		nonlocal selected
		selected = True
		top.destroy()
		pass
	def selection(i):
		nonlocal delModeActivationMark
		nonlocal selected_file
		if delModeActivationMark:
			double_tap(i)
			return
		selected_file = i
		if os.path.exists(selected_file):
			# title_bar.config(text = i)
			open_file()
		else:
			messagebox.showinfo(1,"It is not present, probabbly you deleted it!")
			double_tap(i)
	# if parent:
	# 	top =  tk.Toplevel(parent)
	# 	top.transient(parent)
	# else:
	# 	top = tk.Toplevel()
    
	top =  tk.Toplevel(parent)
	top.transient(parent)
	# top.grab_set()
	# top.overrideredirect(True)
	top.config(highlightthickness=10, highlightbackground="black",highlightcolor="black")
	top.geometry("300x550+100+200")
	top.title(title)
	

	my_frame = tk.Frame(top,padx = 10)
	my_frame.pack(fill="x")
	
	def del_mode(event):
		nonlocal delModeActivationMark
		delModeActivationMark = not delModeActivationMark
		if delModeActivationMark:
			event.widget.config(relief = "sunken",bg = "orange")
		else:
			event.widget.config(relief = "raised",bg = "#D9D9D9")
	
	
	#show directory
	# title_bar = tk.Label(my_frame,text = "directory",bg = "grey",width = 25,font = ("TimesNewRoman",9))
	# title_bar.pack(fill = "x")
			
	#create a search_bar
	frame_temp = tk.Frame(my_frame)
	frame_temp.pack(fill="x")
	tk.Button(frame_temp,width = 6,text = "Search",anchor = "w",pady = 5,font = ('TimesNewRoman',10)).grid(row = 1 , column = 0)
	e = tk.Entry(frame_temp,width = 20,bg = "grey",font = ("TimesNewRoman",7))
	e.grid(row = 1 , column = 1)
	
	
	#creating a canvas
	scroll = tk.Scrollbar(my_frame)
	scroll.pack(side = "right",fill = "y")
	my_canvas = tk.Canvas(my_frame,width = 700,height = 400,bg = "yellow",yscrollcommand = scroll.set)
	my_canvas.pack(side = "left",anchor = "ne")
	scroll.config(command = my_canvas.yview)
	frame = tk.Frame(my_canvas)
	my_canvas.create_window((0,0),window = frame,anchor = "nw")
	
	for List in recent_files:
		button_settler(List[0],List[1])	
	
	#Creating selecting file type
	new_frame = tk.Frame(top)
	new_frame.pack()
	file_var = tk.StringVar()	
	delBtn = tk.Button(new_frame,text = "Del Mode",width = 10,pady = 0)
	delBtn.grid(row = 2,pady = 0,column = 0)
	delBtn.bind("<Button-1>",del_mode)
	
	tk.Button(new_frame,text = "cancel",command = top.destroy,width = 10,pady = 0).grid(row = 2,pady = 0,column = 1)
	
	e.bind("<KeyRelease>", search_opt)
	e.insert(0,"Search here")
##	option_menu.bind("<FocusIn>",on_focus)
	e.bind("<FocusIn>",on_focus)
     
    ##Latest code
	if (fileInfo.custom_dict["dark mode"]):
		top.config(bg="black")
		my_frame.config(bg="black")
		frame_temp.config(bg="black")
		my_canvas.config(bg="grey")
          
     

	
	
	
	
	parent.wait_window(top)#Destroy
	if selected:
		print(selected_file)
		return selected_file , recent_files
