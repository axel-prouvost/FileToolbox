"""Merge Tab View - UI components for PDF merging operations."""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from codes.presentation.controller.pdf_tools_controller import PdfToolsController
from codes.presentation.view.merge_listbox_handler import MergeListboxHandler


class MergeTabView(ttk.Frame):
    """View for the Merge PDFs tab."""

    def __init__(
        self, parent: ttk.Frame, controller: PdfToolsController
    ) -> None:
        """
        Initialize the merge tab view.

        Args:
            parent: Parent frame (notebook tab)
            controller: Controller instance for handling business logic
        """
        super().__init__(parent)
        self.controller = controller
        self._build_ui()

    def _build_ui(self) -> None:
        """Build the merge tab UI components."""
        left = ttk.Frame(self)
        left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        right = ttk.Frame(self, width=200)
        right.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)

        # Listbox for PDFs
        lbl = ttk.Label(left, text="Selected PDFs (order matters):")
        lbl.pack(anchor=tk.W)

        self.merge_listbox = tk.Listbox(
            left, selectmode=tk.EXTENDED, activestyle="dotbox"
        )
        self.merge_listbox.pack(fill=tk.BOTH, expand=True)

        # Create listbox handler
        self.listbox_handler = MergeListboxHandler(self.merge_listbox)

        btn_frame = ttk.Frame(left)
        btn_frame.pack(fill=tk.X, pady=(8, 0))

        ttk.Button(
            btn_frame, text="Add PDFs", command=self.listbox_handler.add_files
        ).pack(side=tk.LEFT)
        ttk.Button(
            btn_frame,
            text="Remove Selected",
            command=self.listbox_handler.remove_selected,
        ).pack(side=tk.LEFT, padx=6)
        ttk.Button(
            btn_frame, text="Clear", command=self.listbox_handler.clear
        ).pack(side=tk.LEFT)

        order_frame = ttk.Frame(left)
        order_frame.pack(fill=tk.X, pady=(8, 0))

        ttk.Button(
            order_frame, text="Move Up", command=self.listbox_handler.move_up
        ).pack(side=tk.LEFT)
        ttk.Button(
            order_frame,
            text="Move Down",
            command=self.listbox_handler.move_down,
        ).pack(side=tk.LEFT, padx=6)

        # Output controls
        out_frame = ttk.LabelFrame(right, text="Output")
        out_frame.pack(fill=tk.X)

        self.merge_output_var = tk.StringVar()
        out_entry = ttk.Entry(out_frame, textvariable=self.merge_output_var)
        out_entry.pack(fill=tk.X, padx=8, pady=8)

        ttk.Button(
            out_frame, text="Choose Output...", command=self._merge_choose_output
        ).pack(fill=tk.X, padx=8, pady=(0, 8))

        # Action
        ttk.Button(
            right, text="Merge PDFs", command=self._merge_run
        ).pack(fill=tk.X, pady=10)

        # Hints
        hint = ttk.Label(
            right,
            text=(
                "Tips:\n"
                "- Use Add PDFs to select multiple files.\n"
                "- Reorder with Move Up/Down.\n"
                "- Choose an output .pdf file before merging."
            ),
            justify=tk.LEFT,
        )
        hint.pack(fill=tk.X)

    def _merge_choose_output(self) -> None:
        """Handle Choose Output button click - opens file dialog for output selection."""
        output_path = filedialog.asksaveasfilename(
            title="Choose Output PDF File",
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
        )
        if output_path:
            self.merge_output_var.set(output_path)

    def _merge_run(self) -> None:
        """Handle Merge PDFs button click - merges selected PDFs."""
        # Get file paths from listbox
        file_paths = self.listbox_handler.get_all_files()

        if not file_paths:
            messagebox.showwarning(
                "No PDFs Selected",
                "Please add at least one PDF file to merge.",
            )
            return

        # Get output path
        output_path = self.merge_output_var.get().strip()
        if not output_path:
            messagebox.showwarning(
                "No Output File",
                "Please choose an output file for the merged PDF.",
            )
            return

        # Ensure output has .pdf extension
        if not output_path.lower().endswith(".pdf"):
            output_path += ".pdf"
            self.merge_output_var.set(output_path)

        # Perform merge
        try:
            self.controller.merge_pdfs(file_paths, output_path)
            messagebox.showinfo(
                "Success",
                f"PDFs merged successfully!\nOutput saved to:\n{output_path}",
            )
        except FileNotFoundError as e:
            messagebox.showerror("File Not Found", str(e))
        except ValueError as e:
            messagebox.showerror("Invalid PDF", str(e))
        except IOError as e:
            messagebox.showerror("IO Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred:\n{str(e)}")
