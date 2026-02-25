"""PNG Tab View - UI components for PNG operations."""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path

from codes.presentation.controller.image_tools_controller import ImageToolsController


class PngTabView(ttk.Frame):
    """View for the PNG Tools tab."""

    def __init__(
        self, parent: ttk.Frame, controller: ImageToolsController
    ) -> None:
        """
        Initialize the PNG tab view.

        Args:
            parent: Parent frame (notebook tab)
            controller: Controller instance for handling business logic
        """
        super().__init__(parent)
        self.controller = controller
        self._build_ui()

    def _build_ui(self) -> None:
        """Build the PNG tab UI components."""
        main = ttk.Frame(self)
        main.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Source file row
        src_frame = ttk.LabelFrame(main, text="Source PNG")
        src_frame.pack(fill=tk.X)

        self.png_source_var = tk.StringVar()
        ttk.Entry(
            src_frame, textvariable=self.png_source_var
        ).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=8, pady=8)
        ttk.Button(
            src_frame, text="Choose...", command=self._png_choose_source
        ).pack(side=tk.LEFT, padx=(0, 8))

        # Operations frame
        ops_frame = ttk.LabelFrame(main, text="Operations")
        ops_frame.pack(fill=tk.X, pady=(10, 0))

        # Compress option
        compress_row = ttk.Frame(ops_frame)
        compress_row.pack(fill=tk.X, padx=8, pady=8)
        self.compress_var = tk.BooleanVar()
        ttk.Checkbutton(
            compress_row, text="Compress PNG", variable=self.compress_var
        ).pack(side=tk.LEFT)
        ttk.Label(compress_row, text="Quality:").pack(side=tk.LEFT, padx=(20, 6))
        self.compress_quality_var = tk.StringVar(value="85")
        ttk.Entry(compress_row, textvariable=self.compress_quality_var, width=10).pack(side=tk.LEFT)

        # Convert to JPEG option
        convert_jpeg_row = ttk.Frame(ops_frame)
        convert_jpeg_row.pack(fill=tk.X, padx=8, pady=8)
        self.convert_jpeg_var = tk.BooleanVar()
        ttk.Checkbutton(
            convert_jpeg_row, text="Convert to JPEG", variable=self.convert_jpeg_var
        ).pack(side=tk.LEFT)

        # Convert to PDF option
        convert_pdf_row = ttk.Frame(ops_frame)
        convert_pdf_row.pack(fill=tk.X, padx=8, pady=8)
        self.convert_pdf_var = tk.BooleanVar()
        ttk.Checkbutton(
            convert_pdf_row, text="Convert to PDF", variable=self.convert_pdf_var
        ).pack(side=tk.LEFT)

        # Output
        out_frame = ttk.LabelFrame(main, text="Output")
        out_frame.pack(fill=tk.X, pady=(10, 0))

        self.png_output_dir_var = tk.StringVar()
        dir_row = ttk.Frame(out_frame)
        dir_row.pack(fill=tk.X, padx=8, pady=8)
        ttk.Label(dir_row, text="Directory:").pack(side=tk.LEFT)
        ttk.Entry(
            dir_row, textvariable=self.png_output_dir_var
        ).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=6)
        ttk.Button(
            dir_row, text="Choose...", command=self._png_choose_outdir
        ).pack(side=tk.LEFT)

        # Action
        ttk.Button(
            main, text="Process PNG", command=self._png_process
        ).pack(pady=12)

        hint = ttk.Label(
            main,
            text=(
                "Tips:\n"
                "- Select one or more operations\n"
                "- Quality: 1-100 (higher = better quality, larger file)\n"
                "- Output files will be saved in the chosen directory"
            ),
            justify=tk.LEFT,
        )
        hint.pack(anchor=tk.W)

    def _png_choose_source(self) -> None:
        """Handle Choose Source button click - opens file dialog for PNG selection."""
        filename = filedialog.askopenfilename(
            title="Select PNG File",
            filetypes=[("PNG files", "*.png"), ("All files", "*.*")]
        )
        if filename:
            self.png_source_var.set(filename)

    def _png_choose_outdir(self) -> None:
        """Handle Choose Output Directory button click - opens directory dialog."""
        directory = filedialog.askdirectory(title="Select Output Directory")
        if directory:
            self.png_output_dir_var.set(directory)

    def _png_process(self) -> None:
        """Handle Process PNG button click - processes PNG based on selected operations."""
        source = self.png_source_var.get().strip()
        output_dir = self.png_output_dir_var.get().strip()
        compress = self.compress_var.get()
        convert_jpeg = self.convert_jpeg_var.get()
        convert_pdf = self.convert_pdf_var.get()

        # Validate inputs
        if not source:
            messagebox.showerror("Error", "Please select a source PNG file.")
            return

        if not Path(source).exists():
            messagebox.showerror("Error", f"Source file does not exist: {source}")
            return

        if not output_dir:
            messagebox.showerror("Error", "Please select an output directory.")
            return

        if not Path(output_dir).exists():
            messagebox.showerror("Error", f"Output directory does not exist: {output_dir}")
            return

        if not (compress or convert_jpeg or convert_pdf):
            messagebox.showwarning("Warning", "Please select at least one operation.")
            return

        # Get source file name without extension
        source_path = Path(source)
        source_stem = source_path.stem

        # Process each selected operation
        results = []
        
        if compress:
            try:
                quality = int(self.compress_quality_var.get())
            except ValueError:
                messagebox.showerror("Error", "Quality must be a number between 1 and 100.")
                return
            
            output_path = str(Path(output_dir) / f"{source_stem}_compressed.png")
            success, message = self.controller.compress_png(source, output_path, quality)
            results.append(("Compress PNG", success, message))

        if convert_jpeg:
            try:
                quality = int(self.compress_quality_var.get())
            except ValueError:
                quality = 90
            
            output_path = str(Path(output_dir) / f"{source_stem}.jpg")
            success, message = self.controller.convert_to_jpeg(source, output_path, quality)
            results.append(("Convert to JPEG", success, message))

        if convert_pdf:
            output_path = str(Path(output_dir) / f"{source_stem}.pdf")
            success, message = self.controller.convert_to_pdf(source, output_path)
            results.append(("Convert to PDF", success, message))

        # Show results
        success_count = sum(1 for _, success, _ in results if success)
        total_count = len(results)
        
        if success_count == total_count:
            messagebox.showinfo(
                "Success",
                f"All operations completed successfully!\n\n" +
                "\n".join(f"✓ {op}: {msg}" for op, _, msg in results)
            )
        else:
            error_msg = "\n".join(
                f"{'✓' if success else '✗'} {op}: {msg}"
                for op, success, msg in results
            )
            messagebox.showwarning(
                "Partial Success",
                f"Completed {success_count}/{total_count} operations:\n\n{error_msg}"
            )

