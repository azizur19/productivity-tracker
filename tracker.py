import tkinter as tk
from tkinter import messagebox
import time
import os
from datetime import datetime


TASK_FILE = "tasks.txt"


def load_tasks():
    """Read tasks from file into list of dicts."""
    tasks = []
    if not os.path.exists(TASK_FILE):
        return tasks

    with open(TASK_FILE, "r") as f:
        for line in f:
            parts = line.strip().split(" | ")
            if len(parts) < 2:
                continue
            creation = parts[0]
            name = parts[1]
            records = parts[2:] if len(parts) > 2 else []
            tasks.append({"creation": creation, "name": name, "records": records})
    return tasks


def save_tasks(tasks):
    """Write tasks back to file."""
    with open(TASK_FILE, "w") as f:
        for t in tasks:
            line = " | ".join([t["creation"], t["name"]] + t["records"])
            f.write(line + "\n")


def calculate_total_hours(task):
    total = 0.0
    for record in task["records"]:
        if record.startswith("h="):
            try:
                total += float(record.split(";")[0].replace("h=", ""))
            except:
                pass
    return round(total, 2)


class StopwatchWindow:
    def __init__(self, root, task, update_main_callback):
        self.root = root
        self.task = task
        self.update_main_callback = update_main_callback

        self.running = False
        self.start_time = None
        self.elapsed = 0.0

        # self.window = tk.Toplevel(root)
        self.window = tk.Toplevel(root)
        self.window.title(task["name"])
        self.window.config(bg=bg_color)

        self.label_timer = tk.Label(self.window, text="00:00:00", font=("Consolas", 32),
                                    bg=bg_color, fg=fg_color)
        # self.window.title(task["name"])

        # self.label_timer = tk.Label(self.window, text="0.00 h", font=("Arial", 30))
        self.label_timer.pack(pady=20)

        frame_btn = tk.Frame(self.window)
        frame_btn.pack()

        tk.Button(frame_btn, text="Start", command=self.start,
                bg=btn_color, fg=fg_color).grid(row=0, column=0, padx=5)
        tk.Button(frame_btn, text="Pause", command=self.pause,
                bg=btn_color, fg=fg_color).grid(row=0, column=1, padx=5)
        tk.Button(frame_btn, text="Reset", command=self.reset,
                bg=btn_color, fg=fg_color).grid(row=0, column=2, padx=5)
        tk.Button(frame_btn, text="Record", command=self.record,
                bg=btn_color, fg=fg_color).grid(row=0, column=3, padx=5)
        tk.Button(self.window, text="Back", command=self.go_back,
                bg=btn_color, fg=fg_color).pack(pady=10)


        self.update_timer()

    def update_timer(self):
        if self.running:
            self.elapsed = time.time() - self.start_time

        hours = int(self.elapsed // 3600)
        minutes = int((self.elapsed % 3600) // 60)
        seconds = int(self.elapsed % 60)

        self.label_timer.config(text=f"{hours:02d}:{minutes:02d}:{seconds:02d}")
        self.window.after(200, self.update_timer)


    def start(self):
        if not self.running:
            self.running = True
            self.start_time = time.time() - self.elapsed

    def pause(self):
        if self.running:
            self.running = False

    def reset(self):
        self.running = False
        self.elapsed = 0.0
        self.start_time = None

    def record(self):
        if self.running:
            self.pause()

        hours = round(self.elapsed / 3600, 2)
        if hours <= 0:
            messagebox.showwarning("Warning", "No time recorded.")
            return

        date_today = datetime.now().strftime("%d.%m.%Y")
        rec = f"h={hours}; {date_today}"

        for i, record in enumerate(self.task["records"]):
            if date_today in record:
                prev_h = float(record.split(";")[0].replace("h=", ""))
                new_h = round(prev_h + hours, 2)
                self.task["records"][i] = f"h={new_h}; {date_today}"
                break
        else:
            self.task["records"].append(rec)

        save_tasks(tasks)
        self.update_main_callback()
        self.reset()
        messagebox.showinfo("Recorded", "Time saved successfully.")

    def go_back(self):
        self.window.destroy()


def open_task(task):
    StopwatchWindow(root, task, load_main_ui)


def load_main_ui():
    for widget in frame_main.winfo_children():
        widget.destroy()

    for idx, t in enumerate(tasks):
        total = calculate_total_hours(t)
        label_text = f"{t['name']} ({t['creation']}) | Total: {total} h"
        # tk.Button(frame_main, text=label_text, width=50,
        #           command=lambda tt=t: open_task(tt)).pack(pady=5)
        tk.Button(frame_main, text=label_text, width=50,
          command=lambda tt=t: open_task(tt),
          bg=btn_color, fg=fg_color).pack(pady=5)



def add_task():
    name = entry_new.get().strip()
    if not name:
        return
    creation = datetime.now().strftime("%d.%m.%Y")
    tasks.append({"creation": creation, "name": name, "records": []})
    save_tasks(tasks)
    entry_new.delete(0, tk.END)
    load_main_ui()


root = tk.Tk()
# ------ Dark Mode Style ------
bg_color = "#1e1e1e"
fg_color = "#ffffff"
btn_color = "#3c3c3c"

root.config(bg=bg_color)

root.title("Productivity Tracker")

tasks = load_tasks()

frame_main = tk.Frame(root, bg=bg_color)

entry_new = tk.Entry(root, width=30, bg="#2d2d2d", fg=fg_color, insertbackground=fg_color)
tk.Button(root, text="Add New Task", command=add_task,
          bg=btn_color, fg=fg_color).pack(pady=5)

frame_main.pack(pady=10)
# insert here

# entry_new = tk.Entry(root, width=30)
# entry_new.pack(pady=5)
# tk.Button(root, text="Add New Task", command=add_task).pack(pady=5)

load_main_ui()

root.mainloop()
