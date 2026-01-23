import tkinter as tk
from tkinter import messagebox, font

class TagDealer:
    def __init__(self, fileInfoHolder):
        self.fileInfo = fileInfoHolder
        self.text_widget = self.fileInfo.my_text
        self.root = self.fileInfo.root
        self.system_foreground = False
        self.system_background = False
        self.active_color_index = 0
        # self.infobox = Infobox(root)
        self.availableFont = ["vertical time light", "Noto sariff gujrati", 'Coming Soon', 'Source Sans Pro SemiBold', 'Cutive Mono', 'Dancing Script', 'Carrois Gothic SC']
        over_strikeFont = font.Font(family="Helvant", size=10, overstrike=True, slant="roman")
        # roman, or italic
        self.system_font = 11 # self.fileInfo.fontCustom['font']['fontSize']
        self.tagDemoList = {
            "<Trial>": {"foreground": "orange", "font": ("TimesNewRoman", self.system_font), "spacing1": 5, "selectbackground": "yellow", "selectforeground": "grey", "background": "blue"},
            "_Comment": {"foreground": "grey", "selectbackground": "yellow", "selectforeground": "red"},
            "#quote": {"foreground": "pink", "selectbackground": "yellow", "selectforeground": "pink", "spacing1": 5, "spacing3": 5},
            "_heading1": {"font": ("TimesNewRoman", self.system_font+10)},
            "_heading2": {"font": ("TimesNewRoman", self.system_font+8)},
            "_heading3": {"font": ("TimesNewRoman", self.system_font+6)},
            "_heading4": {"font": ("TimesNewRoman", self.system_font+4)},
            "_heading5": {"font": ("TimesNewRoman", self.system_font+2)},
            "_Underline": {"underline": True, "selectbackground": "yellow", "selectforeground": "red"},
            "_Overstrike": {"overstrike": True, "selectbackground": "yellow", "selectforeground": "red","font": ("TimesNewRoman", 2)},
            "_Code":  {"foreground": "orange", "font": ("Cutive Mono", 28), "spacing2": 0, "spacing3": 0, "selectbackground": "yellow", "selectforeground": "red", "relief": "raised", "lmargin1": 30, "lmargin2": 30},
            "_spoilerOn":  {"foreground": self.system_foreground, "background": "#D9D9D9", "font": ("Helvantica", 8), "spacing2": 0, "spacing3": 0, "selectbackground": "yellow", "selectforeground": "red", "relief": "raised"},
            "_spoilerOff": {"foreground": "black", "background": "#000000", "spacing2": 0, "spacing3": 0, "selectbackground": "yellow", "selectforeground": "red", "relief": "raised", "font": ("Helvantica", 8)},
            "_copyTag":  {"underline": True, "foreground": "blue", "selectbackground": "yellow", "selectforeground": "red"},
            "_linkText": {"foreground": "red", "underline": True, "background": "#D9D9D9", "borderwidth": 2, "font": ("Cutive Mono", 7), "selectbackground": "yellow", "selectforeground": "red"},
            "_green":  {"foreground": "green",  "underlinefg": "green",  "overstrikefg": "green"},
            "_orange": {"foreground": "orange", "underlinefg": "orange", "overstrikefg": "orange"},
            "_pink":   {"foreground": "pink",   "underlinefg": "pink",   "overstrikefg": "pink"},
            "_purple": {"foreground": "purple", "underlinefg": "purple", "overstrikefg": "purple"},
            "_blue":   {"foreground": "blue",   "underlinefg": "blue",   "overstrikefg": "blue"},
            "_red":    {"foreground": "red",    "underlinefg": "red",    "overstrikefg": "red"},
            "_yellow": {"foreground": "yellow", "underlinefg": "yellow", "overstrikefg": "yellow"},
            "_grey":   {"foreground": "grey",   "underlinefg": "grey",   "overstrikefg": "grey"}, 
        }
        self.specialTagList = ["<__Temp__>"] + list(self.tagDemoList.keys())
        self.TagStart = False
        self.TagSpecial = False
        self.delIndexTag = False
        self.curTagStart = False
        self.curTagEnd = False
        self.codeMode = False
        self.text_widget_color()
        self.tempFontDict = False
        self.TagCommandDict = {
            "%": "<Trial>",
            "%#": '_Comment',
            "%q": '#quote',
            "%u": "_Underline",
            "%o": "_Overstrike",
            "%c": "_Code",
            "%s": "_spoilerOn",
            "%os": "_overstrikeSys"
        }
        self.LinkDict = {}

    def text_widget_color(self):
        self.system_background = self.text_widget.cget("bg")
        self.system_foreground = self.text_widget.cget("fg")
        #messagebox.showinfo(1,self.system_foreground)
        if self.tagDemoList:
            self.tagDemoList["_spoilerOn"]["foreground"] = self.system_foreground

    def tagInitiation(self, cursor_index, word):
        if word in list(self.TagCommandDict.keys()):
            if word == "%c":
                self.codeMode = True
            if word == "%s":
                config = self.tagDemoList["_spoilerOff"]
                self.text_widget.tag_configure("_spoilerOff", **config)
            tag = self.TagCommandDict[word]
        elif word == "%E":
            line, column = map(int, cursor_index.split('.'))
            line_start_index = f"{line}.0"
            end_index = f'{line}.end'
            for i in self.text_widget.tag_names():
                self.text_widget.tag_remove(i, line_start_index, end_index)
            self.TagSpecial = False
            return
        else:
            return word

        if self.TagSpecial:
            #deactivating tag
            self.TagSpecial = False
            return
        self.delIndexTag = True
        self.TagSpecial = tag
        line, column = map(int, cursor_index.split('.'))
        line_start_index = f"{line}.0"
        #line_start_index = cursor_index
        self.text_widget.insert(cursor_index, "  ")
        self.text_widget.mark_set(tk.INSERT, f"{cursor_index} - 1c")
        end_index = f'{line}.end'
        self.specialTagAdder(line_start_index, end_index, mode="starter")

    def specialTagAdder(self, start, end, mode="real", tag=False):
        if not tag:
            tag = self.TagSpecial
        if self.delIndexTag:
            tag = "<__Temp__>"
            #self.pprint(f"applying tag {tag}")
        #else:
        #   self.TagSpecial = False
        if self.TagSpecial:
            if mode == "real":
                self.text_widget.tag_delete("<__Temp__>")
                if not self.curTagEnd:
                    self.curTagStart = start
                if tag not in self.specialTagList:
                    if tag == "_spoilerOn":
                        self.specialTagList.append("_spoilerOff")
                    self.specialTagList.append(tag)
                self.curTagEnd = f"{end} + 1c"
            self.text_widget.tag_add(tag, start, end)
            #config = self.tagDemoList[self.TagSpecial]
            #self.text_widget.tag_configure(tag, **config)

    def pprint(self, text):
        messagebox.showinfo("Error/info", text)

    def colorSwitcher(self):
        keys_list = [
            "_green",
            "_orange",
            "_pink",
            "_purple",
            "_blue",
            "_red",
            "_yellow",
            "_grey",
        ]
        self.active_color_index = (self.active_color_index+1)%len(keys_list)
        self.pool_tag(keys_list[self.active_color_index],type="color")
        # self.TagFunction(keys_list[self.active_color_index])

    def applyingBind(self):
        self.text_widget.tag_bind("_spoilerOff", "<Button-1>", self.spoilerAlert)
        self.text_widget.tag_bind("_spoilerOn", "<Button-1>", self.spoilerAlert)
        self.text_widget.tag_bind("_linkText", "<Button-1>", self.linkTextLinker)
        self.text_widget.tag_bind("_copyTag", "<Button-1>", self.copyLink)
    ##      self.definingBindableTag()

    def definingBindableTag(self):
        # bindableTag = ["_spoilerOn", "_spoilerOff", "_linkText", "_copyTag"]
        for tag, config in self.tagDemoList.items():
            self.text_widget.tag_configure(tag, **config)

    def modifyingConfig(self,tag):
        fontFamily = self.fileInfo.fontCustom["font"]['Family']
        if (tag == "_heading1"):
            return  (fontFamily, self.system_font+10)
        elif (tag == "_heading2"):
            return  (fontFamily, self.system_font+8)
        elif (tag == "_heading3"):
            return  (fontFamily, self.system_font+6)
        elif (tag == "_heading4"):
            return (fontFamily, self.system_font+4)
        elif (tag == "_heading5"):
            return (fontFamily, self.system_font+2)
        pass
    def applyTag(self, GigaDict):
        #GigaDict = {"tagName":  {"config" : {},range = []}}
        # if not self.system_font.font_cus:
        #     self.system_font = 14
        self.system_font = self.fileInfo.fontCustom['font']['fontSize']
        self.LinkDict = {}
        tempList = list(self.tagDemoList.keys())
        for tagName, details in GigaDict.items():
            if not details:
                continue
            config = details["config"]
            print(tagName,self.system_font)
            if tagName in ["_heading1","_heading2","_heading3","_heading4","_heading5"]:
                config["font"] = self.modifyingConfig(tagName)
                print("Inside the function of tag manager",self.modifyingConfig(tagName))
            ranges = details["range"]
            self.text_widget.tag_configure(tagName, **config)
            if tagName in tempList:
                tempList.remove(tagName)
            if tagName not in self.specialTagList:
                self.specialTagList.append(tagName)
            if tagName == "_linkText":
                self.LinkDict = details["linkDict"]
            #dict["linkDict"] = self.LinkDict
            for i in range(0, len(ranges), 2):
                start = ranges[i]
                end = ranges[i+1]
                self.text_widget.tag_add(tagName, start, end)
        for tag in tempList:
            config = self.tagDemoList[tag]
            self.text_widget.tag_configure(tag, **config)

    def linkTextLinker(self, event):
        eTag = "_linkText"
        my_text = event.widget
        index = my_text.index(f"@{event.x},{event.y}")
        ranges = my_text.tag_ranges(eTag)
        print("you pressed on link text")
        for i in range(0, len(ranges), 2):
            start = ranges[i]
            end = ranges[i+1]
            if my_text.compare(start, "<=", index) and my_text.compare(index, "<", end):
                tagged_part = my_text.get(start, end)
                phrase = tagged_part
                try:
                    phrase = self.LinkDict[tagged_part]
                except KeyError:
                    print("Link is broken")
                    return
                start = "1.0"
                matchFound = []
                while True:
                    start = my_text.search(phrase, start, stopindex=tk.END, nocase=True)
                    if not start:
                        break
                    end = f"{start}+{len(phrase)}c"
                    matchFound.append([start, end])
                    start = end
                if len(matchFound) == 0:
                    print("match not found")
                    return
                my_text.see(matchFound[0][0])
                def remove_edit(strt, end):
                    my_text.tag_remove("edit", strt, end)
                def set_index():
                    strt = my_text.index(matchFound[0][0])
                    end = my_text.index(matchFound[0][1])
                    print(strt, end)
                    my_text.mark_set("insert", my_text.index(matchFound[0][1]))
                    my_text.tag_config("edit", foreground="red", background="orange", underline=True)
                    my_text.tag_add("edit", strt, end)
                    my_text.after(2000, remove_edit, strt, end)
                    #my_text.tag_add("sel",matchFound[0][0],matchFound[0][1])
                #my_text.mark_set("insert",my_text.index(matchFound[0][0]))
                print(matchFound[0][0])
                my_text.after_idle(set_index)
                #return "break"

    def copyLink(self, event):
        if self.fileInfo.decodedCorectly:
            per = self.fileInfo.ib.yesno(message="The text will be copied on clipboard of your device.Do you want to continue?")
            if not per:
                return
        curTag = "_copyTag"
        ranges = event.widget.tag_ranges(curTag)
        index = event.widget.index(f"@{event.x},{event.y}")
        #tag_details = widget.tag_configure(offTag)
        for i in range(0, len(ranges), 2):
            start = ranges[i]
            end = ranges[i + 1]
            # If the clicked index is within this range, get the text
            if event.widget.compare(start, "<=", index) and event.widget.compare(index, "<", end):
                tagged_text = event.widget.get(start, end)
                self.root.clipboard_append(tagged_text)
                text = "copied" + "  " +  tagged_text[:7] + "...."
                print(tagged_text)
                self.fileInfo.titleBar.config(text=self.fileInfo.fileName + "  " + text)
                return

        print("you have clicked search tag")
        pass

    def get_used_tag_params(self, tag_name="<Trial>"):
        dict = {}
        tag_config = self.text_widget.tag_configure(tag_name)
        #print(tag_config)
        used_params = {key: value[-1] for key, value in tag_config.items() if value[-1]}
        dict["config"] = used_params
        List = self.text_widget.tag_ranges(tag_name)
        dict["range"] = [str(index) for index in List]
        if tag_name == "_linkText":
            #self.pprint("saving link")
            dict["linkDict"] = self.LinkDict
        if dict["range"] == []:
            return False
        return dict
    
    def pool_tag(self,mode,type="heading"):
        cursor_index = self.text_widget.index("insert")
        line = int(cursor_index.split(".")[0])
        start = f"{line}.0"
        end = f"{line}.end"
        tags = self.text_widget.tag_names(start)
        print(tags)
        headings = ["_heading1","_heading2","_heading3","_heading4","_heading5"]
        print(mode)
        if (type == "heading"):
            for i in headings:
                if i in tags and i != mode:
                    self.text_widget.tag_remove(i, start, end)
        elif (type == "color"):
            colors = ["_green","_orange","_pink","_purple","_blue","_red","_yellow","_grey"]
            for i in colors:
                if i in colors and i != mode:
                    self.text_widget.tag_remove(i,start,end)
        if mode in tags:
            self.text_widget.tag_remove(mode, start, end)
            return
        if mode not in self.specialTagList:
            self.specialTagList.append(mode)
        #config = self.tagDemoList[mode]
        self.text_widget.tag_add(mode, start, end)

    def TagFunction(self, mode, search_function=False):
        #mode = "_Underline","_Overstrike"
        if self.text_widget.tag_ranges("sel"):
            start = "sel.first"
            end = "sel.last"
        elif self.text_widget.tag_ranges("editAble"):
            range = self.text_widget.tag_ranges("editAble")
            start = range[0]
            end = range[1]
        elif 1==1:
            cursor_index = self.text_widget.index("insert")
            line = int(cursor_index.split(".")[0])
            start = f"{line}.0"
            end = f"{line}.end"
            # print(cursor_index,line)
            pass
        else:
            messagebox.showinfo("Error", "No text selexted")
            return

        tags = self.text_widget.tag_names(start)
        if mode == "_linkText":
            text = self.text_widget.get(start, end)
            if not text:
                self.pprint("Error.....")
                return
            if mode in tags:
                if text in self.LinkDict:
                    del self.LinkDict[text]
                    self.text_widget.tag_remove(mode, start, end)
                    return
                messagebox.showinfo("Error", "Tbe link was not found")
                return
            if mode not in self.specialTagList:
                self.specialTagList.append(mode)
            Linked = search_function(wordParameter=False, caller="TagLink")
            if Linked:
                #   if text in self.LinkDict.keys():
                #       i = 0
                #       while True:
                self.LinkDict[text] = Linked
                #self.text_widget.delete(start,end)
                #self.text_widget.insert(start,text)
                self.text_widget.tag_add(mode, start, end)
                self.text_widget.see(start)
                self.pprint(self.LinkDict)
            return
        print("Tags",tags)
        if mode in tags:
            self.text_widget.tag_remove(mode, start, end)
            return
        if mode not in self.specialTagList:
            self.specialTagList.append(mode)
        #config = self.tagDemoList[mode]
        self.text_widget.tag_add(mode, start, end)
        #self.text_widget.tag_configure(mode, **config)

    def get_ranges(self, tagName="<Trial>"):
        tagList = self.text_widget.tag_names()
        if tagName in tagList:
            ranges = self.text_widget.tag_ranges(tagName)
            print()
            print("ranges")
            print()
            a = messagebox.askyesno("YesNo", "Do you want to print the list?")
            if a:
                print(tagList)
                print(ranges)
                print("self.startIndex", self.curTagStart)
                print("self.EndIndex", self.text_widget.index(self.curTagEnd))
                raise InterruptedError ## judt for debugging

    def pprint(self, text):
        messagebox.showinfo("info", text)

    def resetSpoiler(self):
        curTag = "_spoilerOn"
        offTag = "_spoilerOff"
        ranges = self.text_widget.tag_ranges(curTag)
        #tag_details = widget.tag_configure(offTag)
        for i in range(0, len(ranges), 2):
            start = ranges[i]
            end = ranges[i + 1]
            self.text_widget.tag_remove(curTag, start, end)
            self.text_widget.tag_add(offTag, start, end)

    def spoilerAlert(self, event, tagName="clickable"):
        pprint = self.pprint
        #pprint("spoiler")
        widget = event.widget
        index = widget.index(f"@{event.x},{event.y}")  # Get the index of the click
        # Get all the tags at the clicked index
        tags = widget.tag_names(index)
        if "_spoilerOn" in tags:
            curTag = "_spoilerOn"
            offTag = "_spoilerOff"
            #pprint("Executing spoiler on")
        elif "_spoilerOff" in tags:
            #pprint("Executiong spoiler off")
            offTag = "_spoilerOn"
            curTag = "_spoilerOff"
        else:
            pprint("Unexpected case")
            pprint(tags)
            return

        ranges = widget.tag_ranges(curTag)
        #tag_details = widget.tag_configure(offTag)
        for i in range(0, len(ranges), 2):
            start = ranges[i]
            end = ranges[i + 1]
            # If the clicked index is within this range, get the text
            if widget.compare(start, "<=", index) and widget.compare(index, "<", end):
                tagged_text = widget.get(start, end)
                self.text_widget.tag_remove(curTag, start, end)
                self.text_widget.tag_add(offTag, start, end)
                break

    def configureManager(self, event, mode, widget):
        pprint = self.pprint
        tag = "demo"
        if mode == "fg":
            color = event.widget.get()
            #pprint(color)
            #color = "blue"
            try:
                self.root.winfo_rgb(color)
                #pprint("Trial")
            except Exception as e:
                #pprint(e)
                return
            widget.tag_configure("demo", foreground=color)
        if mode == "bg":
            color = event.widget.get()
            #pprint(color)
            #color = "blue"
            try:
                self.root.winfo_rgb(color)
                #pprint("Trial")
            except Exception as e:
                #pprint(e)
                return
            widget.tag_configure("demo", background=color)
        if mode == "fontSize":
            value = event.widget.get()
            fontCur = widget.tag_cget(tag, "font")
            curFont = font.Font(font=fontCur)
            try:
                int(value)
            except Exception as e:
                print(e)
                #pprint()
                return
            if int(value) > 14:
                value = 14
                pprint("Setting value to 14")
            curFont.config(size=value)
            widget.tag_configure(tag, font=curFont)

    def tagCreater(self):
        if self.text_widget.tag_ranges("sel"):
            start = "sel.first"
            tags = self.text_widget.tag_names(start)
        elif self.text_widget.tag_ranges("editAble"):
            range = self.text_widget.tag_ranges("editAble")
            start = range[0]
            tags = self.text_widget.tag_names(start)
        else:
            tags = False
        pprint = self.pprint
        if tags:
            tagList = []
            for i in tags:
                if i in ["sel", "editAble"]:
                    continue
                tagList.append(i)
            pprint(tags)
            pprint(tagList)
            if len(tagList) > 0:
                self.TagCreaterCustom(tag=tagList[0])
            else:
                self.TagCreaterCustom()
        else:
            self.TagCreaterCustom()

    def get_used_tag_params_temp(self, tag_name="<Trial>", text_widget=False):
        dict = {}
        tag_config = text_widget.tag_configure(tag_name)
        used_params = {key: value[-1] for key, value in tag_config.items() if value[-1]}
        dict["config"] = used_params
        if used_params["font"]:
            curFont = text_widget.tag_cget(tag_name, "font")
            messagebox.showinfo(message=curFont)
            if curFont:
                #pprint(curFont)
                curFont = font.Font(font=curFont)
                print(curFont)
                print(curFont.cget("size"), curFont.cget("family"), "old")
        ##            curFont = font.Font(font =self.demoFont)
        ##            curFont = font.nametofont(curFont)
            print("curFont", curFont)
            used_params["font"] = (curFont.cget("family"), curFont.cget("size"))
        List = self.text_widget.tag_ranges(tag_name)
        dict["range"] = [str(index) for index in List]
        return dict

    def TagCreaterCustom(self, tag=False):
        #curFont.con = curFont.actual()
        #demoFont = curFont
        #{'family': 'roboto', 'size': 12, 'weight': 'normal', 'slant': 'roman', 'underline': 0, 'overstrike': 0}
        data_t = (
            ("size...", "width", "height"),
            (6, 65, 45),
            (7, 65, 39),
            (8, 45, 35),
            (9, 65, 30),
            (10, 30, 28),
            (11, 65, 25),
            (12, 65, 23)
        )
        def on_Focus(event):
            event.widget.delete(0, tk.END)

        def checkButton_Function(checkvar, mode):
            pprint = self.pprint
            nonlocal text_widget, megaFrame, line_height
            if mode == "code":
                if checkvar.get():
                    megaFrame.pack_forget()
                    text_widget.config(height=10, font=("helvantica", 12))
                    text_widget.delete("1.0", tk.END)

            if checkvar.get():
                if mode == "u":
                    text_widget.tag_configure("demo", underline=True)
                if mode == "o":
                    text_widget.tag_configure("demo", overstrike=True)
            else:
                if mode == "u":
                    text_widget.tag_configure("demo", underline=False)
                    #self.pprint("Turning Underline off")
                if mode == "o":
                    text_widget.tag_configure("demo", overstrike=False)

        def focusOut(event):
            nonlocal dd_menu
            dd_menu.delete(0, tk.END)

        def setCurrentFontName(i, widget):
            nonlocal text_widget
            widget.delete(0, tk.END)
            widget.insert(0, i)
            fontCur = text_widget.tag_cget("demo", "font")
            curFont = font.Font(font=fontCur)
            curFont.config(family=i)
            #nl_curFont = curFont
            text_widget.tag_configure("demo", font=curFont)

        def TnEntryBinder(event):
            nonlocal text_widget, tag
            text = event.widget.get()
            print(text)
            if text[-1] == "+" and text[-2] == "+":
                text = text[:-2]
                print(text)
                if len(text) > 3:
                    print("Valid Text")
                else:
                    print("Invalid Text")
            if text in self.tagDemoList.keys():
                event.widget.config(fg="green")
                updatingThings(text)
                tag = text
            else:
                event.widget.config(fg="black")

        def updatingThings(tag):
            nonlocal text_widget, OverstrikeVar, UnderlineVar
            pprint = self.pprint
            pprint(tag)
            TnEntry.delete(0, "end")
            TnEntry.insert(0, tag)
            curFont = self.text_widget.tag_cget(tag, "font")
            messagebox.showinfo(message=curFont)
            if curFont:
                #pprint(curFont)
                curFont = font.Font(font=curFont)
                #updaring size and family
                FsEntry.delete(0, "end")
                fnEntry.delete(0, "end")
                FsEntry.insert(0, curFont.cget("size"))
                fnEntry.insert(0, curFont.cget("family"))
                text_widget.tag_configure("demo", font=curFont)
            #updating fg and bg
            #pprint(self.text_widget.tag_cget(tag,"foreground"))
            if self.text_widget.tag_cget(tag, "foreground"):
                text_widget.tag_configure("demo", foreground=self.text_widget.tag_cget(tag, "foreground"))
                FgEntry.insert(0, self.text_widget.tag_cget(tag, "foreground"))
            if self.text_widget.tag_cget(tag, "background"):
                BgEntry.insert(0, self.text_widget.tag_cget(tag, "background"))
                text_widget.tag_configure("demo", background=self.text_widget.tag_cget(tag, "background"))
            #checking for underLine/overstrike
            if self.text_widget.tag_cget(tag, "underline"):
                UnderlineVar.set(1)
                text_widget.tag_configure("demo", underline=True)
            if self.text_widget.tag_cget(tag, "overstrike"):
                OverstrikeVar.set(1)
                text_widget.tag_configure("demo", overstrike=True)

        def on_key(event):
            nonlocal dd_menu
            #okbtn.config(state = "disabled")
            text = event.widget.get()
            dd_menu.delete(0, tk.END)
            x, y, _, _ = event.widget.bbox()
            root_x = event.widget.winfo_rootx()
            root_y = event.widget.winfo_rooty()
            dd_menu.post(root_x, root_y + 50)
            count = 0
            for i in self.availableFont:
                if text.lower() in i.lower():
                    dd_menu.add_command(label=i, command=lambda i=i: setCurrentFontName(i, event.widget))
                    count += 1
                    if count > 3:
                        break

        #creating top
        top = tk.Toplevel(self.root)
        #top.overrideredirect(True)
        top.config(highlightthickness=10, highlightbackground="black")
        #tk.Label(top, text="custom font creater", bg="grey", font=("helvetica", 6)).pack(pady=10)
        top.geometry("830x500+100+200")
        top.transient(self.root) #keep above root widget
        #Debug
        self.top = top
        top.title("Edit/cusom tag")

        #Creating TextFrame and demo text
        get = self.text_widget.cget
        my_fontStr = get("font")
        curFont = font.nametofont(self.text_widget.cget("font"))
        print(curFont)
        line_height = curFont.metrics("linespace")
        text_frame = tk.Frame(top, height=40)
        text_frame.pack(padx=30, pady=20)
        text_widget = tk.Text(text_frame,
                              bg=get("bg"),
                              fg=get("fg"),
                              font=get("font"),
                              height=3,
                              wrap="word"
                              )
        text_widget.pack()
        text_widget.insert(tk.END, "This is a demo Text..\nHere you will see apply Tag")
        text_widget.tag_configure("demo", font=curFont) #, underline = True,)#overstrike = True)
        text_widget.tag_add("demo", "2.5", "2.17")

        #Creating editable widget
        megaFrame = tk.Frame(top)
        megaFrame.pack(padx=30)
        t0 = tk.Frame(megaFrame, bg="orange")
        t0.pack()
        tl = tk.Frame(megaFrame, bg="orange")
        tl.pack(pady=20, side="left")
        t2 = tk.Frame(megaFrame, bg="grey")
        t2.pack(pady=20, side="right")

        #To
        tk.Label(t0, text="Tag Name", width=14).grid(row=0, column=1, sticky="e")
        TnEntry = tk.Entry(t0, width=14)
        TnEntry.grid(row=0, column=2)
        TnEntry.bind("<KeyRelease>", TnEntryBinder)
        #creating T2 widget subpart
        frame1 = tk.Frame(t2, bg="#D3D3D3")
        frame1.grid(row=1, column=0)
        tk.Button(frame1, text=" ", pady=3, width=10, relief="flat", bg="#D3D3D3").pack()
        tk.Button(frame1, text="reset", pady=5, width=10).pack()
        tk.Button(frame1, text=" ", pady=3, width=10, relief="flat", bg="#D3D3D3").pack()
        #tk.Button(frame1,text = "cancel",pady = 5 ,width = 10).pack(pady = 10)

        #Underline , overstrike
        frame2 = tk.Frame(t2, bg="orange")
        frame2.grid(row=2, column=0, pady=10, padx=10)
        UnderlineVar = tk.IntVar()
        OverstrikeVar = tk.IntVar()
        CodeVar = tk.IntVar()
        uCB = tk.Checkbutton(frame2, text="Underline", width=10, variable=UnderlineVar)
        uCB.pack()
        oCB = tk.Checkbutton(frame2, text="overstrike", variable=OverstrikeVar, width=10)
        oCB.pack(pady=10)
        cCB = tk.Checkbutton(frame2, text="Code mode", width=10, variable=CodeVar)
        cCB.pack()

        #Bg/Fg
        frame1 = tk.Frame(tl, bg="green")
        frame1.grid(row=1, column=0, pady=10)
        tk.Label(frame1, text="Tag Fg", width=6).grid(row=1, column=0, pady=10, padx=10)
        FgEntry = tk.Entry(frame1, width=8)
        FgEntry.grid(row=1, column=1, pady=10)
        #configureManager(self,event,mode,widget):
        tk.Label(frame1, text="Tag Bg", width=6).grid(row=2, column=0, pady=10, padx=10)
        BgEntry = tk.Entry(frame1, width=8)
        BgEntry.grid(row=2, column=1, pady=10)

        #Font
        frame2 = tk.Frame(tl, bg="orange")
        frame2.grid(row=2, column=0, pady=10, padx=10)
        tk.Label(frame2, text="Font size", width=7).grid(row=1, column=0, pady=10)
        FsEntry = tk.Entry(frame2, width=4)
        FsEntry.bind("<FocusIn>", on_Focus)
        FsEntry.insert(0, curFont["size"])
        FsEntry.grid(row=1, column=1)
        tk.Label(frame2, text="Font name", width=12).grid(row=2, column=0, columnspan=2, pady=10)
        fnEntry = tk.Entry(frame2, width=15)
        fnEntry.bind("<KeyRelease>", on_key)
        fnEntry.grid(row=3, column=0, columnspan=2)
        fnEntry.insert(0, curFont["family"])

        #BindingEverything
        #FgEntry.insert(0,"bluee")
        FgEntry.bind("<KeyRelease>", lambda event: self.configureManager(event, mode="fg", widget=text_widget))
        BgEntry.bind("<KeyRelease>", lambda event: self.configureManager(event, mode="bg", widget=text_widget))
        FsEntry.bind("<KeyRelease>", lambda event: self.configureManager(event, mode="fontSize", widget=text_widget))
        uCB.config(command=lambda: checkButton_Function(checkvar=UnderlineVar, mode="u"))
        oCB.config(command=lambda: checkButton_Function(checkvar=OverstrikeVar, mode="o"))
        cCB.config(command=lambda: checkButton_Function(checkvar=CodeVar, mode="code"))

        def ok_btn():
            nonlocal text_widget
            if tag:
                dict = self.get_used_tag_params_temp("demo", text_widget)
                messagebox.showinfo(message=dict)
                print(dict)
                #raise F
                self.text_widget.tag_configure(tag, **dict['config'])
                top.destroy()
            pass

        t3 = tk.Frame(top, padx=30)
        t3.pack()
        okbtn = tk.Button(t3, text="Make change", command=ok_btn, width=10, pady=5)
        okbtn.grid(row=1, pady=10, column=0, padx=10)
        tk.Button(t3, text="Cancel", command=top.destroy, width=10, pady=5).grid(row=1, column=1, padx=10)

        dd_menu = tk.Menu(tl, tearoff=0)

        if tag:
            pprint = self.pprint
            pprint(tag)
            updatingThings(tag)
