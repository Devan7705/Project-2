# 🎯 Pattern Generator & Number Analyzer

✨ A simple yet powerful Python console application that performs:

- 🔺 Pattern generation
- 🔢 Number analysis (Odd/Even + Sum)

Built using clean logic and menu-driven approach — perfect for beginners and practical exams.

---

## 📌 Features

✅ Generate star patterns dynamically
✅ Analyze numbers in a given range
✅ Identify Odd and Even numbers
✅ Calculate total sum of range
✅ Menu-driven interactive program
✅ Uses modern `match-case` (Python 3.10+)

---

## 🖥️ Demo

📸 Screenshot of program output:

![Program Output](Screenshots/s1.png)

---

## ⚙️ How It Works

### 🧠 Flowchart

```mermaid
flowchart TD
    A[Start] --> B[Display Menu]
    B --> C{User Choice}

    C -->|1| D[Enter Rows]
    D --> E[Generate Pattern]
    E --> B

    C -->|2| F[Enter Range]
    F --> G[Check Odd/Even]
    G --> H[Calculate Sum]
    H --> B

    C -->|3| I[Exit Program]

    C -->|Invalid| J[Show Error]
    J --> B
```

---

## 🛠️ Tech Stack

- 🐍 Python 3
- 🧩 Concepts Used:
  - Loops (`for`)
  - Conditional statements (`if-else`)
  - `match-case`
  - User input handling

---

## 📂 Project Structure

```
📁 Project Folder
│
├── Project 2.py
└── Screenshots/
    └── s1.png
```

---

## ▶️ How to Run

1. Install Python (3.10 or above)
2. Open terminal / VS Code
3. Run the file:

```bash
python "Project 2.py"
```

---

## 📋 Sample Output

```
*
* *
* * *
* * * *
```

```
Number 1 is Odd
Number 2 is Even
...
Sum = 15
```

---

## 💡 Key Learning Outcomes

- 📌 Understanding nested loops
- 📌 Working with ranges and conditions
- 📌 Writing menu-driven programs
- 📌 Clean and readable logic design

---

## 🚀 Future Improvements

- 🎨 Add GUI (Tkinter / Streamlit)
- 📊 Add more number analysis (prime, factorial)
- 💾 File saving feature

---

## 👨‍💻 Author

**Devan Patel**
