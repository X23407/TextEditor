{"custom_dict": {"global_custom_line": true, "global_custom_selection": true, "Key word heighliter": true, "Grammer assistance": true, "short cut support": true, "global_trial_Autosave": true, "Open Last opened File": true, "sub line capitalisation": false, "dark mode": true, "editor mode": false, "Ignore (){}<> coloring": true, "Show Debug File": false, "AutoComplete": false, "WordSuggestion": true, "AutoBracketComplete": true, "PersonalShortcut": true, "Disable system copy": false}, "temp_dict": {"name": "Deafult_dark", "Keyword 1": ["Keyword 1", "red", "None"], "Keyword 2": ["Keyword 2", "red", "yellow"], "Keyword 3": ["Keyword 3", "red", "black"], "headline 1.an": ["headline 1.an", "#F0F0F0", "none"], "headline a.an": ["headline a.an", "orange", "none"], "@apple": ["@apple", "cyan", "None"], "#apple": ["#apple", "grey", "none"], "#quote": ["#quote", "pink", "None"], "date": ["date", "yellow", "None"], "key_word_1": [], "key_word_2": [], "name_list": []}, "inFileInfo": {"Encode": false, "LastCursorLoc": "4.8", "Version": "2.0", "LastOpenOn": "18-05-2027", "backUp": [false, false]}, "helpList": [], "shortcutDict": {"pkmn": "PoKeMoN", "ini": "Initial", "cry": "Cristalilisation"}, "fontCustom": {"CustomTheme": false, "font": {"Family": "helvantica", "fontSize": 16}}, "TagDict": {}}

[[[<<<EndOfSetting>>>]]]


## 1. Java vs C++ — object creation (side by side)

### Java

```java
Stack s = new Stack();
```

### C++

```cpp
Stack s;              // stack allocation
Stack* p = new Stack(); // heap allocation
```

🔴 **Key difference**  
In Java, **everything is an object on the heap**.  
In C++, **objects can live in different places**.

---

## 2. Side-by-side comparison (important)

|Concept|Java|C++|
|---|---|---|
|Object storage|Heap only|Stack, heap, static|
|`new` keyword|Mandatory|Optional|
|Constructor call|Happens via `new`|Happens on declaration|
|Destructor|❌ No|✅ Yes|
|Object lifetime|GC-controlled|Scope-controlled|
|Memory free|Garbage Collector|Deterministic (RAII)|
|Stack objects|❌ Not allowed|✅ Preferred|
|Pointer arithmetic|❌ No|✅ Yes|

---

## 3. Why Java **must** use `new`, but C++ does not

### Java design choice

- Java removed:
    
    - Stack objects
        
    - Deterministic destruction
        
    - Manual memory control
        
- To **simplify safety and portability**
    

Result:

> Every object must be created with `new`

---

### C++ design philosophy

- C++ gives **control**
    
- You choose:
    
    - Where memory lives
        
    - How long it lives
    - When it is destroyed
        

Result:

> Objects can be created **without `new`**

---

## 5. Constructor & destructor comparison

### Java

```java
class File {
    File() {
        System.out.println("open file");
    }
}
```

❌ No destructor  
❌ Cannot control _when_ resource is released

---

### C++

```cpp
class File {
public:
    File() {
        cout << "open file";
    }
    ~File() {
        cout << "close file";
    }
};
```

✔️ Destructor guaranteed to run  
✔️ Runs **exactly when object goes out of scope**

This is called **RAII** (Resource Acquisition Is Initialization).

---

## 6. “Does C++ have a garbage collector like Java?”

### Short answer

❌ **No — and that’s intentional**

---

### Java GC

- Runs in background
    
- Non-deterministic
    
- You don’t know _when_ memory is freed
    
- Stops the world occasionally
    

---

### C++ approach

- **Deterministic destruction**
    
- Memory freed **immediately** when object leaves scope
    
- No GC pauses
    
- Better for:
    
    - Systems programming
        
    - Embedded
        
    - Game engines
        
    - Real-time software
        

---

## 7. Then why delete manually in C++?

Only when you **explicitly use `new`**.

```cpp
Stack* s = new Stack();
// ...
delete s;
```

But modern C++ says:

> **Don’t use raw `new` at all**

Instead:

```cpp
auto s = std::make_unique<Stack>();
```

Now deletion is automatic again.

---

## 8. Big mental shift (Java → C++)

### Java mindset

> “Everything lives on the heap, GC will clean it.”

### C++ mindset

> “Objects live where they make sense, and lifetime is explicit.”

---

## 9. Final comparison summary

|Question|Java|C++|
|---|---|---|
|Can object exist without `new`?|❌ No|✅ Yes|
|Who frees memory?|GC|Scope / destructor|
|When is memory freed?|Unknown|Exactly known|
|Safer by default?|Yes|Requires discipline|
|More control?|Less|Much more|

---

### One sentence to remember

> **In C++, `new` allocates memory; it does NOT define object existence.**


