import tkinter as tk
from tkinter import messagebox

key_list_default = {
    "name": "Deafult",
    "Keyword 1": ["Keyword 1", "red", "green"],
    "Keyword 2": ["Keyword 2", "red", "None"],
    "Keyword 3": ["Keyword 3", "red", "black"],
    "bg": ["bg", "Not App.", "white"],
    "fg": ["fg", "red", "Not App."],
    "headline 1.an": ["headline 1.an", "red", "black"],
    "#quote": ["#quote", "pink", "None"],
    "headline a.an": ["headline a.an", "red", "grey"],
    "@apple": ["@apple", "red", "orange"],
    "#apple": ["#apple", "grey", "orange"],
    "date": ["date", "red", "orange"],
    "key_word_1": ["apple", "banana", "orange"],
    "key_word_2": ["yatish"],
    "name_list": []
}


class ColorProvider:
    def __init__(self,STATE):
        self.fileInfo = STATE
        self.root = STATE.root
        self.my_text = STATE.my_text
        self.temp_dict = False
        self.quote = False
        self.customDict = STATE.custom_dict

        self.quotationDict = {
            '"': '"',
            "{": "}",
            "<": ">",
            "[": "]",
            "(": ")",
        }

    def update_temp_dict(self, new_temp_dict):
        self.temp_dict = new_temp_dict

    def key_highligthter(self):
        self.tagClear()
        text = str(self.my_text.get("1.0", tk.END))
        lines = text.splitlines()

        for index, line in enumerate(lines):
            line_no = index + 1
            self.highlighter(line, line_no)

        self.key_word_highligter()
        self.quote_highlighter()
        self.bracket_highlighter()

    def tagClear(self):
        for tag in self.my_text.tag_names():
            self.my_text.tag_delete(tag)

    def quote_highlighter(self):
        start = "1.0"
        phrase = '"""'
        color = self.temp_dict["#quote"]
        tag = "<quote>"

        while True:
            start = self.my_text.search(phrase, start, stopindex=tk.END, nocase=True)
            if not start:
                break

            start_temp = f"{start}+{len(phrase)}c"
            end = self.my_text.search(phrase, start_temp, stopindex=tk.END, nocase=True)
            if not end:
                break

            self.my_text.tag_add(tag, start_temp, end)
            self.my_text.tag_configure(tag, foreground=color[1])

            if color[2].lower() != "none":
                self.my_text.tag_configure(tag, background=color[2])

            start = f"{end}+{len(phrase)}c"

    def bracket_highlighter(self):
        start = "1.0"
        phrase = "((("
        tag = "<quotre>"

        while True:
            start = self.my_text.search(phrase, start, stopindex=tk.END, nocase=True)
            if not start:
                break

            start_temp = f"{start}+3c"
            end = self.my_text.search(")))", start_temp, stopindex=tk.END, nocase=True)
            if not end:
                break

            end_temp = f"{end}+3c"
            self.my_text.tag_add(tag, start, end_temp)
            self.my_text.tag_configure(tag, font=("TimesNewRoman", 5))
            start = end_temp

    def key_word_highligter(self):
        line_no = 1

        for word in self.temp_dict["key_word_1"]:
            self.core_highlighter_(word, line_no, self.temp_dict["Keyword 1"])

        for word in self.temp_dict["key_word_2"]:
            self.core_highlighter_(word, line_no, self.temp_dict["Keyword 2"], NoCase=False)

        self.core_highlighter_('"""', line_no, ["apple", "#C71585", "None"])

    def highlighter(self, line, line_no):
        word_list = line.strip().split(" ")

        for word in word_list:
            if len(word) < 2:
                continue

            if word == word_list[0]:
                if word[0].isdigit():
                    word_temp = word
                    while word_temp and word_temp[0].isdigit():
                        word_temp = word_temp[1:]
                    if word_temp.startswith("."):
                        self.core_highlighter_(word, line_no, self.temp_dict["headline 1.an"])
                        continue

                elif word[0].islower() and word[1] == ".":
                    self.core_highlighter_(word, line_no, self.temp_dict["headline a.an"])
                    continue

            if len(word) > 5 and word.startswith("(") and word[1].isdigit():
                self.core_highlighter_(word, line_no, self.temp_dict["date"])

            if self.customDict["Ignore (){}<> coloring"]:
                if word[0] in self.quotationDict:
                    word = word[1:]
                if word and word[-1] in self.quotationDict.values():
                    word = word[:-1]

            if word.startswith("#"):
                self.core_highlighter_(word, line_no, self.temp_dict["#apple"])
            elif word.startswith("@"):
                self.core_highlighter_(word, line_no, self.temp_dict["@apple"])

    def core_highlighter_(self, phrase, line_no, color, NoCase=True):
        tag = color[0]
        start = f"{line_no}.0"

        while True:
            start = self.my_text.search(phrase, start, stopindex=tk.END, nocase=NoCase)
            if not start:
                break

            end = f"{start}+{len(phrase)}c"
            self.my_text.tag_add(tag, start, end)
            self.my_text.tag_configure(tag, foreground=color[1])

            if color[2].lower() != "none":
                self.my_text.tag_configure(tag, background=color[2])

            start = end
