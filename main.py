import tkinter as tk

from utils.logger_config import setup_logging
from utils.theme import setup_theme
from models.storage import JsonStorage
from gui.login_view import LoginWindow


def main():
    setup_logging()

    root = tk.Tk()
    root.title("Life Planner")
    root.geometry("900x600")
    root.minsize(800, 500)

    # Center window a bit more nicely (optional)
    try:
        root.update_idletasks()
        w = 900
        h = 600
        x = (root.winfo_screenwidth() // 2) - (w // 2)
        y = (root.winfo_screenheight() // 2) - (h // 2)
        root.geometry(f"{w}x{h}+{x}+{y}")
    except Exception:
        pass

    # Apply custom theme
    setup_theme(root)

    storage = JsonStorage()
    login_view = LoginWindow(root, storage)
    login_view.pack(fill="both", expand=True)

    root.mainloop()


if __name__ == "__main__":
    main()
