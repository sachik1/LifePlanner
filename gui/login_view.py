import tkinter as tk
from tkinter import ttk, messagebox
from typing import Dict
import logging

from models.user import User
from models.storage import StorageBackend
from gui.main_view import MainView

logger = logging.getLogger(__name__)


class LoginWindow(ttk.Frame):
    """
    Login / user-selection screen.
    Allows selecting existing user or creating a new user.
    """

    def __init__(self, master, storage: StorageBackend):
        super().__init__(master, padding=20)
        self.master = master
        self.storage = storage

        self.users: Dict[str, User] = self.storage.load_users()
        self._build_widgets()

    def _build_widgets(self) -> None:
        # Make this frame stretch nicely
        self.rowconfigure(1, weight=1)
        self.columnconfigure(0, weight=1)

        # Top title area
        title_frame = ttk.Frame(self)
        title_frame.grid(row=0, column=0, sticky="ew", pady=(10, 20))
        title_frame.columnconfigure(0, weight=1)

        title_lbl = ttk.Label(
            title_frame, text="Life Planner", style="Title.TLabel", anchor="center"
        )
        title_lbl.grid(row=0, column=0, sticky="n", pady=(0, 5))

        subtitle_lbl = ttk.Label(
            title_frame,
            text="Organize your tasks, one day at a time.",
            style="Subtitle.TLabel",
            anchor="center",
        )
        subtitle_lbl.grid(row=1, column=0, sticky="n")

        # Main card
        card = ttk.Frame(self, padding=20)
        card.grid(row=1, column=0, sticky="n", pady=(0, 20))
        card.columnconfigure(0, weight=1)

        # Existing user section
        existing_frame = ttk.LabelFrame(card, text="Sign in")
        existing_frame.grid(row=0, column=0, sticky="ew", pady=(0, 15))
        existing_frame.columnconfigure(1, weight=1)

        ttk.Label(existing_frame, text="Existing user:").grid(
            row=0, column=0, sticky="w", padx=5, pady=5
        )
        self.user_var = tk.StringVar()
        self.user_combo = ttk.Combobox(
            existing_frame,
            textvariable=self.user_var,
            values=list(self.users.keys()),
            state="readonly",
        )
        self.user_combo.grid(row=0, column=1, sticky="ew", padx=5, pady=5)

        ttk.Button(
            existing_frame, text="Login", style="Primary.TButton", command=self.login_existing
        ).grid(row=0, column=2, padx=5, pady=5)

        # New user section
        new_frame = ttk.LabelFrame(card, text="Create a new planner")
        new_frame.grid(row=1, column=0, sticky="ew")
        new_frame.columnconfigure(1, weight=1)

        ttk.Label(new_frame, text="New username:").grid(
            row=0, column=0, sticky="w", padx=5, pady=(5, 2)
        )
        self.new_user_var = tk.StringVar()
        ttk.Entry(new_frame, textvariable=self.new_user_var).grid(
            row=0, column=1, sticky="ew", padx=5, pady=(5, 2)
        )

        ttk.Button(
            new_frame,
            text="Create & Continue",
            style="Primary.TButton",
            command=self.create_user,
        ).grid(row=0, column=2, padx=5, pady=(5, 2))

        # Hint label
        hint_lbl = ttk.Label(
            card,
            text="Tip: You can create multiple users for different people or roles\n"
                 "(e.g., School, Work, Personal).",
            anchor="center",
            foreground="#777777",
        )
        hint_lbl.grid(row=2, column=0, pady=(10, 0))

    def login_existing(self) -> None:
        username = self.user_var.get().strip()
        if not username:
            messagebox.showwarning("Missing user", "Please select a user.")
            return

        user = self.users.get(username)
        if not user:
            messagebox.showerror("Unknown user", f"User '{username}' not found.")
            return

        logger.info("User '%s' logged in.", username)
        self._open_main_view(user)

    def create_user(self) -> None:
        username = self.new_user_var.get().strip()
        if not username:
            messagebox.showwarning("Missing name", "Please enter a username.")
            return
        if username in self.users:
            messagebox.showerror("Already exists", "That username already exists.")
            return

        user = User(username)
        self.users[username] = user
        self.storage.save_users(self.users)
        self.user_combo["values"] = list(self.users.keys())
        self.user_var.set(username)

        logger.info("Created new user '%s'.", username)
        messagebox.showinfo(
            "User created", f"Welcome, {username}! Your planner is ready."
        )
        self._open_main_view(user)

    def _open_main_view(self, user: User) -> None:
        self.destroy()
        main_view = MainView(self.master, self.storage, self.users, user)
        main_view.pack(fill="both", expand=True)
