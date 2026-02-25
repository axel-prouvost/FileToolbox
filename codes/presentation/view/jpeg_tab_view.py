"""JPEG Tab View - UI components for JPEG operations."""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path

from codes.presentation.controller.image_tools_controller import ImageToolsController


class JpegTabView(ttk.Frame):
    """View for the JPEG Tools tab."""

    def __init__(
        self, parent: ttk.Frame, controller: ImageToolsController
    ) -> None:
        """
        Initialize the JPEG tab view.

        Args:
            parent: Parent frame (notebook tab)
            controller: Controller instance for handling business logic
        """
        super().__init__(parent)
        self.controller = controller
        self._build_ui()

    def _build_ui(self) -> None:
        """Build the JPEG tab UI components."""
        main = ttk.Frame(self)
        main.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Source file row
        src_frame = ttk.LabelFrame(main, text="Source JPEG")
        src_frame.pack(fill=tk.X)

        self.jpeg_source_var = tk.StringVar()
        ttk.Entry(
            src_frame, textvariable=self.jpeg_source_var
        ).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=8, pady=8)
        ttk.Button(
            src_frame, text="Choose...", command=self._jpeg_choose_source
        ).pack(side=tk.LEFT, padx=(0, 8))

        # Operations frame
        ops_frame = ttk.LabelFrame(main, text="Operations")
        ops_frame.pack(fill=tk.X, pady=(10, 0))

        # Compress option
        compress_row = ttk.Frame(ops_frame)
        compress_row.pack(fill=tk.X, padx=8, pady=8)
        self.compress_var = tk.BooleanVar()
        ttk.Checkbutton(
            compress_row, text="Compress JPEG", variable=self.compress_var
        ).pack(side=tk.LEFT)
        ttk.Label(compress_row, text="Quality:").pack(side=tk.LEFT, padx=(20, 6))
        self.compress_quality_var = tk.StringVar(value="85")
        ttk.Entry(
            compress_row, textvariable=self.compress_quality_var, width=10
        ).pack(side=tk.LEFT)

        # Convert to PNG option
        convert_png_row = ttk.Frame(ops_frame)
        convert_png_row.pack(fill=tk.X, padx=8, pady=8)
        self.convert_png_var = tk.BooleanVar()
        ttk.Checkbutton(
            convert_png_row, text="Convert to PNG", variable=self.convert_png_var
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

        self.jpeg_output_dir_var = tk.StringVar()
        dir_row = ttk.Frame(out_frame)
        dir_row.pack(fill=tk.X, padx=8, pady=8)
        ttk.Label(dir_row, text="Directory:").pack(side=tk.LEFT)
        ttk.Entry(
            dir_row, textvariable=self.jpeg_output_dir_var
        ).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=6)
        ttk.Button(
            dir_row, text="Choose...", command=self._jpeg_choose_outdir
        ).pack(side=tk.LEFT)

        # Action
        ttk.Button(
            main, text="Process JPEG", command=self._jpeg_process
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

    def _jpeg_choose_source(self) -> None:
        """Handle Choose Source button click - opens file dialog for JPEG selection."""
        filename = filedialog.askopenfilename(
            title="Select JPEG File",
            filetypes=[("JPEG files", "*.jpg *.jpeg"), ("All files", "*.*")]
        )
        if filename:
            self.jpeg_source_var.set(filename)

    def _jpeg_choose_outdir(self) -> None:
        """Handle Choose Output Directory button click - opens directory dialog."""
        directory = filedialog.askdirectory(title="Select Output Directory")
        if directory:
            self.jpeg_output_dir_var.set(directory)

    def _jpeg_process(self) -> None:
        """Handle Process JPEG button click - processes JPEG based on selected operations."""
        source = self.jpeg_source_var.get().strip()
        output_dir = self.jpeg_output_dir_var.get().strip()
        compress = self.compress_var.get()
        convert_png = self.convert_png_var.get()
        convert_pdf = self.convert_pdf_var.get()

        # Validate inputs
        if not source:
            messagebox.showerror("Error", "Please select a source JPEG file.")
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

        if not (compress or convert_png or convert_pdf):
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
            
            output_path = str(Path(output_dir) / f"{source_stem}_compressed.jpg")
            success, message = self.controller.compress_jpeg(source, output_path, quality)
            results.append(("Compress JPEG", success, message))

        if convert_png:
            output_path = str(Path(output_dir) / f"{source_stem}.png")
            success, message = self.controller.convert_to_png(source, output_path)
            results.append(("Convert to PNG", success, message))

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

