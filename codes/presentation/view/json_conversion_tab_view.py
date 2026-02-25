"""JSON Conversion Tab View - UI components for CSV/Excel to/from JSON conversion."""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from typing import Optional

from codes.presentation.controller.csv_tools_controller import CsvToolsController


class JsonConversionTabView(ttk.Frame):
    """View for the JSON conversion tab."""

    def __init__(
        self, parent: ttk.Frame, controller: Optional[CsvToolsController] = None
    ) -> None:
        """
        Initialize the JSON conversion tab view.

        Args:
            parent: Parent frame (notebook tab)
            controller: Controller instance for handling business logic
        """
        super().__init__(parent)
        self.controller = controller or CsvToolsController()
        self.current_file_path: Optional[str] = None
        self._build_ui()

    def _build_ui(self) -> None:
        """Build the JSON conversion tab UI components."""
        # Top section: Conversion direction
        direction_frame = ttk.LabelFrame(self, text="Conversion Direction")
        direction_frame.pack(fill=tk.X, padx=10, pady=10)

        self.conversion_direction = tk.StringVar(value="to_json")
        ttk.Radiobutton(
            direction_frame,
            text="CSV/Excel → JSON",
            variable=self.conversion_direction,
            value="to_json",
            command=self._on_direction_changed,
        ).pack(side=tk.LEFT, padx=8, pady=8)
        ttk.Radiobutton(
            direction_frame,
            text="JSON → CSV/Excel",
            variable=self.conversion_direction,
            value="from_json",
            command=self._on_direction_changed,
        ).pack(side=tk.LEFT, padx=8, pady=8)

        # File selection section
        file_frame = ttk.LabelFrame(self, text="File Selection")
        file_frame.pack(fill=tk.X, padx=10, pady=10)

        input_file_frame = ttk.Frame(file_frame)
        input_file_frame.pack(fill=tk.X, padx=8, pady=8)

        self.input_label = ttk.Label(input_file_frame, text="Input File:")
        self.input_label.pack(side=tk.LEFT, padx=(0, 8))
        self.file_path_var = tk.StringVar()
        file_entry = ttk.Entry(input_file_frame, textvariable=self.file_path_var, state="readonly")
        file_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))
        self.browse_button = ttk.Button(
            input_file_frame, text="Browse...", command=self._select_file
        )
        self.browse_button.pack(side=tk.LEFT)

        # Options section
        self.options_frame = ttk.LabelFrame(self, text="Options")
        self.options_frame.pack(fill=tk.X, padx=10, pady=10)

        # To JSON options
        self.to_json_options_frame = ttk.Frame(self.options_frame)
        self._build_to_json_options()

        # From JSON options
        self.from_json_options_frame = ttk.Frame(self.options_frame)
        self._build_from_json_options()

        # Output section
        output_frame = ttk.LabelFrame(self, text="Output")
        output_frame.pack(fill=tk.X, padx=10, pady=10)

        output_file_frame = ttk.Frame(output_frame)
        output_file_frame.pack(fill=tk.X, padx=8, pady=8)

        ttk.Label(output_file_frame, text="Output File:").pack(side=tk.LEFT, padx=(0, 8))
        self.output_path_var = tk.StringVar()
        output_entry = ttk.Entry(output_file_frame, textvariable=self.output_path_var)
        output_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))
        ttk.Button(
            output_file_frame, text="Choose Output...", command=self._choose_output
        ).pack(side=tk.LEFT)

        # Convert button
        convert_frame = ttk.Frame(self)
        convert_frame.pack(fill=tk.X, padx=10, pady=10)

        self.convert_button = ttk.Button(
            convert_frame, text="Convert to JSON", command=self._convert
        )
        self.convert_button.pack(side=tk.LEFT)

        # Update UI based on initial direction
        self._on_direction_changed()

    def _build_to_json_options(self) -> None:
        """Build options for CSV/Excel to JSON conversion."""
        # JSON format type
        format_frame = ttk.Frame(self.to_json_options_frame)
        format_frame.pack(fill=tk.X, padx=8, pady=8)

        ttk.Label(format_frame, text="JSON Format:").pack(side=tk.LEFT, padx=(0, 8))
        self.json_format_var = tk.StringVar(value="objects")
        format_combo = ttk.Combobox(
            format_frame,
            textvariable=self.json_format_var,
            values=["array", "objects"],
            state="readonly",
            width=15,
        )
        format_combo.pack(side=tk.LEFT, padx=(0, 8))

        # First row as header checkbox
        self.first_row_header_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            format_frame,
            text="First row as header (for objects format)",
            variable=self.first_row_header_var,
        ).pack(side=tk.LEFT, padx=(8, 0))

        # CSV separator selection (only needed for CSV files)
        separator_frame = ttk.Frame(self.to_json_options_frame)
        separator_frame.pack(fill=tk.X, padx=8, pady=(0, 8))

        ttk.Label(separator_frame, text="CSV Separator (if CSV file):").pack(side=tk.LEFT, padx=(0, 8))
        self.csv_separator_var = tk.StringVar(value="comma")
        csv_separator_combo = ttk.Combobox(
            separator_frame,
            textvariable=self.csv_separator_var,
            values=["comma", "semicolon", "tab", "space", "pipe"],
            state="readonly",
            width=15,
        )
        csv_separator_combo.pack(side=tk.LEFT, padx=(0, 8))

        # Custom CSV separator entry
        ttk.Label(separator_frame, text="Custom:").pack(side=tk.LEFT, padx=(0, 4))
        self.csv_custom_separator_var = tk.StringVar()
        csv_custom_entry = ttk.Entry(separator_frame, textvariable=self.csv_custom_separator_var, width=5)
        csv_custom_entry.pack(side=tk.LEFT, padx=(0, 8))

    def _build_from_json_options(self) -> None:
        """Build options for JSON to CSV/Excel conversion."""
        # Output format
        format_frame = ttk.Frame(self.from_json_options_frame)
        format_frame.pack(fill=tk.X, padx=8, pady=8)

        ttk.Label(format_frame, text="Output Format:").pack(side=tk.LEFT, padx=(0, 8))
        self.output_format_var = tk.StringVar(value="csv")
        format_combo = ttk.Combobox(
            format_frame,
            textvariable=self.output_format_var,
            values=["csv", "excel"],
            state="readonly",
            width=15,
        )
        format_combo.pack(side=tk.LEFT, padx=(0, 8))

        # Separator selection (for CSV output)
        separator_frame = ttk.Frame(self.from_json_options_frame)
        separator_frame.pack(fill=tk.X, padx=8, pady=(0, 8))

        ttk.Label(separator_frame, text="CSV Separator:").pack(side=tk.LEFT, padx=(0, 8))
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

    def _on_direction_changed(self) -> None:
        """Handle conversion direction change."""
        direction = self.conversion_direction.get()
        self.current_file_path = None
        self.file_path_var.set("")

        if direction == "to_json":
            # Show to JSON options, hide from JSON options
            self.to_json_options_frame.pack(fill=tk.X, padx=8, pady=8)
            self.from_json_options_frame.pack_forget()
            self.convert_button.config(text="Convert to JSON")
            self.input_label.config(text="Input CSV/Excel File:")
        else:  # from_json
            # Show from JSON options, hide to JSON options
            self.from_json_options_frame.pack(fill=tk.X, padx=8, pady=8)
            self.to_json_options_frame.pack_forget()
            self.convert_button.config(text="Convert from JSON")
            self.input_label.config(text="Input JSON File:")

    def _select_file(self) -> None:
        """Handle file selection button click."""
        direction = self.conversion_direction.get()
        if direction == "to_json":
            file_path = filedialog.askopenfilename(
                title="Select CSV or Excel File",
                filetypes=[
                    ("CSV files", "*.csv"),
                    ("Excel files", "*.xlsx *.xls"),
                    ("Text files", "*.txt"),
                    ("All files", "*.*"),
                ],
            )
        else:  # from_json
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

    def _choose_output(self) -> None:
        """Handle Choose Output button click."""
        direction = self.conversion_direction.get()
        if direction == "to_json":
            output_path = filedialog.asksaveasfilename(
                title="Choose Output JSON File",
                defaultextension=".json",
                filetypes=[("JSON files", "*.json"), ("Text files", "*.txt"), ("All files", "*.*")],
            )
        else:  # from_json
            output_format = self.output_format_var.get()
            if output_format == "csv":
                output_path = filedialog.asksaveasfilename(
                    title="Choose Output CSV File",
                    defaultextension=".csv",
                    filetypes=[("CSV files", "*.csv"), ("Text files", "*.txt"), ("All files", "*.*")],
                )
            else:  # excel
                output_path = filedialog.asksaveasfilename(
                    title="Choose Output Excel File",
                    defaultextension=".xlsx",
                    filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
                )

        if output_path:
            self.output_path_var.set(output_path)

    def _get_separator(self) -> str:
        """Get the separator (from combo or custom entry) - for JSON to CSV/Excel."""
        custom_sep = self.custom_separator_var.get().strip()
        if custom_sep:
            return custom_sep
        return self.separator_var.get()

    def _get_csv_separator(self) -> str:
        """Get the CSV separator (from combo or custom entry) - for CSV to JSON."""
        custom_sep = self.csv_custom_separator_var.get().strip()
        if custom_sep:
            return custom_sep
        return self.csv_separator_var.get()

    def _convert(self) -> None:
        """Handle Convert button click."""
        if not self.current_file_path:
            messagebox.showwarning(
                "No File Selected",
                "Please select an input file first.",
            )
            return

        output_path = self.output_path_var.get().strip()
        if not output_path:
            messagebox.showwarning(
                "No Output File",
                "Please choose an output file.",
            )
            return

        direction = self.conversion_direction.get()

        try:
            if direction == "to_json":
                # Ensure output has .json extension
                if not output_path.lower().endswith(".json"):
                    output_path += ".json"
                    self.output_path_var.set(output_path)

                # Determine if input is CSV or Excel
                file_ext = self.current_file_path.lower()
                json_format = self.json_format_var.get()
                first_row_header = self.first_row_header_var.get()

                if file_ext.endswith((".xlsx", ".xls")):
                    # Excel file
                    self.controller.convert_excel_to_json(
                        self.current_file_path, output_path, json_format, first_row_header
                    )
                else:
                    # CSV file - need separator
                    csv_separator = self._get_csv_separator()
                    if not csv_separator:
                        messagebox.showwarning(
                            "No Separator",
                            "Please select or enter a separator for CSV files.",
                        )
                        return
                    self.controller.convert_csv_to_json(
                        self.current_file_path, csv_separator, output_path, json_format, first_row_header
                    )

                messagebox.showinfo(
                    "Success",
                    f"File converted to JSON successfully!\nOutput saved to:\n{output_path}",
                )
            else:  # from_json
                output_format = self.output_format_var.get()
                if output_format == "csv":
                    # Ensure output has .csv extension
                    if not output_path.lower().endswith(".csv"):
                        output_path += ".csv"
                        self.output_path_var.set(output_path)

                    separator = self._get_separator()
                    if not separator:
                        messagebox.showwarning(
                            "No Separator",
                            "Please select or enter a separator.",
                        )
                        return

                    self.controller.convert_json_to_csv(
                        self.current_file_path, separator, output_path
                    )
                else:  # excel
                    # Ensure output has .xlsx extension
                    if not output_path.lower().endswith(".xlsx"):
                        output_path += ".xlsx"
                        self.output_path_var.set(output_path)

                    self.controller.convert_json_to_excel(
                        self.current_file_path, output_path
                    )

                messagebox.showinfo(
                    "Success",
                    f"JSON converted successfully!\nOutput saved to:\n{output_path}",
                )

        except FileNotFoundError as e:
            messagebox.showerror("File Not Found", str(e))
        except ValueError as e:
            messagebox.showerror("Invalid File", str(e))
        except ImportError as e:
            messagebox.showerror(
                "Missing Dependency",
                f"{str(e)}\n\nPlease install openpyxl: pip install openpyxl",
            )
        except IOError as e:
            messagebox.showerror("IO Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred:\n{str(e)}")

