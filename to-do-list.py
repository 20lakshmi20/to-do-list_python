import tkinter as tk
from tkinter import messagebox
import json
import os

DATA_FILE = "tasks.json"

root = tk.Tk()
root.title("To-Do List")
root.geometry("600x400")
root.config(bg="#f9f9f9")

tasks = []  
def load_tasks(): 
    global tasks
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                tasks = json.load(f)
        except Exception:
            tasks = []
    refresh_listbox()
    
def save_tasks():    
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=2, ensure_ascii=False)
    except Exception as e:
        messagebox.showerror("Save error", f"Could not save tasks: {e}")

def refresh_listbox():    
    listbox.delete(0, tk.END)
    for i, task in enumerate(tasks):
        title = task.get("title", "")
        display = ("✔ " if task.get("completed") else "") + title
        listbox.insert(tk.END, display)
        try:
            if task.get("completed"):
                listbox.itemconfig(i, fg="#888888")
            else:
                listbox.itemconfig(i, fg="#000000")
        except Exception:            
            pass

input_frame = tk.Frame(root, bg="#f9f9f9", pady=10)
input_frame.pack(fill="x")

task_entry = tk.Entry(input_frame, font=("Helvetica", 14))
task_entry.pack(side="left", expand=True, fill="x", padx=(10, 5))

def add_task():
    """Add a new task from the entry box into tasks[] and update UI + file."""
    title = task_entry.get().strip()
    if not title:
        messagebox.showwarning("Input error", "Please enter a task.")
        return
    tasks.append({"title": title, "completed": False})
    save_tasks()
    refresh_listbox()
    task_entry.delete(0, tk.END)

add_button = tk.Button(input_frame, text="Add Task", font=("Helvetica", 12), command=add_task)
add_button.pack(side="right", padx=(5, 10))


list_frame = tk.Frame(root, bg="#f9f9f9")
list_frame.pack(fill="both", expand=True, padx=10, pady=(0,10))

scrollbar = tk.Scrollbar(list_frame, orient="vertical")
scrollbar.pack(side="right", fill="y")

listbox = tk.Listbox(list_frame, font=("Helvetica", 12), activestyle="none",yscrollcommand=scrollbar.set, selectmode="single")
listbox.pack(fill="both", expand=True)
scrollbar.config(command=listbox.yview)

action_frame = tk.Frame(root, bg="#f9f9f9", pady=10)
action_frame.pack(fill="x")

def delete_task():
    sel = listbox.curselection()
    if not sel:
        messagebox.showinfo("Select task", "Please select a task to delete.")
        return
    idx = sel[0]
    del tasks[idx]
    save_tasks()
    refresh_listbox()

def mark_done():
    sel = listbox.curselection()
    if not sel:
        messagebox.showinfo("Select task", "Please select a task to mark as done.")
        return
    idx = sel[0]
    tasks[idx]["completed"] = not tasks[idx].get("completed", False)
    save_tasks()
    refresh_listbox()

def clear_all():
    if messagebox.askyesno("Confirm", "Clear all tasks?"):
        tasks.clear()
        save_tasks()
        refresh_listbox()

delete_btn = tk.Button(action_frame, text="Delete Task", font=("Helvetica", 12), command=delete_task)
delete_btn.pack(side="left", padx=10, expand=True, fill="x")

mark_btn = tk.Button(action_frame, text="Mark as Done", font=("Helvetica", 12), command=mark_done)
mark_btn.pack(side="left", padx=10, expand=True, fill="x")

clear_btn = tk.Button(action_frame, text="Clear All", font=("Helvetica", 12), command=clear_all)
clear_btn.pack(side="left", padx=10, expand=True, fill="x")

task_entry.bind("<Return>", lambda event: add_task())

def on_closing():
    save_tasks()
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_closing)

load_tasks()
root.mainloop()
