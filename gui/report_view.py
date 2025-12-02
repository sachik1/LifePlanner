import tkinter as tk
from tkinter import ttk
from typing import List, Dict
from collections import Counter

from models.task import Task


class ReportWindow(tk.Toplevel):
    """
    Visual report for a user's tasks: completion bar + tasks per category.
    """

    def __init__(self, master, tasks: List[Task]):
        super().__init__(master)
        self.title("Task Report")
        self.geometry("520x420")
        self.minsize(480, 380)
        self.tasks = tasks

        self._build_widgets()
        self._populate_report()

    def _build_widgets(self) -> None:
        self.columnconfigure(0, weight=1)
        self.rowconfigure(2, weight=1)

        ttk.Label(self, text="Task Summary", style="Title.TLabel").grid(
            row=0, column=0, pady=(10, 0)
        )

        ttk.Label(
            self,
            text="A quick overview of your progress and categories.",
            style="Subtitle.TLabel",
        ).grid(row=1, column=0, pady=(0, 10))

        self.canvas = tk.Canvas(self, height=130)
        self.canvas.grid(row=2, column=0, sticky="ew", padx=10)

        frame = ttk.LabelFrame(self, text="Tasks per Category")
        frame.grid(row=3, column=0, sticky="nsew", padx=10, pady=10)
        frame.rowconfigure(0, weight=1)
        frame.columnconfigure(0, weight=1)

        self.category_tree = ttk.Treeview(
            frame, columns=("category", "count"), show="headings", height=6
        )
        self.category_tree.heading("category", text="Category")
        self.category_tree.heading("count", text="# Tasks")
        self.category_tree.column("category", width=260, anchor="w")
        self.category_tree.column("count", width=80, anchor="center")
        self.category_tree.grid(row=0, column=0, sticky="nsew")

        scrollbar = ttk.Scrollbar(
            frame, orient="vertical", command=self.category_tree.yview
        )
        self.category_tree.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky="ns")

        # Close button
        btn_frame = ttk.Frame(self, padding=(0, 5))
        btn_frame.grid(row=4, column=0, sticky="e", padx=10, pady=(0, 10))
        ttk.Button(
            btn_frame, text="Close", style="Secondary.TButton", command=self.destroy
        ).grid(row=0, column=0)

    def _populate_report(self) -> None:
        total = len(self.tasks)
        completed = sum(1 for t in self.tasks if t.completed)
        pending = total - completed

        # Draw completion bar
        self.canvas.delete("all")
        self.canvas.create_text(
            10,
            10,
            anchor="nw",
            text=f"Total tasks: {total}   Completed: {completed}   Pending: {pending}",
            font=("Helvetica", 10),
        )

        bar_x0, bar_y0 = 20, 60
        bar_x1, bar_y1 = 480, 90

        # Background bar
        self.canvas.create_rectangle(bar_x0, bar_y0, bar_x1, bar_y1, outline="#bbbbbb")

        if total > 0:
            fraction = completed / float(total)
            filled_x = bar_x0 + int((bar_x1 - bar_x0) * fraction)
            self.canvas.create_rectangle(
                bar_x0, bar_y0, filled_x, bar_y1, fill="#5cb85c", width=0
            )
            self.canvas.create_text(
                (bar_x0 + bar_x1) // 2,
                bar_y0 - 12,
                text=f"{int(fraction * 100)}% completed",
                font=("Helvetica", 10, "bold"),
            )
        else:
            self.canvas.create_text(
                (bar_x0 + bar_x1) // 2,
                (bar_y0 + bar_y1) // 2,
                text="No tasks yet",
                font=("Helvetica", 10),
            )

        # Category counts
        for item in self.category_tree.get_children():
            self.category_tree.delete(item)

        categories: Dict[str, int] = Counter(
            (t.category or "Uncategorized") for t in self.tasks
        )

        for category, count in categories.items():
            self.category_tree.insert("", "end", values=(category, count))
