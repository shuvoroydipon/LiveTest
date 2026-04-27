# 📝 Simple Task Tracker (Python)

## 📌 Objective

Build a simple Python application that allows users to manage their daily tasks using a **priority system** with JSON-based data storage.

---

## 🚀 Features

This application includes:

* ➕ Add Task (with priority)
* 📋 View Tasks
* ❌ Delete Task
* 🔄 Update Task Priority
* 💾 Persistent storage using JSON file

---

## 🧱 Task Structure

Each task is stored as a dictionary:

```json
{
  "title": "Study Python",
  "description": "Finish basics",
  "priority": "High"
}
```

---

## 🎯 Priority Levels

Each task must have one of the following values:

* High
* Medium
* Low

---

## 📂 Data Storage

* Tasks are stored in a file named **`tasks.json`**
* Automatically:

  * Loaded when the program starts
  * Saved after adding, deleting, or updating tasks

---

## 📜 Menu System

```
===== Task Tracker =====
1. Add Task
2. View Tasks
3. Delete Task
4. Update Task Priority
5. Exit
```

---

## 🔄 Program Flow Example

### ➤ Add Task

```
Enter choice: 1
Enter Title: Study Python
Enter Description: Finish loops
Enter Priority (High/Medium/Low): High
Task added successfully!
```

### ➤ Update Priority

```
Enter choice: 4
Enter task number to update priority: 1
Enter new priority (High/Medium/Low): Low
Task priority updated successfully!
```

---

## 👀 View Tasks Output Example

```
1. Study Python - Finish basics [High Priority]
2. Do Homework - Math chapter [Low Priority]
```

---

## ▶️ How to Run (Using Git Clone)

### 🔹 1. Clone the Repository

```bash
git clone https://github.com/shuvoroydipon/LiveTest.git
```

### 🔹 2. Go to Project Folder

```bash
cd livetest
```

### 🔹 3. Run the Program

```bash
python livetest.py
```

💡 If `python` doesn’t work:

```bash
python3 livetest.py
```

---

## ⚠️ Requirements

* Python 3 installed
* Git installed

---

## 📁 Project Structure

```
LiveTest/
│── livetest.py
│── tasks.json   (auto-created)
│── README.md
```

---

## 💡 Future Improvements (Optional)

* Mark task as completed ✅
* Edit task details ✏️
* Search or filter tasks 🔍
* GUI version (Tkinter / Web App)

---

## 👨‍💻 Author

This project was built as a beginner-friendly Python application to practice:

* Object-Oriented Programming (OOP)
* File Handling (JSON)
* CLI-based application design
