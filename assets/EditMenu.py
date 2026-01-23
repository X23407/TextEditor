import tkinter as tk
from tkinter import messagebox
from tkinter import font, colorchooser

class EditMenu:
    def __init__(self,STATE):
        self.my_text = STATE.my_text
        self.root = STATE.root
        self.fileInfo = STATE
        self.titleBar = STATE.title_bar
        self.selected = False
        self.copiedText = False
        self.range = False
        self.Tag = False
        self.availTag = False
        # temporary
        self.dd_menu = tk.Menu(self.root, tearoff=0)
        # self.dd_menu.transient(self.root)
        self.command_t = (
            ("Paste", self.paste_text),
            ("Copy", self.copy_text),
            ("Cut", self.cut_text),
            ("Select Line", self.select_entire_line),
            # ("Select_all", self.select_all),
            ("Clear", self.clear_text),
            ("More", self.more_optn)
        )
        # self.option_menu = tk.
        # for command in self.command_t:
        #   self.dd_menu.add_command(label=command[0],command = command[1])

    def updateTitleBar(self, text):
        self.titleBar.config(text=self.fileInfo.fileName + "  " + text)

    def show_recomm_db(self, event):
        # self.selected = False
        global_selection_custom = self.fileInfo.custom_dict["global_custom_selection"]
        # canceling the paste window from popup
        self.selected = False

        if not global_selection_custom:
            return
        try:
            # selected_text = event.widget.selection_get()
            cursor_index = self.my_text.index(tk.INSERT)
            x, y, _, _ = self.my_text.bbox(cursor_index)
            # Create drop down
            self.my_text.focus_set()
            # dd_menu.post(x + 150, y + 50)
            self.dd_menu.delete(0, tk.END)
            for command in self.command_t:
                self.dd_menu.add_command(label=command[0], command=command[1])
            self.dd_menu.post(x + 150, y + 50)
        except Exception:
            pass

    def more_optn(self):
        self.dd_menu.delete(0, tk.END)
        self.dd_menu.add_command(label="Select_all", command=self.select_all)
        self.dd_menu.add_command(label="line start", command=lambda: self.select_entire_line(End=False))
        self.dd_menu.add_command(label="line end", command=lambda: self.select_entire_line(start=False))
        # a = hssh
        if self.ifTagAvail():
            self.dd_menu.add_command(label="tag ranges", command=lambda: self.get_tag_ranges())
            self.dd_menu.add_command(label="copy with tag", command=lambda: self.copy_tag())
        self.dd_menu.add_command(label="Text start", command=lambda: self.select_entire_line(start="1.0", End=False))
        self.dd_menu.add_command(label="Text END", command=lambda: self.select_entire_line(start=False, End="end"))
        cursor_index = self.my_text.index(tk.INSERT)
        x, y, _, _ = self.my_text.bbox(cursor_index)
        self.my_text.focus_set()
        self.dd_menu.post(x + 150, y + 50)

    def ifTagAvail(self):
        selRange = self.my_text.tag_ranges("editAble")
        tags = self.my_text.tag_names(selRange[0])
        self.availTag = tags
        if len(tags) == 1:
            return
        if tags:
            tag = tags[0]
            # messagebox.showinfo(tags)
            ranges = self.my_text.tag_ranges(tag)
            for i in range(0, len(ranges), 2):
                start = ranges[i]
                end = ranges[i + 1]

                if self.my_text.compare(start, "<=", selRange[0]) and self.my_text.compare(selRange[0], "<", end):
                    return True

    def get_tag_ranges(self):
        selRange = self.my_text.tag_ranges("editAble")
        tags = self.my_text.tag_names(selRange[0])
        if tags:
            tag = tags[0]
            ranges = self.my_text.tag_ranges(tag)
            for i in range(0, len(ranges), 2):
                start = ranges[i]
                end = ranges[i + 1]

                if self.my_text.compare(start, "<=", selRange[0]) and self.my_text.compare(selRange[0], "<", end):
                    # tagged_text = self.my_text.get(start, end)
                    self.my_text.tag_remove("editAble", selRange[0], selRange[1])
                    self.my_text.tag_add("editAble", start, end)
        self.dd_menu.delete(0, tk.END)
        for command in self.command_t:
            self.dd_menu.add_command(label=command[0], command=command[1])

    def copy_tag(self):
        self.Tag = self.availTag
        self.pprint(self.Tag)
        self.copy_text()

    def getLineAndColumn(self, index):
        # Note: cursor_index is not defined in this scope in your original snippet
        line, column = map(int, index.split('.'))

    def select_entire_line(self, start=True, End=True):
        range_ = self.my_text.tag_ranges("editAble")
        # getLineNo Of start index
        line, column = map(int, str(range_[0]).split('.'))
        line_start = f"{line}.0"
        # getLineNo Of end index
        line, column = map(int, str(range_[1]).split('.'))
        line_end = f"{line}.end"
        # now expanding tag
        if start and End:
            # both start and end is true. (Select entire line)
            self.my_text.tag_remove("editAble", range_[0], range_[1])
            self.my_text.tag_add("editAble", line_start, line_end)
        elif start == True:
            # extend the selection to linestart
            self.my_text.tag_remove("editAble", range_[0], range_[1])
            self.my_text.tag_add("editAble", line_start, range_[1])
        elif start == "1.0":
            self.my_text.tag_remove("editAble", range_[0], range_[1])
            self.my_text.tag_add("editAble", start, range_[1])
        elif End == True:
            # extend the selection to line end
            self.my_text.tag_remove("editAble", range_[0], range_[1])
            self.my_text.tag_add("editAble", range_[0], line_end)
        elif End == "end":
            # extend the selection to line end
            self.my_text.tag_remove("editAble", range_[0], range_[1])
            self.my_text.tag_add("editAble", range_[0], End)
        self.dd_menu.delete(0, tk.END)
        for command in self.command_t:
            self.dd_menu.add_command(label=command[0], command=command[1])

    def clear_text(self):
        if self.my_text.tag_ranges("sel"):
            self.my_text.delete("sel.first", 'sel.last')
        elif self.my_text.tag_ranges("editAble"):
            range_ = self.my_text.tag_ranges("editAble")
            self.my_text.delete(range_[0], range_[1])
        else:
            messagebox.showinfo("Error", "No text is selected")

    def select_all(self):
        range_ = self.my_text.tag_ranges("editAble")
        if range_:
            if str(range_[0]) == "1.0" and str(range_[1]) == self.my_text.index(tk.END):
                self.my_text.tag_remove("editAble", "1.0", "end")
                return
        self.my_text.tag_add("editAble", "1.0", "end")
        messagebox.showinfo(message="Click again Select All to de-select")

    def copy_text_dd(self):
        range_ = self.my_text.tag_ranges("editAble")
        if not range_:
            messagebox.showinfo("Error", "No text is selected")
            messagebox.showinfo("Error", "No text is selected")
            return
        else:
            messagebox.showinfo("Error", range_)
        selected = self.my_text.get(range_[0], range_[1])
        self.selected = True
        self.root.clipboard_clear()
        self.root.clipboard_append(selected)
        self.updateTitleBar("copied" + "  " + selected[:7] + "....")

    def copy_text(self):
        selected = False
        if self.my_text.tag_ranges("sel"):
            selected = self.my_text.get("sel.first", "sel.last")
        elif self.my_text.tag_ranges("editAble"):
            range_ = self.my_text.tag_ranges("editAble")
            selected = self.my_text.get(range_[0], range_[1])
        else:
            messagebox.showinfo("Error", "No text is selected")
            return
        if selected:
            # selected = self.my_text.selection_get()
            self.selected = True
            if self.fileInfo.custom_dict["Disable system copy"]:
                self.copiedText = selected
                self.updateTitleBar("copied" + "  " + selected[:7] + "....")
                return
            self.root.clipboard_clear()
            self.root.clipboard_append(selected)
            self.updateTitleBar("copied" + "  " + selected[:7] + "....")
            self.copiedText = selected

    def undo_text(self):
        try:
            self.my_text.edit_undo()
        except Exception:
            pass

    def redo_text(self):
        try:
            self.my_text.edit_redo()
        except Exception:
            pass

    def cut_text(self):
        selected = False
        if self.my_text.tag_ranges("sel"):
            selected = self.my_text.get("sel.first", "sel.last")
            self.my_text.delete("sel.first", "sel.last")
        elif self.my_text.tag_ranges("editAble"):
            range_ = self.my_text.tag_ranges("editAble")
            selected = self.my_text.get(range_[0], range_[1])
            self.my_text.delete(range_[0], range_[1])
        else:
            messagebox.showinfo("Error", "No text is selected")
            return
        if selected:
            # Delete selected text
            self.selected = True
            if self.fileInfo.custom_dict["Disable system copy"]:
                self.copiedText = selected
                self.updateTitleBar("copied" + "  " + selected[:7] + "....")
                return
            self.root.clipboard_clear()
            self.root.clipboard_append(selected)
            self.updateTitleBar("cut" + "  " + selected[:7] + "....")
            self.copiedText = selected

    def paste_text(self):
        if self.fileInfo.custom_dict["Disable system copy"]:
            # self.copiedText = selected
            selected = self.copiedText
        else:
            selected = self.root.clipboard_get()
        ### Chceking if the text is selected or not
        if not selected:
            messagebox.showinfo("Warning","No text is copied to paste...")
        # messagebox.showinfo(1,"pasting")
        self.selected = False
        pxtn = self.my_text.index('insert')
        if self.my_text.tag_ranges("sel"):
            if self.my_text.selection_get() != selected:
                self.my_text.delete('sel.first', 'sel.last')
                self.my_text.insert(pxtn, selected)
                # if self.tag
        elif self.my_text.tag_ranges("editAble"):
            range_ = self.my_text.tag_ranges("editAble")
            self.my_text.delete(range_[0], range_[1])
            self.my_text.insert(pxtn, selected)
        else:
            self.my_text.insert(pxtn, selected)
        if self.Tag:
            for i in self.Tag:
                self.my_text.tag_add(i, pxtn, f"{pxtn} + {len(selected)}c")
            self.Tag = False
        self.updateTitleBar("Pasted" + "  " + selected[:7] + "....")

    def pprint(self, text):
        messagebox.showinfo("Msg", text)

    def cancel_selection(self):
        self.selected = False

    def paste_it(self, event):
        if not self.selected:
            return
        paste_menu = self.dd_menu
        paste_menu.delete(0, tk.END)
        paste_menu.add_command(label="paste", command=self.paste_text)
        paste_menu.add_command(label="cancel", command=self.cancel_selection)
        try:
            cursor_index = event.widget.index(tk.INSERT)
            x, y, _, _ = event.widget.bbox(cursor_index)
            # Create drop down
            # event.widget.focus_set()
            paste_menu.post(x + 150, y + 50)
        except Exception:
            messagebox.showinfo("Error", "No text is selected")
            return
        return

    def get_current_sel(self, event):
        self.range = self.my_text.tag_ranges("sel")

    def replacingActualSelWithEditAble(self, event):
        if self.range:
            self.my_text.tag_config("editAble", foreground="red", background="orange", underline=True)
            self.my_text.tag_add("editAble", self.range[0], self.range[1])
            self.show_recomm_db(event)
        return


