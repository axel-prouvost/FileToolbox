"""Excel Tab View - UI components for Excel file operations."""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from typing import Optional

from codes.presentation.controller.csv_tools_controller import CsvToolsController


class ExcelTabView(ttk.Frame):
    """View for the Excel tab - all features that take Excel as input."""

    def __init__(
        self, parent: ttk.Frame, controller: Optional[CsvToolsController] = None
    ) -> None:
        """
        Initialize the Excel tab view.

        Args:
            parent: Parent frame (notebook tab)
            controller: Controller instance for handling business logic
        """
        super().__init__(parent)
        self.controller = controller or CsvToolsController()
        self.current_file_path: Optional[str] = None
        self._build_ui()

    def _build_ui(self) -> None:
        """Build the Excel tab UI components."""
        # Top section: File selection
        top_frame = ttk.LabelFrame(self, text="File Selection")
        top_frame.pack(fill=tk.X, padx=10, pady=10)

        file_frame = ttk.Frame(top_frame)
        file_frame.pack(fill=tk.X, padx=8, pady=8)

        ttk.Label(file_frame, text="Excel File:").pack(side=tk.LEFT, padx=(0, 8))
        self.file_path_var = tk.StringVar()
        file_entry = ttk.Entry(file_frame, textvariable=self.file_path_var, state="readonly")
        file_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))
        ttk.Button(
            file_frame, text="Browse...", command=self._select_file
        ).pack(side=tk.LEFT)

        # Middle section: Conversion options
        conversion_frame = ttk.LabelFrame(self, text="Conversion Options")
        conversion_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Excel to CSV conversion
        csv_section = ttk.LabelFrame(conversion_frame, text="Excel to CSV")
        csv_section.pack(fill=tk.X, padx=8, pady=8)

        csv_output_frame = ttk.Frame(csv_section)
        csv_output_frame.pack(fill=tk.X, padx=8, pady=8)

        ttk.Label(csv_output_frame, text="Output CSV File:").pack(side=tk.LEFT, padx=(0, 8))
        self.csv_output_path_var = tk.StringVar()
        csv_output_entry = ttk.Entry(csv_output_frame, textvariable=self.csv_output_path_var)
        csv_output_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))

        ttk.Label(csv_output_frame, text="Separator:").pack(side=tk.LEFT, padx=(0, 8))
        self.csv_separator_var = tk.StringVar(value="comma")
        csv_separator_combo = ttk.Combobox(
            csv_output_frame,
            textvariable=self.csv_separator_var,
            values=["comma", "semicolon", "tab", "space", "pipe"],
            state="readonly",
            width=15,
        )
        csv_separator_combo.pack(side=tk.LEFT, padx=(0, 8))

        ttk.Label(csv_output_frame, text="Custom:").pack(side=tk.LEFT, padx=(0, 4))
        self.csv_custom_separator_var = tk.StringVar()
        csv_custom_entry = ttk.Entry(csv_output_frame, textvariable=self.csv_custom_separator_var, width=5)
        csv_custom_entry.pack(side=tk.LEFT, padx=(0, 8))

        ttk.Button(
            csv_output_frame, text="Choose CSV Output...", command=self._choose_csv_output
        ).pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(
            csv_output_frame, text="Convert to CSV", command=self._convert_to_csv
        ).pack(side=tk.LEFT)

        # Excel to JSON conversion
        json_section = ttk.LabelFrame(conversion_frame, text="Excel to JSON")
        json_section.pack(fill=tk.X, padx=8, pady=(0, 8))

        json_output_frame = ttk.Frame(json_section)
        json_output_frame.pack(fill=tk.X, padx=8, pady=8)

        ttk.Label(json_output_frame, text="Output JSON File:").pack(side=tk.LEFT, padx=(0, 8))
        self.json_output_path_var = tk.StringVar()
        json_output_entry = ttk.Entry(json_output_frame, textvariable=self.json_output_path_var)
        json_output_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))

        ttk.Label(json_output_frame, text="JSON Format:").pack(side=tk.LEFT, padx=(0, 8))
        self.json_format_var = tk.StringVar(value="objects")
        json_format_combo = ttk.Combobox(
            json_output_frame,
            textvariable=self.json_format_var,
            values=["array", "objects"],
            state="readonly",
            width=12,
        )
        json_format_combo.pack(side=tk.LEFT, padx=(0, 8))

        self.first_row_header_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            json_output_frame,
            text="First row as header",
            variable=self.first_row_header_var,
        ).pack(side=tk.LEFT, padx=(0, 8))

        ttk.Button(
            json_output_frame, text="Choose JSON Output...", command=self._choose_json_output
        ).pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(
            json_output_frame, text="Convert to JSON", command=self._convert_to_json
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

    def _choose_csv_output(self) -> None:
        """Handle Choose CSV Output button click."""
        output_path = filedialog.asksaveasfilename(
            title="Choose Output CSV File",
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("Text files", "*.txt"), ("All files", "*.*")],
        )
        if output_path:
            self.csv_output_path_var.set(output_path)

    def _choose_json_output(self) -> None:
        """Handle Choose JSON Output button click."""
        output_path = filedialog.asksaveasfilename(
            title="Choose Output JSON File",
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("Text files", "*.txt"), ("All files", "*.*")],
        )
        if output_path:
            self.json_output_path_var.set(output_path)

    def _get_csv_separator(self) -> str:
        """Get the CSV separator (from combo or custom entry)."""
        custom_sep = self.csv_custom_separator_var.get().strip()
        if custom_sep:
            return custom_sep
        return self.csv_separator_var.get()

    def _convert_to_csv(self) -> None:
        """Handle Convert to CSV button click."""
        if not self.current_file_path:
            messagebox.showwarning(
                "No File Selected",
                "Please select an Excel file first.",
            )
            return

        separator = self._get_csv_separator()
        if not separator:
            messagebox.showwarning(
                "No Separator",
                "Please select or enter a separator.",
            )
            return

        output_path = self.csv_output_path_var.get().strip()
        if not output_path:
            messagebox.showwarning(
                "No Output File",
                "Please choose an output file for the CSV file.",
            )
            return

        # Ensure output has .csv extension
        if not output_path.lower().endswith(".csv"):
            output_path += ".csv"
            self.csv_output_path_var.set(output_path)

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

    def _convert_to_json(self) -> None:
        """Handle Convert to JSON button click."""
        if not self.current_file_path:
            messagebox.showwarning(
                "No File Selected",
                "Please select an Excel file first.",
            )
            return

        output_path = self.json_output_path_var.get().strip()
        if not output_path:
            messagebox.showwarning(
                "No Output File",
                "Please choose an output file for the JSON file.",
            )
            return

        # Ensure output has .json extension
        if not output_path.lower().endswith(".json"):
            output_path += ".json"
            self.json_output_path_var.set(output_path)

        try:
            json_format = self.json_format_var.get()
            first_row_header = self.first_row_header_var.get()
            self.controller.convert_excel_to_json(
                self.current_file_path, output_path, json_format, first_row_header
            )
            messagebox.showinfo(
                "Success",
                f"Excel converted to JSON successfully!\nOutput saved to:\n{output_path}",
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

