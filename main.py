"""Student Task Manager - a beginner-friendly Tkinter desktop app."""
import json
from pathlib import Path
import tkinter as tk
from tkinter import messagebox

DATA_FILE = Path(__file__).with_name("tasks.json")

class TaskManager:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Task Manager")
        self.root.geometry("720x520")
        self.root.minsize(600, 420)
        self.tasks = self.load_tasks()
        self.build_ui()
        self.refresh()

    def load_tasks(self):
        if DATA_FILE.exists():
            try:
                return json.loads(DATA_FILE.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, OSError):
                messagebox.showwarning("Data warning", "Could not read tasks.json. Starting with an empty list.")
        return []

    def save_tasks(self):
        DATA_FILE.write_text(json.dumps(self.tasks, indent=2), encoding="utf-8")

    def build_ui(self):
        header = tk.Label(self.root, text="STUDENT TASK MANAGER", font=("Arial", 20, "bold"))
        header.pack(pady=(18, 4))
        tk.Label(self.root, text="Organise assignments, study sessions and deadlines").pack(pady=(0, 14))

        entry_row = tk.Frame(self.root)
        entry_row.pack(fill="x", padx=20)
        self.task_entry = tk.Entry(entry_row, font=("Arial", 12))
        self.task_entry.pack(side="left", fill="x", expand=True, ipady=7)
        self.task_entry.bind("<Return>", lambda event: self.add_task())
        tk.Button(entry_row, text="Add task", command=self.add_task, width=12).pack(side="left", padx=(8, 0))

        self.listbox = tk.Listbox(self.root, font=("Arial", 12), height=14, activestyle="dotbox")
        self.listbox.pack(fill="both", expand=True, padx=20, pady=15)

        actions = tk.Frame(self.root)
        actions.pack(pady=(0, 10))
        tk.Button(actions, text="Mark complete", command=self.complete_task).pack(side="left", padx=5)
        tk.Button(actions, text="Delete task", command=self.delete_task).pack(side="left", padx=5)
        tk.Button(actions, text="Clear completed", command=self.clear_completed).pack(side="left", padx=5)

        self.status = tk.Label(self.root, text="", anchor="w")
        self.status.pack(fill="x", padx=20, pady=(0, 12))

    def add_task(self):
        title = self.task_entry.get().strip()
        if not title:
            messagebox.showinfo("Missing task", "Enter a task first.")
            return
        self.tasks.append({"title": title, "done": False})
        self.task_entry.delete(0, tk.END)
        self.save_tasks()
        self.refresh()

    def selected_index(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showinfo("Select a task", "Please select a task from the list.")
            return None
        return selected[0]

    def complete_task(self):
        index = self.selected_index()
        if index is not None:
            self.tasks[index]["done"] = not self.tasks[index]["done"]
            self.save_tasks()
            self.refresh()

    def delete_task(self):
        index = self.selected_index()
        if index is not None:
            del self.tasks[index]
            self.save_tasks()
            self.refresh()

    def clear_completed(self):
        self.tasks = [task for task in self.tasks if not task["done"]]
        self.save_tasks()
        self.refresh()

    def refresh(self):
        self.listbox.delete(0, tk.END)
        for task in self.tasks:
            mark = "✓" if task["done"] else "○"
            self.listbox.insert(tk.END, f"{mark}  {task['title']}")
        done = sum(task["done"] for task in self.tasks)
        self.status.config(text=f"Progress: {done}/{len(self.tasks)} tasks completed")

if __name__ == "__main__":
    root = tk.Tk()
    TaskManager(root)
    root.mainloop()
