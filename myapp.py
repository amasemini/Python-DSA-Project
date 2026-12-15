import tkinter as tk
from tkinter import ttk, messagebox

# Class files import kirima
from circular_queue import CircularQueue
from stack import Stack
from linked_list import LinkedList
from sorting import QuickSort

class MyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Workshop Registration Management System")
        self.root.geometry("950x650")
        self.root.configure(bg="#1e1e2e")

        # Data Structure Objects Initializing
        self.queue = CircularQueue(capacity=5)
        self.stack = Stack()
        self.linked_list = LinkedList()

        # UI Color Scheme (Modern Dark Theme)
        self.bg_dark = "#1e1e2e"
        self.card_bg = "#2b2b3b"
        self.text_color = "#f5f5f5"
        self.accent_color = "#00adb5"

        self.setup_ui()

    def setup_ui(self):
        # Header Title Area
        title_label = tk.Label(
            self.root, 
            text="Workshop Registration Management System", 
            font=("Segoe UI", 18, "bold"), 
            bg=self.accent_color, 
            fg="#ffffff", 
            pady=10
        )
        title_label.pack(fill=tk.X)

        # Main Layout Frame
        main_frame = tk.Frame(self.root, bg=self.bg_dark, padx=15, pady=15)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # -------------------------------------------------------------
        # SECTION 1: Waiting Queue (Circular Queue)
        # -------------------------------------------------------------
        queue_frame = tk.LabelFrame(main_frame, text=" 1. Waiting Queue (Circular Queue) ", fg=self.accent_color, bg=self.card_bg, font=("Segoe UI", 11, "bold"), padx=10, pady=10)
        queue_frame.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        tk.Label(queue_frame, text="Student Name:", bg=self.card_bg, fg=self.text_color).grid(row=0, column=0, sticky="w", pady=5)
        self.queue_entry = tk.Entry(queue_frame, width=20, font=("Segoe UI", 10))
        self.queue_entry.grid(row=0, column=1, pady=5)

        btn_enqueue = tk.Button(queue_frame, text="Enqueue", command=self.add_to_queue, bg=self.accent_color, fg="white", font=("Segoe UI", 9, "bold"), width=12)
        btn_enqueue.grid(row=1, column=0, pady=5)

        btn_dequeue = tk.Button(queue_frame, text="Dequeue", command=self.remove_from_queue, bg="#e63946", fg="white", font=("Segoe UI", 9, "bold"), width=12)
        btn_dequeue.grid(row=1, column=1, pady=5)

        self.queue_listbox = tk.Listbox(queue_frame, height=5, width=32, bg="#121212", fg="#00ffcc", font=("Consolas", 10))
        self.queue_listbox.grid(row=2, column=0, columnspan=2, pady=5)

        # -------------------------------------------------------------
        # SECTION 2: Action History (Stack)
        # -------------------------------------------------------------
        stack_frame = tk.LabelFrame(main_frame, text=" 2. System History (Stack) ", fg=self.accent_color, bg=self.card_bg, font=("Segoe UI", 11, "bold"), padx=10, pady=10)
        stack_frame.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

        btn_pop = tk.Button(stack_frame, text="Pop Last Action", command=self.pop_history, bg="#f39c12", fg="white", font=("Segoe UI", 9, "bold"))
        btn_pop.pack(anchor="w", pady=5)

        self.stack_listbox = tk.Listbox(stack_frame, height=7, width=38, bg="#121212", fg="#f1c40f", font=("Consolas", 9))
        self.stack_listbox.pack(fill=tk.BOTH, expand=True)

        # -------------------------------------------------------------
        # SECTION 3: Confirmed Participants (Linked List & Sorting)
        # -------------------------------------------------------------
        ll_frame = tk.LabelFrame(main_frame, text=" 3. Confirmed Participants (Linked List & QuickSort) ", fg=self.accent_color, bg=self.card_bg, font=("Segoe UI", 11, "bold"), padx=10, pady=10)
        ll_frame.grid(row=1, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")

        # Inputs Subframe
        input_subframe = tk.Frame(ll_frame, bg=self.card_bg)
        input_subframe.pack(fill=tk.X, pady=5)

        tk.Label(input_subframe, text="ID:", bg=self.card_bg, fg=self.text_color).pack(side=tk.LEFT, padx=2)
        self.part_id_entry = tk.Entry(input_subframe, width=10)
        self.part_id_entry.pack(side=tk.LEFT, padx=5)

        tk.Label(input_subframe, text="Name:", bg=self.card_bg, fg=self.text_color).pack(side=tk.LEFT, padx=2)
        self.part_name_entry = tk.Entry(input_subframe, width=18)
        self.part_name_entry.pack(side=tk.LEFT, padx=5)

        btn_add_part = tk.Button(input_subframe, text="Add Participant", command=self.add_participant, bg=self.accent_color, fg="white", font=("Segoe UI", 9, "bold"))
        btn_add_part.pack(side=tk.LEFT, padx=5)

        # Controls Subframe
        btn_subframe = tk.Frame(ll_frame, bg=self.card_bg)
        btn_subframe.pack(fill=tk.X, pady=5)

        btn_search = tk.Button(btn_subframe, text="Search", command=self.search_participant, bg="#3498db", fg="white", font=("Segoe UI", 9, "bold"))
        btn_search.pack(side=tk.LEFT, padx=5)

        btn_delete = tk.Button(btn_subframe, text="Delete", command=self.delete_participant, bg="#e74c3c", fg="white", font=("Segoe UI", 9, "bold"))
        btn_delete.pack(side=tk.LEFT, padx=5)

        btn_sort_name = tk.Button(btn_subframe, text="Sort by Name", command=self.sort_by_name, bg="#9b59b6", fg="white", font=("Segoe UI", 9, "bold"))
        btn_sort_name.pack(side=tk.RIGHT, padx=5)

        btn_sort_id = tk.Button(btn_subframe, text="Sort by ID", command=self.sort_by_id, bg="#8e44ad", fg="white", font=("Segoe UI", 9, "bold"))
        btn_sort_id.pack(side=tk.RIGHT, padx=5)

        # Output Display
        self.participant_listbox = tk.Listbox(ll_frame, height=6, bg="#121212", fg="#ffffff", font=("Consolas", 10))
        self.participant_listbox.pack(fill=tk.BOTH, expand=True, pady=5)

    # Helper Functions
    def log_action(self, action):
        self.stack.push(action)
        self.update_stack_ui()

    def update_queue_ui(self):
        self.queue_listbox.delete(0, tk.END)
        for item in self.queue.get_all():
            self.queue_listbox.insert(tk.END, f"• {item}")

    def update_stack_ui(self):
        self.stack_listbox.delete(0, tk.END)
        for act in self.stack.get_history():
            self.stack_listbox.insert(tk.END, f"-> {act}")

    def update_participant_ui(self, items=None):
        self.participant_listbox.delete(0, tk.END)
        data = items if items is not None else self.linked_list.get_all_participants()
        for p in data:
            self.participant_listbox.insert(tk.END, f"ID: {p['id']}  |  Name: {p['name']}")

    # Button Event Handlers
    def add_to_queue(self):
        name = self.queue_entry.get().strip()
        if not name:
            messagebox.showwarning("Warning", "Please enter a student name.")
            return
        success, msg = self.queue.enqueue(name)
        if success:
            self.log_action(f"Queue: Added '{name}'")
            self.queue_entry.delete(0, tk.END)
            self.update_queue_ui()
        else:
            messagebox.showerror("Error", msg)

    def remove_from_queue(self):
        item, msg = self.queue.dequeue()
        if item:
            self.log_action(f"Queue: Removed '{item}'")
            self.update_queue_ui()
            messagebox.showinfo("Success", msg)
        else:
            messagebox.showwarning("Warning", msg)

    def pop_history(self):
        popped = self.stack.pop()
        if popped:
            self.update_stack_ui()
            messagebox.showinfo("Stack Pop", f"Removed action: {popped}")
        else:
            messagebox.showwarning("Warning", "History is empty.")

    def add_participant(self):
        p_id = self.part_id_entry.get().strip()
        name = self.part_name_entry.get().strip()
        if not p_id or not name:
            messagebox.showwarning("Warning", "Enter both ID and Name.")
            return
        self.linked_list.add_participant(p_id, name)
        self.log_action(f"LL: Added Participant '{name}' (ID: {p_id})")
        self.part_id_entry.delete(0, tk.END)
        self.part_name_entry.delete(0, tk.END)
        self.update_participant_ui()

    def search_participant(self):
        query = self.part_name_entry.get().strip() or self.part_id_entry.get().strip()
        if not query:
            messagebox.showwarning("Warning", "Enter ID or Name to search.")
            return
        res = self.linked_list.search_participant(query)
        if res:
            messagebox.showinfo("Search Result", f"Found: ID={res.id}, Name={res.name}")
        else:
            messagebox.showerror("Search Result", "Participant Not Found!")

    def delete_participant(self):
        query = self.part_name_entry.get().strip() or self.part_id_entry.get().strip()
        if not query:
            messagebox.showwarning("Warning", "Enter ID or Name to delete.")
            return
        success, msg = self.linked_list.delete_participant(query)
        if success:
            self.log_action(f"LL: Deleted Participant '{query}'")
            self.update_participant_ui()
            messagebox.showinfo("Success", msg)
        else:
            messagebox.showerror("Error", msg)

    def sort_by_name(self):
        data = self.linked_list.get_all_participants()
        if data:
            sorted_data = QuickSort.sort_by_name(data)
            self.update_participant_ui(sorted_data)
            self.log_action("Sort: List sorted by Name")

    def sort_by_id(self):
        data = self.linked_list.get_all_participants()
        if data:
            sorted_data = QuickSort.sort_by_id(data)
            self.update_participant_ui(sorted_data)
            self.log_action("Sort: List sorted by ID")

if __name__ == "__main__":
    root = tk.Tk()
    app = MyApp(root)
    root.mainloop()