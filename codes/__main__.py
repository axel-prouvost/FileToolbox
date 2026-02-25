"""Main entry point for the File Tools application."""

import sys
import tkinter as tk
from tkinter import ttk

from codes.presentation.view.pdf_tools_view import PdfToolsView


def main() -> None:
    """Launch the File Tools application."""
    root = tk.Tk()

    # Use system theme if available
    try:
        style = ttk.Style()
        if sys.platform.startswith("win") and "vista" in style.theme_names():
            style.theme_use("vista")
        elif "clam" in style.theme_names():
            style.theme_use("clam")
    except Exception:
        pass

    # Create and pack the main view
    PdfToolsView(root)
    root.mainloop()


if __name__ == "__main__":
    main()

