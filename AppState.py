import os
import json
from tkinter import messagebox

dict_temp_light = {
    "name": "Deafult",
    "Keyword 1": ["Keyword 1", "red", "None"],
    "Keyword 2": ["Keyword 2", "red", "black"],
    "Keyword 3": ["Keyword 3", "red", "black"],
    "headline 1.an": ["headline 1.an", "green", "none"],
    "headline a.an": ["headline a.an", "lime", "none"],
    "@apple": ["@apple", "cyan", "None"],
    "#apple": ["#apple", "grey", "none"],
    "#quote" : ["#quote","pink","None"],
    "date": ["date", "yellow", "orange"],
    "key_word_1": [],
    "key_word_2": [],
    "name_list": []
}

dict_temp_dark = {
    "name": "Deafult_dark",
    "Keyword 1": ["Keyword 1", "red", "None"],
    "Keyword 2": ["Keyword 2", "red", "yellow"],
    "Keyword 3": ["Keyword 3", "red", "black"],
    "headline 1.an": ["headline 1.an", "#F0F0F0", "none"],
    "headline a.an": ["headline a.an", "orange", "none"],
    "@apple": ["@apple", "cyan", "None"],
    "#apple": ["#apple", "grey", "none"],
    "#quote" : ["#quote","pink","None"],
    "date": ["date", "yellow", "None"],
    "key_word_1": [],
    "key_word_2": [],
    "name_list": []
}


