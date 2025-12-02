# utils/theme.py
from tkinter import ttk


def setup_theme(root) -> None:
    """
    Configure a clean, modern-looking theme using ttk.Style.
    Keeps it simple but a bit more "app-like" and less default Tk gray.
    """
    style = ttk.Style(root)

    # Try to use a decent base theme
    for base_theme in ("clam", "vista", "default"):
        try:
            style.theme_use(base_theme)
            break
        except Exception:
            continue

    # Base colors
    base_bg = "#f5f7fb"     # app background
    card_bg = "#ffffff"     # card / panel background
    accent = "#4f46e5"      # primary accent (indigo)
    accent_hover = "#4338ca"
    accent_secondary = "#6b7280"  # gray
    text_main = "#111827"
    text_muted = "#6b7280"
    border = "#e5e7eb"

    # Set the root background
    try:
        root.configure(bg=base_bg)
    except Exception:
        pass

    # ---- Global stuff ----
    style.configure(
        ".",
        font=("Helvetica", 10),
        background=base_bg,
        foreground=text_main,
    )

    # Frames / LabelFrames
    style.configure(
        "TFrame",
        background=base_bg,
    )
    style.configure(
        "Card.TFrame",
        background=card_bg,
        relief="flat",
        borderwidth=1,
    )
    style.configure(
        "TLabelframe",
        background=card_bg,
        borderwidth=1,
        relief="solid",
    )
    style.configure(
        "TLabelframe.Label",
        background=card_bg,
        foreground=text_main,
        font=("Helvetica", 11, "bold"),
    )

    # Titles
    style.configure(
        "Title.TLabel",
        font=("Helvetica", 20, "bold"),
        background=base_bg,
        foreground=text_main,
    )
    style.configure(
        "Subtitle.TLabel",
        font=("Helvetica", 12),
        background=base_bg,
        foreground=text_muted,
    )

    # Buttons
    style.configure(
        "TButton",
        padding=(8, 4),
        borderwidth=1,
        relief="flat",
        background=card_bg,
        foreground=text_main,
    )

    style.configure(
        "Primary.TButton",
        padding=(10, 5),
        font=("Helvetica", 11, "bold"),
        background=accent,
        foreground="#ffffff",
        borderwidth=0,
    )
    style.map(
        "Primary.TButton",
        background=[("active", accent_hover), ("pressed", accent_hover)],
        foreground=[("disabled", "#e5e7eb")],
    )

    style.configure(
        "Secondary.TButton",
        padding=(8, 4),
        font=("Helvetica", 10),
        background=card_bg,
        foreground=text_main,
        borderwidth=1,
    )
    style.map(
        "Secondary.TButton",
        background=[("active", "#e5e7eb"), ("pressed", "#d1d5db")],
        foreground=[("disabled", "#9ca3af")],
    )

    # Combobox
    style.configure(
        "TCombobox",
        padding=3,
        arrowsize=14,
        fieldbackground="#ffffff",
        bordercolor=border,
        lightcolor=border,
        darkcolor=border,
        foreground=text_main,
    )

    # Treeview
    style.configure(
        "Treeview",
        background="#ffffff",
        fieldbackground="#ffffff",
        bordercolor=border,
        lightcolor=border,
        darkcolor=border,
        rowheight=24,
    )
    style.configure(
        "Treeview.Heading",
        font=("Helvetica", 10, "bold"),
        background="#f3f4f6",
        foreground=text_main,
        bordercolor=border,
    )

    # Notebook (if you add later)
    style.configure(
        "TNotebook",
        background=base_bg,
        borderwidth=0,
    )
    style.configure(
        "TNotebook.Tab",
        padding=(10, 5),
        font=("Helvetica", 10),
    )
