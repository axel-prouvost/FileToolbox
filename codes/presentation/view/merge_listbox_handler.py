"""Helper class for managing listbox operations in the merge tab."""

import tkinter as tk
from tkinter import filedialog


class MergeListboxHandler:
    """Handles listbox operations for the merge tab."""

    def __init__(self, listbox: tk.Listbox) -> None:
        """
        Initialize the handler.

        Args:
            listbox: The listbox widget to manage
        """
        self.listbox = listbox

    def add_files(self) -> None:
        """Add PDF files to the listbox."""
        file_paths = filedialog.askopenfilenames(
            title="Select PDF Files to Merge",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
        )
        for file_path in file_paths:
            if file_path not in self.get_all_files():
                self.listbox.insert(tk.END, file_path)

    def remove_selected(self) -> None:
        """Remove selected items from the listbox."""
        selected_indices = self.listbox.curselection()
        # Remove in reverse order to maintain correct indices
        for index in reversed(selected_indices):
            self.listbox.delete(index)

    def clear(self) -> None:
        """Clear all items from the listbox."""
        self.listbox.delete(0, tk.END)

    def move_up(self) -> None:
        """Move selected items up in the listbox."""
        selected_indices = list(self.listbox.curselection())
        if not selected_indices or selected_indices[0] == 0:
            return  # Can't move up if nothing selected or already at top

        # Move each selected item up
        for index in selected_indices:
            if index > 0:
                item = self.listbox.get(index)
                self.listbox.delete(index)
                self.listbox.insert(index - 1, item)
                # Reselect the moved item
                self.listbox.selection_set(index - 1)

    def move_down(self) -> None:
        """Move selected items down in the listbox."""
        selected_indices = list(self.listbox.curselection())
        if not selected_indices:
            return  # Nothing selected

        size = self.listbox.size()
        if selected_indices[-1] >= size - 1:
            return  # Can't move down if already at bottom

        # Move each selected item down (in reverse order to maintain indices)
        for index in reversed(selected_indices):
            if index < size - 1:
                item = self.listbox.get(index)
                self.listbox.delete(index)
                self.listbox.insert(index + 1, item)
                # Reselect the moved item
                self.listbox.selection_set(index + 1)

    def get_all_files(self) -> list[str]:
        """
        Get all file paths from the listbox.

        Returns:
            List of file paths
        """
        return [
            self.listbox.get(i) for i in range(self.listbox.size())
        ]