##
##          TnEntry.insert(0,tag)
##          curFont = self.text_widget.tag_cget(tag,"font")
##          self.infobox.showinfo(message = curFont)
##          if curFont:
##              pprint(curFont)
##              curFont = font.Font(font = curFont)
##              #updaring size and family
##              FsEntry.delete(0,"end")
##              fnEntry.delete(0,"end")
##              FsEntry.insert(0,curFont.cget("size"))
##              fnEntry.insert(0,curFont.cget("family"))
##              text_widget.tag_configure("demo",font = curFont)
##          #updating fg and bg
##          pprint(self.text_widget.tag_cget(tag,"foreground"))
##          if self.text_widget.tag_cget(tag,"foreground"):
##              text_widget.tag_configure("demo",foreground = self.text_widget.tag_cget(tag,"foreground"))
##              FgEntry.insert(0,self.text_widget.tag_cget(tag,"foreground"))
##          if self.text_widget.tag_cget(tag,"background"):
##              BgEntry.insert(0,self.text_widget.tag_cget(tag,"background"))
##              text_widget.tag_configure("demo", background = self.text_widget.tag_cget(tag,"background"))
##          #checking for underLine/overstrike
##          if self.text_widget.tag_cget(tag,"underline"):
##              UnderlineVar.set(1)
##              text_widget.tag_configure("demo",underline = True)
##          if self.text_widget.tag_cget(tag,"overstrike"):
##              OverstrikeVar.set(1)
##              text_widget.tag_configure("demo",overstrike = True)