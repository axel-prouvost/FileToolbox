"""JSON Tab View - UI components for JSON file operations."""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from typing import Optional

from codes.presentation.controller.csv_tools_controller import CsvToolsController


class JsonTabView(ttk.Frame):
    """View for the JSON tab - all features that take JSON as input."""

    def __init__(
        self, parent: ttk.Frame, controller: Optional[CsvToolsController] = None
    ) -> None:
        """
        Initialize the JSON tab view.

        Args:
            parent: Parent frame (notebook tab)
            controller: Controller instance for handling business logic
        """
        super().__init__(parent)
        self.controller = controller or CsvToolsController()
        self.current_file_path: Optional[str] = None
        self._build_ui()

    def _build_ui(self) -> None:
        """Build the JSON tab UI components."""
        # Top section: File selection
        top_frame = ttk.LabelFrame(self, text="File Selection")
        top_frame.pack(fill=tk.X, padx=10, pady=10)

        file_frame = ttk.Frame(top_frame)
        file_frame.pack(fill=tk.X, padx=8, pady=8)

        ttk.Label(file_frame, text="JSON File:").pack(side=tk.LEFT, padx=(0, 8))
        self.file_path_var = tk.StringVar()
        file_entry = ttk.Entry(file_frame, textvariable=self.file_path_var, state="readonly")
        file_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))
        ttk.Button(
            file_frame, text="Browse...", command=self._select_file
        ).pack(side=tk.LEFT)

        # Middle section: Conversion options
        conversion_frame = ttk.LabelFrame(self, text="Conversion Options")
        conversion_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # JSON to CSV conversion
        csv_section = ttk.LabelFrame(conversion_frame, text="JSON to CSV")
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

        # JSON to Excel conversion
        excel_section = ttk.LabelFrame(conversion_frame, text="JSON to Excel")
        excel_section.pack(fill=tk.X, padx=8, pady=(0, 8))

        excel_output_frame = ttk.Frame(excel_section)
        excel_output_frame.pack(fill=tk.X, padx=8, pady=8)

        ttk.Label(excel_output_frame, text="Output Excel File:").pack(side=tk.LEFT, padx=(0, 8))
        self.excel_output_path_var = tk.StringVar()
        excel_output_entry = ttk.Entry(excel_output_frame, textvariable=self.excel_output_path_var)
        excel_output_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))
        ttk.Button(
            excel_output_frame, text="Choose Excel Output...", command=self._choose_excel_output
        ).pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(
            excel_output_frame, text="Convert to Excel", command=self._convert_to_excel
        ).pack(side=tk.LEFT)

    def _select_file(self) -> None:
        """Handle file selection button click."""
        file_path = filedialog.askopenfilename(
            title="Select JSON File",
            filetypes=[
                ("JSON files", "*.json"),
                ("Text files", "*.txt"),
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

    def _choose_excel_output(self) -> None:
        """Handle Choose Excel Output button click."""
        output_path = filedialog.asksaveasfilename(
            title="Choose Output Excel File",
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
        )
        if output_path:
            self.excel_output_path_var.set(output_path)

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
                "Please select a JSON file first.",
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
            self.controller.convert_json_to_csv(
                self.current_file_path, separator, output_path
            )
            messagebox.showinfo(
                "Success",
                f"JSON converted to CSV successfully!\nOutput saved to:\n{output_path}",
            )
        except FileNotFoundError as e:
            messagebox.showerror("File Not Found", str(e))
        except ValueError as e:
            messagebox.showerror("Invalid JSON File", str(e))
        except IOError as e:
            messagebox.showerror("IO Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred:\n{str(e)}")

    def _convert_to_excel(self) -> None:
        """Handle Convert to Excel button click."""
        if not self.current_file_path:
            messagebox.showwarning(
                "No File Selected",
                "Please select a JSON file first.",
            )
            return

        output_path = self.excel_output_path_var.get().strip()
        if not output_path:
            messagebox.showwarning(
                "No Output File",
                "Please choose an output file for the Excel file.",
            )
            return

        # Ensure output has .xlsx extension
        if not output_path.lower().endswith(".xlsx"):
            output_path += ".xlsx"
            self.excel_output_path_var.set(output_path)

        try:
            self.controller.convert_json_to_excel(
                self.current_file_path, output_path
            )
            messagebox.showinfo(
                "Success",
                f"JSON converted to Excel successfully!\nOutput saved to:\n{output_path}",
            )
        except FileNotFoundError as e:
            messagebox.showerror("File Not Found", str(e))
        except ValueError as e:
            messagebox.showerror("Invalid JSON File", str(e))
        except ImportError as e:
            messagebox.showerror(
                "Missing Dependency",
                f"{str(e)}\n\nPlease install openpyxl: pip install openpyxl",
            )
        except IOError as e:
            messagebox.showerror("IO Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred:\n{str(e)}")

