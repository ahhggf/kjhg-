import tkinter as tk  
import random  
import json  
import os

# Импортируем список задач  
from tasks import tasks

class TaskGeneratorApp:
    def __init__(self, master):
        self.master = master  
        self.master.title("Random Task Generator")
        
        self.history = []
        self.load_history()

        self.task_label = tk.Label(master, text="Нажмите 'Сгенерировать задачу'")
        self.task_label.pack()

        self.generate_button = tk.Button(master, text="Сгенерировать задачу", command=self.generate_task)
        self.generate_button.pack()

        self.history_label = tk.Label(master, text="История задач:")
        self.history_label.pack()

        self.history_listbox = tk.Listbox(master)
        self.history_listbox.pack()

        self.filter_var = tk.StringVar(value="все")
        self.filter_menu = tk.OptionMenu(master, self.filter_var, "все", "учёба", "спорт", "работа", command=self.filter_history)
        self.filter_menu.pack()

        self.new_task_entry = tk.Entry(master)
        self.new_task_entry.pack()

        self.add_task_button = tk.Button(master, text="Добавить задачу", command=self.add_task)
        self.add_task_button.pack()

    def generate_task(self):
        task = random.choice(tasks)
        self.task_label.config(text=task['task'])
        self.history.append(task['task'])
        self.update_history()

    def update_history(self):
        self.history_listbox.delete(0, tk.END)
        for task in self.history:
            self.history_listbox.insert(tk.END, task)

    def filter_history(self, *args):
        filter_type = self.filter_var.get()
        self.history_listbox.delete(0, tk.END)
        
        for task in self.history:
            if filter_type == "все" or task['type'] == filter_type:
                self.history_listbox.insert(tk.END, task['task'])

    def add_task(self):
        new_task = self.new_task_entry.get()
        if new_task.strip():
            tasks.append({"task": new_task, "type": "другое"})  # Добавляем новую задачу с типом "другое"
            self.new_task_entry.delete(0, tk.END)

    def load_history(self):
        if os.path.exists('history.json'):
            with open('history.json', 'r') as file:
                self.history = json.load(file)
        self.update_history()

    def save_history(self):
        with open('history.json', 'w') as file:
            json.dump(self.history, file)

if __name__ == "__main__":
    root = tk.Tk()
    app = TaskGeneratorApp(root)
    root.protocol("WM_DELETE_WINDOW", app.save_history)  # Сохранение истории при закрытии  
    root.mainloop()
