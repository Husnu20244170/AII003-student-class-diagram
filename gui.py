"""Run python gui.py in the same folder as student.py. Data lasts for one session."""

import tkinter as tk
from tkinter import ttk

from student import Student, Course


class StudentGUI:
    def __init__(self, root):
        self.student = None
        root.title("Student Course Manager")
        root.minsize(610, 460)
        panel = ttk.Frame(root, padding=20)
        panel.pack(fill="both", expand=True)
        panel.columnconfigure(1, weight=1)
        panel.rowconfigure(8, weight=1)

        def field(row, col, label, width):
            ttk.Label(panel, text=label).grid(row=row, column=col, sticky="w")
            entry = ttk.Entry(panel, width=width)
            entry.grid(row=row+1, column=col, sticky="ew", padx=(0, 8), pady=(4, 8))
            return entry

        ttk.Label(panel, text="Student details", font=("Segoe UI", 16, "bold"),
                  foreground="#174C62").grid(row=0, columnspan=3, sticky="w", pady=(0, 10))
        self.sid = field(1, 0, "Student ID", 16)
        self.name = field(1, 1, "Full name", 24)
        self.dept = field(1, 2, "Department", 23)
        self.save_button = ttk.Button(panel, text="Save student", command=self.save)
        self.save_button.grid(row=3, column=2, sticky="ew", padx=(0, 8))
        self.profile = ttk.Label(panel, text="Enter student details first.", wraplength=340)
        self.profile.grid(row=3, columnspan=2, sticky="w")

        ttk.Separator(panel).grid(row=4, columnspan=3, sticky="ew", pady=14)
        self.code = field(5, 0, "Course code", 16)
        self.title = field(5, 1, "Course title", 24)
        self.credits = field(5, 2, "Credits", 12)
        ttk.Button(panel, text="Enroll", command=self.enroll).grid(row=7, column=2, sticky="ew", padx=(0, 8))
        self.status = ttk.Label(panel, wraplength=330)
        self.status.grid(row=7, columnspan=2, sticky="w")

        self.table = ttk.Treeview(panel, columns=("Code", "Course", "Credits"),
                                  show="headings", selectmode="browse", height=7)
        for label, width in [("Code", 120), ("Course", 300), ("Credits", 90)]:
            self.table.heading(label, text=label)
            self.table.column(label, width=width)
        self.table.grid(row=8, columnspan=3, sticky="nsew", padx=(0, 15), pady=12)
        scroll = ttk.Scrollbar(panel, command=self.table.yview)
        scroll.grid(row=8, column=2, sticky="nse", pady=12)
        self.table.configure(yscrollcommand=scroll.set)
        self.total = ttk.Label(panel, text="Total credits: 0", font=("Segoe UI", 12, "bold"))
        self.total.grid(row=9, columnspan=2, sticky="w")
        ttk.Button(panel, text="Drop selected course", command=self.drop).grid(row=9, column=2, sticky="ew")
        self.sid.focus_set()

    def message(self, text, error=True):
        self.status.config(text=text, foreground="#A33125" if error else "#116545")

    def save(self):
        values = [e.get().strip() for e in (self.sid, self.name, self.dept)]
        if not all(values):
            return self.message("Complete all student fields.")
        self.student = Student(*values)
        self.save_button.config(state="disabled")
        for entry in (self.sid, self.name, self.dept):
            entry.config(state="readonly")
        self.profile.config(text=f"{self.student.name}  |  {self.student.department}")
        self.message("Student created.", False)
        self.code.focus_set()

    def enroll(self):
        if not self.student:
            return self.message("Save the student first.")
        code = self.code.get().strip().upper()
        title = self.title.get().strip()
        if not code or not title:
            return self.message("Enter the course code and title.")
        try:
            credits = int(self.credits.get())
        except ValueError:
            return self.message("Credits must be a positive integer.")
        try:
            self.student.enroll(Course(code, title, credits))
        except ValueError as error:
            return self.message(str(error))
        for entry in (self.code, self.title, self.credits):
            entry.delete(0, tk.END)
        self.refresh(f"Enrolled in {code}.")

    def drop(self):
        selected = self.table.selection()
        if not selected:
            return self.message("Select a course first.")
        code = self.table.set(selected[0], "Code")
        self.student.drop(code)
        self.refresh(f"Dropped {code}.")

    def refresh(self, message):
        for item in self.table.get_children():
            self.table.delete(item)
        for course in self.student.courses:
            self.table.insert("", "end", values=(course.code, course.title, course.credits))
        self.total.config(text=f"Total credits: {self.student.total_credits()}")
        self.message(message, False)


if __name__ == "__main__":
    window = tk.Tk()
    StudentGUI(window)
    window.mainloop()

