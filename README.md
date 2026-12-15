# Python-DSA-Project
# 🎓 Workshop Registration Management System

A desktop-based **Workshop Registration Management System** developed using **Python** and **Tkinter**. This project demonstrates the practical implementation of fundamental **Data Structures and Algorithms (DSA)** within an **Object-Oriented Programming (OOP)** architecture to efficiently manage student registrations and event participants.

---

## 🚀 Features & Data Structures Used

The application is organized into modular Python files, each implementing a specific data structure or algorithm:

* **🔄 Circular Queue (`circular_queue.py`)**
  * Manages the workshop waiting list using a fixed-capacity **FIFO (First-In, First-Out)** structure (`capacity = 5`).
  * Supports `Enqueue` (adding students to the waiting list) and `Dequeue` (removing the next student in line) with full/empty queue validations.
* **📚 Stack (`stack.py`)**
  * Tracks system activity logs in real time using a **LIFO (Last-In, First-Out)** structure.
  * Supports `Pop Last Action` to remove the most recent history entry.
* **🔗 Singly Linked List (`linked_list.py`)**
  * Dynamically stores confirmed workshop participants (`ID` and `Name`) using custom `Node` objects.
  * Supports adding new nodes, traversing to **Search** by ID or Name, and **Deleting** specific participant records dynamically.
* **⚡ QuickSort Algorithm (`sorting.py`)**
  * Uses a **Divide and Conquer** sorting strategy to arrange confirmed participants alphabetically **by Name** or sequentially **by ID**.
* **🖥️ Modern Dark-Themed GUI (`myapp.py`)**
  * Built with Python's `tkinter` library, featuring real-time UI updates, status pop-ups, and clean modular integration.

---

## 📂 Project Structure

```text
Python-DSA-Project/
│
├── myapp.py              # Main GUI application and event handlers
├── circular_queue.py     # Circular Queue implementation for waiting list
├── stack.py              # Stack implementation for system action history
├── linked_list.py        # Node & Linked List implementation for confirmed participants
├── sorting.py            # QuickSort algorithm (Sort by Name & Sort by ID)
├── Project_Report.pdf    # Detailed system documentation & test screenshots
└── README.md             # Project overview and setup instructions
```

## 🛠️ How to Run the Project

1. Prerequisites: Make sure you have Python 3.x installed on your computer (tkinter comes pre-installed with standard Python).
2. Clone the repository: [git clone https://github.com](https://github.com/amasemini/Python-DSA-Project.git)
3. Navigate to the project folder: cd Python-DSA-Project
4. Run the application: python myapp.py


## 📄 Documentation

Full implementation details, test cases, and UI screenshots are available in the `Project_Report.pdf` file included in this repository.

<img width="737" height="527" alt="Screenshot (228)" src="https://github.com/user-attachments/assets/09a0dd0d-487f-4eca-9e3a-9de73c21890f" />
<img width="736" height="529" alt="Screenshot (229)" src="https://github.com/user-attachments/assets/fcb8907a-fc08-4cff-b5a2-2fc5f706effd" />
<img width="1075" height="475" alt="Screenshot (230)" src="https://github.com/user-attachments/assets/c9a1b9aa-0d88-4d6f-8258-92f8b1c4038a" />
<img width="838" height="575" alt="Screenshot (232)" src="https://github.com/user-attachments/assets/c3adf543-c1a2-4038-8009-26a1bf8fe700" />
<img width="826" height="592" alt="Screenshot (233)" src="https://github.com/user-attachments/assets/78b6b18a-3e43-434a-bd43-aa9715698205" />
<img width="743" height="538" alt="Screenshot (235)" src="https://github.com/user-attachments/assets/d49e1738-5651-4f08-8394-a8f9f0831d50" />
