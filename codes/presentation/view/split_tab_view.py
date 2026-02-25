"""Split Tab View - UI components for PDF splitting operations."""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from codes.presentation.controller.pdf_tools_controller import PdfToolsController


class SplitTabView(ttk.Frame):
    """View for the Split PDF tab."""

    def __init__(
        self, parent: ttk.Frame, controller: PdfToolsController
    ) -> None:
        """
        Initialize the split tab view.

        Args:
            parent: Parent frame (notebook tab)
            controller: Controller instance for handling business logic
        """
        super().__init__(parent)
        self.controller = controller
        self._build_ui()

    def _build_ui(self) -> None:
        """Build the split tab UI components."""
        main = ttk.Frame(self)
        main.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Source file row
        src_frame = ttk.LabelFrame(main, text="Source PDF")
        src_frame.pack(fill=tk.X)

        self.split_source_var = tk.StringVar()
        ttk.Entry(
            src_frame, textvariable=self.split_source_var
        ).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=8, pady=8)
        ttk.Button(
            src_frame, text="Choose...", command=self._split_choose_source
        ).pack(side=tk.LEFT, padx=(0, 8))

        # Ranges
        range_frame = ttk.LabelFrame(main, text="Page Ranges")
        range_frame.pack(fill=tk.X, pady=(10, 0))

        ttk.Label(
            range_frame, text="Enter ranges (e.g., 1-3,5,7-):"
        ).pack(anchor=tk.W, padx=8, pady=(8, 0))
        self.split_ranges_var = tk.StringVar()
        ttk.Entry(
            range_frame, textvariable=self.split_ranges_var
        ).pack(fill=tk.X, padx=8, pady=(0, 8))

        # Output directory and base name
        out_frame = ttk.LabelFrame(main, text="Output")
        out_frame.pack(fill=tk.X, pady=(10, 0))

        self.split_output_dir_var = tk.StringVar()
        dir_row = ttk.Frame(out_frame)
        dir_row.pack(fill=tk.X, padx=8, pady=8)
        ttk.Label(dir_row, text="Directory:").pack(side=tk.LEFT)
        ttk.Entry(
            dir_row, textvariable=self.split_output_dir_var
        ).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=6)
        ttk.Button(
            dir_row, text="Choose...", command=self._split_choose_outdir
        ).pack(side=tk.LEFT)

        base_row = ttk.Frame(out_frame)
        base_row.pack(fill=tk.X, padx=8, pady=(0, 8))
        ttk.Label(base_row, text="File base name:").pack(side=tk.LEFT)
        self.split_basename_var = tk.StringVar(value="split")
        ttk.Entry(
            base_row, textvariable=self.split_basename_var, width=20
        ).pack(side=tk.LEFT, padx=6)

        # Action
        ttk.Button(
            main, text="Split PDF", command=self._split_run
        ).pack(pady=12)

        hint = ttk.Label(
            main,
            text=(
                "Examples:\n"
                "- 1-3 (pages 1 to 3)\n"
                "- 5 (just page 5)\n"
                "- 7- (page 7 to end)\n"
                "- 1-3,7,9-12 (multiple groups)"
            ),
            justify=tk.LEFT,
        )
        hint.pack(anchor=tk.W)

    def _split_choose_source(self) -> None:
        """Handle Choose Source button click - opens file dialog for source selection."""
        source_path = filedialog.askopenfilename(
            title="Choose Source PDF File",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
        )
        if source_path:
            self.split_source_var.set(source_path)

    def _split_choose_outdir(self) -> None:
        """Handle Choose Output Directory button click - opens directory dialog."""
        output_dir = filedialog.askdirectory(title="Choose Output Directory")
        if output_dir:
            self.split_output_dir_var.set(output_dir)

    def _split_run(self) -> None:
        """Handle Split PDF button click - splits PDF based on page ranges."""
        # Get source path
        source_path = self.split_source_var.get().strip()
        if not source_path:
            messagebox.showwarning(
                "No Source File",
                "Please choose a source PDF file to split.",
            )
            return

        # Get page ranges
        ranges_text = self.split_ranges_var.get().strip()
        if not ranges_text:
            messagebox.showwarning(
                "No Page Ranges",
                "Please enter page ranges to split (e.g., 1-3,5,7-).",
            )
            return

        # Get output directory
        output_dir = self.split_output_dir_var.get().strip()
        if not output_dir:
            messagebox.showwarning(
                "No Output Directory",
                "Please choose an output directory for the split PDFs.",
            )
            return

        # Get basename
        basename = self.split_basename_var.get().strip()
        if not basename:
            basename = "split"

        # Perform split
        try:
            self.controller.split_pdf(source_path, ranges_text, output_dir, basename)
            messagebox.showinfo(
                "Success",
                f"PDF split successfully!\nOutput files saved to:\n{output_dir}",
            )
        except FileNotFoundError as e:
            messagebox.showerror("File Not Found", str(e))
        except ValueError as e:
            messagebox.showerror("Invalid Input", str(e))
        except IOError as e:
            messagebox.showerror("IO Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred:\n{str(e)}")