class FormatMenuFunctions:
    def __init__(self, text_widget, root, fileManager):
        self.my_text = text_widget
        self.root = root
        self.availableFont = [
            'System', 'Terminal', 'Fixedsys', 'Modern', 'Roman', 'Script', 'Courier', 'MS Serif', 'MS Sans Serif', 'Small Fonts', 
            'ROG Fonts', '8514oem', 'Marlett', 'Arial', 'Arabic Transparent', 'Arial Baltic', 'Arial CE', 'Arial CYR', 'Arial Greek', 
            'Arial TUR', 'Arial Black', 'Bahnschrift Light', 'Bahnschrift SemiLight', 'Bahnschrift', 'Bahnschrift SemiBold', 
            'Bahnschrift Light SemiCondensed', 'Bahnschrift SemiLight SemiConde', 'Bahnschrift SemiCondensed', 'Bahnschrift SemiBold SemiConden', 
            'Bahnschrift Light Condensed', 'Bahnschrift SemiLight Condensed', 'Bahnschrift Condensed', 'Bahnschrift SemiBold Condensed', 
            'Calibri', 'Calibri Light', 'Cambria', 'Cambria Math', 'Candara', 'Candara Light', 'Comic Sans MS', 'Consolas', 'Constantia', 
            'Corbel', 'Corbel Light', 'Courier New', 'Courier New Baltic', 'Courier New CE', 'Courier New CYR', 'Courier New Greek', 
            'Courier New TUR', 'Ebrima', 'Franklin Gothic Medium', 'Gabriola', 'Gadugi', 'Georgia', 'Impact', 'Ink Free', 'Javanese Text', 
            'Leelawadee UI', 'Leelawadee UI Semilight', 'Lucida Console', 'Lucida Sans Unicode', 'Malgun Gothic', '@Malgun Gothic', 
            'Malgun Gothic Semilight', '@Malgun Gothic Semilight', 'Microsoft Himalaya', 'Microsoft JhengHei', '@Microsoft JhengHei', 
            'Microsoft JhengHei UI', '@Microsoft JhengHei UI', 'Microsoft JhengHei Light', '@Microsoft JhengHei Light', 
            'Microsoft JhengHei UI Light', '@Microsoft JhengHei UI Light', 'Microsoft New Tai Lue', 'Microsoft PhagsPa', 
            'Microsoft Sans Serif', 'Microsoft Tai Le', 'Microsoft YaHei', '@Microsoft YaHei', 'Microsoft YaHei UI', '@Microsoft YaHei UI', 
            'Microsoft YaHei Light', '@Microsoft YaHei Light', 'Microsoft YaHei UI Light', '@Microsoft YaHei UI Light', 'Microsoft Yi Baiti', 
            'MingLiU-ExtB', '@MingLiU-ExtB', 'PMingLiU-ExtB', '@PMingLiU-ExtB', 'MingLiU_HKSCS-ExtB', '@MingLiU_HKSCS-ExtB', 
            'MingLiU_MSCS-ExtB', '@MingLiU_MSCS-ExtB', 'Mongolian Baiti', 'MS Gothic', '@MS Gothic', 'MS UI Gothic', '@MS UI Gothic', 
            'MS PGothic', '@MS PGothic', 'MV Boli', 'Myanmar Text', 'Nirmala UI', 'Nirmala UI Semilight', 'Nirmala Text', 
            'Nirmala Text Semilight', 'Palatino Linotype', 'Sans Serif Collection', 'Segoe Fluent Icons', 'Segoe MDL2 Assets', 
            'Segoe Print', 'Segoe Script', 'Segoe UI', 'Segoe UI Black', 'Segoe UI Emoji', 'Segoe UI Historic', 'Segoe UI Light', 
            'Segoe UI Semibold', 'Segoe UI Semilight', 'Segoe UI Symbol', 'Segoe UI Variable Small Light', 'Segoe UI Variable Small Semilig', 
            'Segoe UI Variable Small', 'Segoe UI Variable Small Semibol', 'Segoe UI Variable Text Light', 'Segoe UI Variable Text Semiligh', 
            'Segoe UI Variable Text', 'Segoe UI Variable Text Semibold', 'Segoe UI Variable Display Light', 'Segoe UI Variable Display Semil', 
            'Segoe UI Variable Display', 'Segoe UI Variable Display Semib', 'SimSun', '@SimSun', 'NSimSun', '@NSimSun', 'SimSun-ExtB', 
            '@SimSun-ExtB', 'Sitka Small', 'Sitka Small Semibold', 'Sitka Text', 'Sitka Text Semibold', 'Sitka Subheading', 
            'Sitka Subheading Semibold', 'Sitka Heading', 'Sitka Heading Semibold', 'Sitka Display', 'Sitka Display Semibold', 
            'Sitka Banner', 'Sitka Banner Semibold', 'Sylfaen', 'Symbol', 'Tahoma', 'Times New Roman', 'Times New Roman Baltic', 
            'Times New Roman CE', 'Times New Roman CYR', 'Times New Roman Greek', 'Times New Roman TUR', 'Trebuchet MS', 'Verdana', 
            'Webdings', 'Wingdings', 'Yu Gothic', '@Yu Gothic', 'Yu Gothic UI', '@Yu Gothic UI', 'Yu Gothic UI Semibold', 
            '@Yu Gothic UI Semibold', 'Yu Gothic Light', '@Yu Gothic Light', 'Yu Gothic UI Light', '@Yu Gothic UI Light', 'Yu Gothic Medium', 
            '@Yu Gothic Medium', 'Yu Gothic UI Semilight', '@Yu Gothic UI Semilight', 'Aparajita', 'Kokila', 'Mangal', 'Sanskrit Text', 
            'Utsaah', 'SimSun-ExtG', '@SimSun-ExtG', 'Agency FB', 'Algerian', 'Arial Narrow', 'Arial Rounded MT Bold', 'Baskerville Old Face', 
            'Bauhaus 93', 'Bell MT', 'Berlin Sans FB', 'Berlin Sans FB Demi', 'Bernard MT Condensed', 'Blackadder ITC', 'Bodoni MT', 
            'Bodoni MT Black', 'Bodoni MT Condensed', 'Bodoni MT Poster Compressed', 'Book Antiqua', 'Bookman Old Style', 'Bookshelf Symbol 7', 
            'Bradley Hand ITC', 'Britannic Bold', 'Broadway', 'Brush Script MT', 'Californian FB', 'Calisto MT', 'Castellar', 'Centaur', 
            'Century', 'Century Gothic', 'Century Schoolbook', 'Chiller', 'Colonna MT', 'Cooper Black', 'Copperplate Gothic Bold', 
            'Copperplate Gothic Light', 'Curlz MT', 'Dubai', 'Dubai Light', 'Dubai Medium', 'Edwardian Script ITC', 'Elephant', 'Engravers MT', 
            'Eras Bold ITC', 'Eras Demi ITC', 'Eras Light ITC', 'Eras Medium ITC', 'Felix Titling', 'Footlight MT Light', 'Forte', 
            'Franklin Gothic Book', 'Franklin Gothic Demi', 'Franklin Gothic Demi Cond', 'Franklin Gothic Heavy', 'Franklin Gothic Medium Cond', 
            'Freestyle Script', 'French Script MT', 'FZShuTi', '@FZShuTi', 'FZYaoTi', '@FZYaoTi', 'Garamond', 'Gigi', 'Gill Sans MT', 
            'Gill Sans MT Condensed', 'Gill Sans MT Ext Condensed Bold', 'Gill Sans Ultra Bold', 'Gill Sans Ultra Bold Condensed', 
            'Gloucester MT Extra Condensed', 'Goudy Old Style', 'Goudy Stout', 'Haettenschweiler', 'Harlow Solid Italic', 'Harrington', 
            'High Tower Text', 'Imprint MT Shadow', 'Informal Roman', 'Jokerman', 'Juice ITC', 'Kristen ITC', 'Kunstler Script', 'LiSu', '@LiSu', 
            'Lucida Bright', 'Lucida Calligraphy', 'Lucida Fax', 'Lucida Handwriting', 'Lucida Sans', 'Lucida Sans Typewriter', 'Magneto', 
            'Maiandra GD', 'Matura MT Script Capitals', 'Mistral', 'Modern No. 20', 'Monotype Corsiva', 'MS Outlook', 'MS Reference Sans Serif', 
            'MS Reference Specialty', 'MT Extra', 'Niagara Engraved', 'Niagara Solid', 'OCR A Extended', 'Old English Text MT', 'Onyx', 
            'Palace Script MT', 'Papyrus', 'Parchment', 'Perpetua', 'Perpetua Titling MT', 'Playbill', 'Poor Richard', 'Pristina', 'Rage Italic', 
            'Ravie', 'Rockwell', 'Rockwell Condensed', 'Rockwell Extra Bold', 'Script MT Bold', 'Showcard Gothic', 'Snap ITC', 'STCaiyun', 
            '@STCaiyun', 'Stencil', 'STFangsong', '@STFangsong', 'STHupo', '@STHupo', 'STKaiti', '@STKaiti', 'STLiti', '@STLiti', 'STSong', 
            '@STSong', 'STXihei', '@STXihei', 'STXingkai', '@STXingkai', 'STXinwei', '@STXinwei', 'STZhongsong', '@STZhongsong', 
            'Tempus Sans ITC', 'Tw Cen MT', 'Tw Cen MT Condensed', 'Tw Cen MT Condensed Extra Bold', 'Viner Hand ITC', 'Vivaldi', 
            'Vladimir Script', 'Wide Latin', 'Wingdings 2', 'Wingdings 3', 'YouYuan', '@YouYuan', 'DejaVu Sans', 'DejaVu Sans Mono', 
            'DejaVu Serif', 'Cascadia Code ExtraLight', 'Cascadia Code Light', 'Cascadia Code SemiLight', 'Cascadia Code', 
            'Cascadia Code SemiBold', 'Cascadia Mono ExtraLight', 'Cascadia Mono Light', 'Cascadia Mono SemiLight', 'Cascadia Mono', 
            'Cascadia Mono SemiBold'
        ]
        # self.availableFont = ["vertical time light","Noto sariff gujrati",'Coming Soon','Source Sans Pro SemiBold','Cutive Mono','Dancing Script','Carrois Gothic SC']
        self.fileManager = fileManager

    def font_size_changer(self):
        curFont = font.nametofont(self.my_text.cget("font"))
        # curFont.con = curFont.actual()
        demoFont = curFont
        # {'family': 'roboto', 'size': 12, 'weight': 'normal', 'slant': 'roman', 'underline': 0, 'overstrike': 0}
        data_t = (
            ("size...", "width", "height"),
            (6, 65, 45),
            (7, 65, 39),
            (8, 45, 35),
            (9, 65, 30),
            (10, 30, 28),
            (11, 65, 25),
            (12, 65, 23),
            (13, 65, 23),
            (14, 65, 23)
        )

        def on_Focus(event):
            event.widget.delete(0, tk.END)

        def focusOut(event):
            nonlocal dd_menu
            dd_menu.delete(0, tk.END)

        def setCurrentFontName(i, widget):
            nonlocal okbtn
            widget.delete(0, tk.END)
            widget.insert(0, i)
            # demoFont["family"] = i
            okbtn.config(state="normal")
            # self.my_text.config(font= demoFont)

        def on_key(event):
            nonlocal dd_menu, okbtn
            okbtn.config(state="disabled")
            text = event.widget.get()
            dd_menu.delete(0, tk.END)
            x, y, _, _ = event.widget.bbox()
            root_x = event.widget.winfo_rootx()
            root_y = event.widget.winfo_rooty()
            # dd_menu.post(root_x , root_y)

            print(root_x, root_y)
            # dd_menu.add_command(label= self.availableFont[0])
            # dd_menu.post(0,0)
            count = 0
            for i in self.availableFont:
                if text.lower() in i.lower():
                    dd_menu.add_command(label=i, command=lambda i=i: setCurrentFontName(i, event.widget))
                    count += 1
                    if count > 3:
                        break
            dd_menu.post(root_x, root_y + 20)
            # dd_menu.grab_release()
            event.widget.after(1, event.widget.focus_set())

            # if len(event.get()) > 0:
            #   e.config(bg="white")

        top = tk.Toplevel(self.root)
        # top.overrideredirect(True)
        top.config(highlightthickness=10, highlightbackground="black")
        top.title("Change font size")
        # tk.Label(top, text="Change font size", bg="grey", font=("helvetica", 6)).pack(pady=10)
        top.geometry("250x250+100+200")
        tl = tk.Frame(top)
        tl.pack(padx=30, pady=20)
        e = tk.Entry(tl, width=5)
        # e.bind("<KeyRelease>", on_key)
        e.bind("<FocusIn>", on_Focus)
        e.insert(0, curFont["size"])
        e.grid(row=2, column=1)
        tk.Label(tl, text="Font size", width=7).grid(row=2, column=0, pady=10)
        tk.Label(tl, text="Font name", width=12).grid(row=3, column=0, columnspan=2, pady=10)
        fontNameEntry = tk.Entry(tl, width=15)
        fontNameEntry.bind("<KeyRelease>", on_key)
        fontNameEntry.grid(row=4, column=0, columnspan=2)
        # fontNameEntry.bind("<FocusIn>",on_Focus)
        # fontNameEntry.bind("<FocusOut>",focusOut)
        fontNameEntry.insert(0, curFont["family"])
        dd_menu = tk.Menu(tl, tearoff=0)
        # dd_menu.add_command(label= self.availableFont[0])
        # dd_menu.post(0,0)

        def ok_btn():
            nonlocal fontNameEntry, e
            newFamily = fontNameEntry.get()
            curFont.configure(size=e.get(), family=newFamily)
            self.my_text.config(font=curFont)
            top.destroy()
            return
            # Unreachable code from original snippet preserved below for structure
            for data in data_t:
                if str(data[0]) == e.get():
                    newFamily = fontNameEntry.get()
                    # newFamily = newFamily.strip()
                    messagebox.showinfo(1, newFamily)
                    # newFamily = 'Cutive Mono'
                    # self.my_text.config(width=data[1], height=data[2])
                    curFont.configure(size=e.get(), family=newFamily)
                    if self.fileManager.custom_dict["editor mode"]:
                        self.my_text.config(height=int(19 / 30 * data[2]))
                    self.my_text.config(font=curFont)
                    font_ = self.my_text.cget("font")
                    print(font_)
                    top.destroy()
                    return
            e.config(bg="red", fg="green")
            e.delete(0, tk.END)
            e.insert(0, "ERROR")

        okbtn = tk.Button(tl, text="Make change", command=ok_btn, width=14, pady=5)
        okbtn.grid(columnspan=2, pady=10)
        tk.Button(tl, text="Cancel", command=top.destroy, width=14, pady=5).grid(columnspan=2)

    # def change_bg_w(self):
    #    my_color = colorchooser.askcolor()[1]
    #    self.my_text.config(bg=my_color)

    # def change_fg_w(self):
    #    my_color = colorchooser.askcolor()[1]
    #    self.my_text.config(fg=my_color)

    def color_chooser(self, mode="bg"):
        text_color = self.my_text.cget(mode)

        def color_return(color):
            if mode == 'bg':
                self.my_text.config(bg=color)
                if color in ["#000000", "#121212"]:
                    self.my_text.config(insertbackground="white")
            else:
                self.my_text.config(fg=color)
            return

        def cancel():
            if mode == 'bg':
                self.my_text.config(bg=text_color)
            else:
                self.my_text.config(fg=text_color)
            top.destroy()

        def ok_btn():
            top.destroy()
            if mode == 'bg':
                self.color_chooser(mode="fg")
            else:
                self.color_chooser(mode="bg")

        top = tk.Toplevel(self.root)
        top.overrideredirect(True)
        top.config(highlightthickness=10, highlightbackground="black")
        tk.Label(top, text=f"Choose {mode} color", bg="grey", font=("helvetica", 6)).pack(pady=10)
        top.geometry("600x800+100+200")
        my_frame = tk.Frame(top)
        my_frame.pack(padx=30, pady=20)

        color_option = (
            ("Black", "#000000"),
            ("White", "#FFFFFF"),
            ("Red", "#FF0000"),
            ("Green", "#00FF00"),
            ("Blue", "#0000FF"),
            ("Yellow", "#FFFF00"),
            ("Magenta", "#FF00FF"),
            ("Cyan", "#00FFFF"),
            ("Gray", "#808080"),
            ("Dark Green", "#006400"),
            ("Orange", "#FFA500"),
            ("grey", "#121212")
        )

        tracker = 0
        for color in color_option:
            row = tracker % 4
            column = tracker // 4
            tk.Button(my_frame, width=1, bg=color[1], command=lambda i=color[1]: color_return(i)).grid(row=row, column=column, padx=10, pady=5)
            tracker += 1

        tk.Button(my_frame, text="Apply", width=13, pady=5, command=top.destroy).grid(row=98, column=0, columnspan=3, pady=10)
        next_btn = tk.Button(my_frame, text="Next", width=13, pady=5, command=ok_btn)
        next_btn.grid(row=99, column=0, columnspan=3, pady=10)
        tk.Button(my_frame, text="Cancel", width=13, pady=5, command=cancel).grid(row=100, column=0, columnspan=3)

        if mode == 'fg':
            next_btn.config(text="Previous")

    def change_color(self):
        if self.my_text.tag_ranges("sel"):
            # self.color_chooser('a')
            my_color = colorchooser.askcolor()[1]
            bold_font = font.Font(self.my_text, self.my_text.cget('font'))
            tag = f"<<{my_color}>>"
            current_tag = self.my_text.tag_names("sel.first")
            self.my_text.tag_configure(tag, font=bold_font, foreground=my_color)
            if tag in current_tag:
                self.my_text.tag_remove(tag, "sel.first", "sel.last")
            else:
                self.my_text.tag_add(tag, "sel.first", "sel.last")
        else:
            messagebox.showinfo("Info", "No text selected")


