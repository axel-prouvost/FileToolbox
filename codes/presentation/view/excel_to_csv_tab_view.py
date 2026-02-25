"""Excel to CSV Tab View - UI components for Excel to CSV conversion."""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from typing import Optional

from codes.presentation.controller.csv_tools_controller import CsvToolsController


class ExcelToCsvTabView(ttk.Frame):
    """View for the Excel to CSV conversion tab."""

    def __init__(
        self, parent: ttk.Frame, controller: Optional[CsvToolsController] = None
    ) -> None:
        """
        Initialize the Excel to CSV tab view.

        Args:
            parent: Parent frame (notebook tab)
            controller: Controller instance for handling business logic
        """
        super().__init__(parent)
        self.controller = controller or CsvToolsController()
        self.current_file_path: Optional[str] = None
        self._build_ui()

    def _build_ui(self) -> None:
        """Build the Excel to CSV tab UI components."""
        # Top section: File selection
        top_frame = ttk.LabelFrame(self, text="File Selection")
        top_frame.pack(fill=tk.X, padx=10, pady=10)

        # Excel file selection
        file_frame = ttk.Frame(top_frame)
        file_frame.pack(fill=tk.X, padx=8, pady=8)

        ttk.Label(file_frame, text="Excel File:").pack(side=tk.LEFT, padx=(0, 8))
        self.file_path_var = tk.StringVar()
        file_entry = ttk.Entry(file_frame, textvariable=self.file_path_var, state="readonly")
        file_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))
        ttk.Button(
            file_frame, text="Browse...", command=self._select_file
        ).pack(side=tk.LEFT)

        # Middle section: Output options
        options_frame = ttk.LabelFrame(self, text="Output Options")
        options_frame.pack(fill=tk.X, padx=10, pady=10)

        # Output CSV file
        output_frame = ttk.Frame(options_frame)
        output_frame.pack(fill=tk.X, padx=8, pady=8)

        ttk.Label(output_frame, text="Output CSV File:").pack(side=tk.LEFT, padx=(0, 8))
        self.output_path_var = tk.StringVar()
        output_entry = ttk.Entry(output_frame, textvariable=self.output_path_var)
        output_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))
        ttk.Button(
            output_frame, text="Choose Output...", command=self._choose_output
        ).pack(side=tk.LEFT)

        # Separator selection
        separator_frame = ttk.Frame(options_frame)
        separator_frame.pack(fill=tk.X, padx=8, pady=(0, 8))

        ttk.Label(separator_frame, text="Output Separator:").pack(side=tk.LEFT, padx=(0, 8))

        self.separator_var = tk.StringVar(value="comma")
        separator_combo = ttk.Combobox(
            separator_frame,
            textvariable=self.separator_var,
            values=["comma", "semicolon", "tab", "space", "pipe"],
            state="readonly",
            width=15,
        )
        separator_combo.pack(side=tk.LEFT, padx=(0, 8))

        # Custom separator entry
        ttk.Label(separator_frame, text="Custom:").pack(side=tk.LEFT, padx=(0, 4))
        self.custom_separator_var = tk.StringVar()
        custom_entry = ttk.Entry(separator_frame, textvariable=self.custom_separator_var, width=5)
        custom_entry.pack(side=tk.LEFT, padx=(0, 8))

        # Convert button
        convert_frame = ttk.Frame(options_frame)
        convert_frame.pack(fill=tk.X, padx=8, pady=(0, 8))

        ttk.Button(
            convert_frame, text="Convert Excel to CSV", command=self._convert_to_csv
        ).pack(side=tk.LEFT)

    def _select_file(self) -> None:
        """Handle file selection button click."""
        file_path = filedialog.askopenfilename(
            title="Select Excel File",
            filetypes=[
                ("Excel files", "*.xlsx *.xls"),
                ("Excel 2007+ files", "*.xlsx"),
                ("Excel 97-2003 files", "*.xls"),
                ("All files", "*.*"),
            ],
        )
        if file_path:
            self.file_path_var.set(file_path)
            self.current_file_path = file_path

    def _choose_output(self) -> None:
        """Handle Choose Output button click."""
        output_path = filedialog.asksaveasfilename(
            title="Choose Output CSV File",
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("Text files", "*.txt"), ("All files", "*.*")],
        )
        if output_path:
            self.output_path_var.set(output_path)

    def _get_separator(self) -> str:
        """Get the separator (from combo or custom entry)."""
        custom_sep = self.custom_separator_var.get().strip()
        if custom_sep:
            return custom_sep
        return self.separator_var.get()

    def _convert_to_csv(self) -> None:
        """Handle Convert to CSV button click."""
        if not self.current_file_path:
            messagebox.showwarning(
                "No File Selected",
                "Please select an Excel file first.",
            )
            return

        separator = self._get_separator()
        if not separator:
            messagebox.showwarning(
                "No Separator",
                "Please select or enter a separator.",
            )
            return

        output_path = self.output_path_var.get().strip()
        if not output_path:
            messagebox.showwarning(
                "No Output File",
                "Please choose an output file for the CSV file.",
            )
            return

        # Ensure output has .csv extension
        if not output_path.lower().endswith(".csv"):
            output_path += ".csv"
            self.output_path_var.set(output_path)

        try:
            self.controller.convert_excel_to_csv(
                self.current_file_path, separator, output_path
            )
            messagebox.showinfo(
                "Success",
                f"Excel converted to CSV successfully!\nOutput saved to:\n{output_path}",
            )
        except FileNotFoundError as e:
            messagebox.showerror("File Not Found", str(e))
        except ValueError as e:
            messagebox.showerror("Invalid Excel File", str(e))
        except ImportError as e:
            messagebox.showerror(
                "Missing Dependency",
                f"{str(e)}\n\nPlease install openpyxl: pip install openpyxl",
            )
        except IOError as e:
            messagebox.showerror("IO Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred:\n{str(e)}")

