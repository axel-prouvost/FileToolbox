"""Compress Tab View - UI components for PDF compression operations."""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path

from codes.presentation.controller.pdf_tools_controller import PdfToolsController


class CompressTabView(ttk.Frame):
    """View for the Compress PDF tab."""

    def __init__(
        self, parent: ttk.Frame, controller: PdfToolsController
    ) -> None:
        """
        Initialize the compress tab view.

        Args:
            parent: Parent frame (notebook tab)
            controller: Controller instance for handling business logic
        """
        super().__init__(parent)
        self.controller = controller
        self._build_ui()

    def _build_ui(self) -> None:
        """Build the compress tab UI components."""
        main = ttk.Frame(self)
        main.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Source file row
        src_frame = ttk.LabelFrame(main, text="Source PDF")
        src_frame.pack(fill=tk.X)

        self.compress_source_var = tk.StringVar()
        ttk.Entry(
            src_frame, textvariable=self.compress_source_var
        ).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=8, pady=8)
        ttk.Button(
            src_frame, text="Choose...", command=self._compress_choose_source
        ).pack(side=tk.LEFT, padx=(0, 8))

        # Compression settings
        settings_frame = ttk.LabelFrame(main, text="Compression Settings")
        settings_frame.pack(fill=tk.X, pady=(10, 0))

        # Quality selection
        quality_row = ttk.Frame(settings_frame)
        quality_row.pack(fill=tk.X, padx=8, pady=8)
        ttk.Label(quality_row, text="Quality:").pack(side=tk.LEFT)
        self.compress_quality_var = tk.StringVar(value="70")
        quality_entry = ttk.Entry(
            quality_row, textvariable=self.compress_quality_var, width=10
        )
        quality_entry.pack(side=tk.LEFT, padx=(6, 0))

        # Quality description
        quality_desc = ttk.Label(
            quality_row,
            text="(1-100, lower = smaller file, higher = better quality)",
            font=("TkDefaultFont", 8),
        )
        quality_desc.pack(side=tk.LEFT, padx=(10, 0))

        # Quality intensity labels
        intensity_frame = ttk.Frame(settings_frame)
        intensity_frame.pack(fill=tk.X, padx=8, pady=(0, 8))
        ttk.Label(
            intensity_frame,
            text="Intensity: 1-30 (High compression) | 31-70 (Medium) | 71-100 (Low compression)",
            font=("TkDefaultFont", 8),
            foreground="gray",
        ).pack(anchor=tk.W)

        # Output
        out_frame = ttk.LabelFrame(main, text="Output")
        out_frame.pack(fill=tk.X, pady=(10, 0))

        self.compress_output_var = tk.StringVar()
        ttk.Entry(
            out_frame, textvariable=self.compress_output_var
        ).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=8, pady=8)
        ttk.Button(
            out_frame, text="Choose...", command=self._compress_choose_output
        ).pack(side=tk.LEFT, padx=(0, 8))

        # Action
        ttk.Button(
            main, text="Compress PDF", command=self._compress_run
        ).pack(pady=12)

        hint = ttk.Label(
            main,
            text=(
                "Tips:\n"
                "- Quality 1-30: Maximum compression (smallest file)\n"
                "- Quality 31-70: Balanced compression (recommended)\n"
                "- Quality 71-100: Minimal compression (best quality)\n"
                "- Choose an output .pdf file before compressing"
            ),
            justify=tk.LEFT,
        )
        hint.pack(anchor=tk.W)

    def _compress_choose_source(self) -> None:
        """Handle Choose Source button click - opens file dialog for source selection."""
        source_path = filedialog.askopenfilename(
            title="Choose Source PDF File",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
        )
        if source_path:
            self.compress_source_var.set(source_path)
            # Auto-suggest output path
            if not self.compress_output_var.get():
                source = Path(source_path)
                output_path = source.parent / f"{source.stem}_compressed.pdf"
                self.compress_output_var.set(str(output_path))

    def _compress_choose_output(self) -> None:
        """Handle Choose Output button click - opens file dialog for output selection."""
        output_path = filedialog.asksaveasfilename(
            title="Choose Output PDF File",
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
        )
        if output_path:
            self.compress_output_var.set(output_path)

    def _compress_run(self) -> None:
        """Handle Compress PDF button click - compresses PDF based on quality setting."""
        # Get source path
        source_path = self.compress_source_var.get().strip()
        if not source_path:
            messagebox.showwarning(
                "No Source File",
                "Please choose a source PDF file to compress.",
            )
            return

        if not Path(source_path).exists():
            messagebox.showerror(
                "File Not Found", f"Source file does not exist: {source_path}"
            )
            return

        # Get quality
        try:
            quality = int(self.compress_quality_var.get())
            if not (1 <= quality <= 100):
                raise ValueError()
        except ValueError:
            messagebox.showerror(
                "Invalid Quality",
                "Quality must be a number between 1 and 100.",
            )
            return

        # Get output path
        output_path = self.compress_output_var.get().strip()
        if not output_path:
            messagebox.showwarning(
                "No Output File",
                "Please choose an output file for the compressed PDF.",
            )
            return

        # Ensure output has .pdf extension
        if not output_path.lower().endswith(".pdf"):
            output_path += ".pdf"
            self.compress_output_var.set(output_path)

        # Perform compression
        try:
            success, message = self.controller.compress_pdf(
                source_path, output_path, quality
            )
            if success:
                messagebox.showinfo(
                    "Success",
                    f"PDF compressed successfully!\n\n{message}",
                )
            else:
                messagebox.showerror("Compression Failed", message)
        except FileNotFoundError as e:
            messagebox.showerror("File Not Found", str(e))
        except ValueError as e:
            messagebox.showerror("Invalid Input", str(e))
        except IOError as e:
            messagebox.showerror("IO Error", str(e))
        except Exception as e:
            messagebox.showerror(
                "Error", f"An unexpected error occurred:\n{str(e)}"
            )