class AppState:
    def __init__(self):
        ### version naming and metadata
        self.currentVersion = "2.0"
        self.separator = "\n\n[[[<<<EndOfSetting>>>]]]\n\n"
        self.currentDir = os.getcwd()
        self.fp = "1.7alpha.json"
        self.mega = self.opener(self.fp, type="Dict")

        self.custom_dict_default = {}
        self.custom_dict = self.custom_dict_default
        self.recent_files = self.mega[1] if len(self.mega) > 1 else []
        self.recent_folder = self.mega[2] if len(self.mega) > 2 else [] ## [folder_name,last_file_open]

        ### open file instance
        self.helpList = {}
        self.shortcutDict = False
        self.inFileInfo = False
        self.fileSaved = False
        self.fileName = False
        self.filePath = False
        self.fontCustom = False
        self.TagDict = {}
        self.temp_dict = False

        ## Encryption and decryption Handling
        self.encryptDict = {}
        self.decryptDict = {}
        self.encryptionPassword = False

        ### default data
        self.inFileInfoDefault = {
            "Encode": False,
            "LastCursorLoc": "1.0",
            "Version": self.currentVersion,
            "LastOpenOn": "18-05-2027",
            "backUp": [False, False]
        }

        self.fontCustomDefault = {
            "CustomTheme": False,
            "font": {"Family": "helvantica", "fontSize": 16}
        }

        self.newOnThisDevice = False
        self.title_bar_color = False
        self.fontCustom = self.fontCustomDefault

        self.system_data = {
            "lastOpenFile": False,
            "LastIndex": False,
            "LastFileOpenTime": False,
            "LastOpenFileDir": False,
            "LastSaveFileDir": False,
            "Clipboard": [],
            "LastAccountName": ["UserName", "Password"],
            "systemDefaultTheme": "dark_mode",
            "permaCapOn": True,
        }
        self.custom_dict_default = {
            "global_custom_line": True,
            "global_custom_selection": True,
            "Key word heighliter": True,
            "Grammer assistance": True,
            "short cut support": True,
            "global_trial_Autosave": True,
            "Open Last opened File": True,
            "sub line capitalisation": False,
            "dark mode": True,
            "editor mode": False,
            "Ignore (){}<> coloring": False,
            "Show Debug File": False,
            #NewBatch
            "AutoComplete" : True,
            "WordSuggestion" : False,
            "AutoBracketComplete" : True,
            "PersonalShortcut" : True,
            "Disable system copy" : False,
        }

        ### injected managers
        self.em = None
        self.fm = None
        self.cp = None
        self.my_text = None
        self.root = None
        self.title_bar = None
        self.status_bar = None
    

        self.decodedCorectly = False

    def reset_setting(self):
        self.temp_dict = False
        self.inFileInfo = False
        self.newOnThisDevice = False
        self.decodedCorectly = False
        self.encryptDict = False
        self.decryptDict = False

    def new_file_default(self):
        self.reset_setting()
        self.inFileInfo = self.inFileInfoDefault
        self.filePath = False

        if self.custom_dict.get("dark mode"):
            self.temp_dict = dict_temp_dark
        else:
            self.temp_dict = dict_temp_light

        self.helpList = []
        self.shortcutDict = {
            "pkmn": "PoKeMoN",
            "ini": "Initial",
            "cry": "Cristalilisation"
        }
        self.TagDict = {}
        self.fontCustom = self.fontCustomDefault

    def update_custom_dict(self, new_custom_dict):
        self.mega[0] = new_custom_dict
        self.dumper(self.mega)
    
    def update_recent_folder(self,folder = False,file = False):
        if not folder:
            self.mega[1] = self.recent_folder
            self.dumper(self.mega)
            return
        del_index = None
        for index, item in enumerate(self.recent_folder):
            if item[0] == folder:
                del_index = index

        if del_index is not None:
            self.recent_folder.pop(del_index)

        # flag = self.custom_dict.get("Open Last opened File", False)
        self.recent_folder.insert(0, [folder, file])

        self.recent_folder = self.recent_folder[:15]
        self.mega[2] = self.recent_folder
        self.dumper(self.mega)

    def update_recent_files(self, text_file=False):
        if not text_file:
            self.mega[1] = self.recent_files
            self.dumper(self.mega)
            return

        del_index = None
        for index, item in enumerate(self.recent_files):
            item[1] = False
            if item[0] == text_file:
                del_index = index

        if del_index is not None:
            self.recent_files.pop(del_index)

        flag = self.custom_dict.get("Open Last opened File", False)
        self.recent_files.insert(0, [text_file, flag])

        self.recent_files = self.recent_files[:15]
        self.mega[1] = self.recent_files
        self.dumper(self.mega)

    def tempDictUpdate2_0(self):
        ver = self.inFileInfo.get("Version")
        if ver == self.currentVersion:
            return

        self.temp_dict.pop("bg", None)
        self.temp_dict.pop("fg", None)

        self.inFileInfo["LastCursorLoc"] = False
        self.inFileInfo["LastOpenOn"] = "18-05-2027"
        self.inFileInfo["backUp"] = [False, False]
        self.inFileInfo["Version"] = self.currentVersion

        self.inFileInfo.pop("sampleText", None)
        self.inFileInfo.pop("EncryptedText", None)

    def encoderCore(self, text, bigDict):
        nText = ""
        for ch in text:
            nText += bigDict.get(ch, ch)
        return nText

    def ListEncoder(self, List, bigDict):
        return [self.encoderCore(i, bigDict) for i in List]

    def DictEncoder(self, dic, bigDict):
        return {
            self.encoderCore(k, bigDict): self.encoderCore(v, bigDict)
            for k, v in dic.items()
        }

    def dumper(self, List):
        os.chdir(self.currentDir)
        with open(self.fp, "w") as f:
            json.dump(List, f)

    def opener(self, fp="my_key.json", type=""):
        try:
            with open(fp, "r") as f:
                return json.load(f)
        except Exception:
            return {} if type == "Dict" else []

    def contentSettler(self, settingDict):
        """Setting Dict format = {
        "custom_dict" : {},
        "temp_dict" : {},
        "inFileDict" : {},
        "helpList" : [],
        "shortcutDict" : {},
        "TagDict" : {},
        }"""
        try:
            self.custom_dict = settingDict["custom_dict"]
            self.fileSaved = True
        except KeyError:
            messagebox.showinfo(2, "Some Error occur at handling Custom_dict")
            self.custom_dict = self.custom_dict_default
            self.fileSaved = True

        try:
            self.temp_dict = settingDict["temp_dict"]
            self.fileSaved = True
        except KeyError:
            messagebox.showinfo(2, "Some Error occur at handling temp_dict")
            if self.custom_dict["dark mode"]:
                self.temp_dict = dict_temp_dark
            else:
                self.temp_dict = dict_temp_light

        try:
            self.inFileInfo = settingDict["inFileInfo"]
        except KeyError:
            self.inFileInfo = self.inFileInfoDefault

        try:
            self.helpList = settingDict["helpList"]
        except KeyError:
            self.helpList = []
            # self.helpList += self.temp_dict["key_word_2"]

        try:
            self.shortcutDict = settingDict["shortcutDict"]
        except KeyError:
            self.shortcutDict = {
                "pkmn": "PoKeMoN",
                "ini": "Initial",
                "cry": "Cristalilisation"
            }

        try:
            self.TagDict = settingDict["TagDict"]
        except KeyError:
            # messagebox.showinfo(2,"Some Error occur at handling TagDict")
            self.TagDict = {}

        try:
            self.fontCustom = settingDict["fontCustom"]
        except KeyError:
            messagebox.showinfo(2, "Some Error occur at font custom")
            self.fontCustom = self.fontCustomDefault

        self.tempDictUpdate2_0()