class ViewMenuFunctions:
    def __init__(self, text_widget, root, hor_scroll, title_bar, text_scroll, fileManager, root_frame, my_frame):
        self.my_text = text_widget
        self.root = root
        self.hor_scroll = hor_scroll
        self.title_bar = title_bar
        self.ver_scroll = text_scroll
        self.hor_scroll_indicater = False
        self.editor_mode = False
        self.ver_scroll_indicater = True
        self.endFnEditor = False
        self.fileManager = fileManager
        self.root_frame = root_frame
        self.my_frame = my_frame

    def color_manager(self):
        if self.fileManager.custom_dict["dark mode"]:
            self.title_bar_bg = bg = "#1C1C1C"
        else:
            self.title_bar_color = "#D9D9D9"

    def text_widget_size_manager(self):
        # print(f)
        data_t = (
            ("size...", "width", "height"),
            (6, 65, 45),
            (7, 65, 39),
            (8, 45, 35),
            (9, 19, 30),
            (10, 30, 28),
            (11, 65, 25),
            (12, 65, 23),
            (13, 65, 23),
            (14, 65, 23)
        )
        if self.editor_mode:
            self.my_frame.config(height=2050)
            self.editor_mode = False
        else:
            self.my_frame.config(height=1200)
            self.editor_mode = True

    def scroll_bar_vertical(self):
        if self.hor_scroll_indicater:
            self.hor_scroll.pack_forget()  # Hide the scrollbar
            self.my_text.config(xscrollcommand=None, wrap="word")  # Remove xscrollcommand
            self.hor_scroll_indicater = False
            self.root_frame.config(height=2050)
        else:
            self.my_text.config(xscrollcommand=self.hor_scroll.set, wrap="none")
            self.root_frame.config(height=2010)
            self.hor_scroll.pack(side='bottom', fill='x')

            self.hor_scroll_indicater = True

    def scroll_bar_horizontal(self):
        data_t = (
            ("size...", "width", "height"),
            (6, 65, 45),
            (7, 65, 39),
            (8, 45, 35),
            (9, 39, 30),
            (10, 30, 28),
            (11, 65, 25),
            (12, 65, 23)
        )
        if self.ver_scroll_indicater:
            self.ver_scroll.pack_forget()  # Hide the scrollbar
            self.my_text.config(yscrollcommand=None)  # Remove xscrollcommand
            self.ver_scroll_indicater = False
        else:
            # font = self.my_text.cget("font")
            # font = font.split(" ")
            # curFont = font.nametofont(self.my_text.cget("#font"))
            # curFont = curFont.actual()
            # size = curFont["size"]
            # for i in data_t:
            #     if i[0] == int(size):
            #       self.my_text.config(width = i[1])
            # self.my_text.pack_forget()
            # self.my_text.pack()
            self.ver_scroll.pack(side="right", fill="y")
            self.my_text.config(yscrollcommand=self.ver_scroll.set)
            self.ver_scroll_indicater = True

    def reading_mode(self):
        current_state = self.my_text.cget("state")
        if current_state == "normal":
            self.my_text.config(state="disable")
            name = self.title_bar.cget("text")
            self.title_bar.config(text=name + " (Read-only)", bg="green")
        else:
            self.my_text.config(state="normal")
            name = self.title_bar.cget("text")
            name = list(name)
            while name[-1] != " ":
                name.pop(-1)
            name = "".join(name)
            self.title_bar.config(text=name, bg=self.title_bar_bg)

    def fullScreen(self):
        self.my_frame.config(height=2050)
        return
        self.my_text.config(width=65, height=39)
        return
        current_state = self.my_text.cget("state")
        if current_state == "normal":
            self.my_text.config(state="disable")
            name = self.title_bar.cget("text")
            self.title_bar.config(text=name + " (Read-only)", bg="green")
        else:
            self.my_text.config(state="normal")
            name = self.title_bar.cget("text")
            name = list(name)
            while name[-1] != " ":
                name.pop(-1)
            name = "".join(name)
            self.title_bar.config(text=name, bg=self.title_bar_bg)