"""CSV Tab View - UI components for CSV formatting operations."""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from typing import Optional

from codes.presentation.controller.csv_tools_controller import CsvToolsController


class CsvTabView(ttk.Frame):
    """View for the CSV Formatting tab."""

    def __init__(
        self, parent: ttk.Frame, controller: Optional[CsvToolsController] = None
    ) -> None:
        """
        Initialize the CSV tab view.

        Args:
            parent: Parent frame (notebook tab)
            controller: Controller instance for handling business logic
        """
        super().__init__(parent)
        self.controller = controller or CsvToolsController()
        self.current_file_path: Optional[str] = None
        self.num_rows_var = tk.IntVar(value=10)
        self._build_ui()
        # Trace changes to num_rows_var after it's created
        self.num_rows_var.trace_add("write", lambda *args: self._on_num_rows_changed())

    def _build_ui(self) -> None:
        """Build the CSV tab UI components."""
        # Top section: File selection and separator
        top_frame = ttk.LabelFrame(self, text="File & Separator Selection")
        top_frame.pack(fill=tk.X, padx=10, pady=10)

        # File selection
        file_frame = ttk.Frame(top_frame)
        file_frame.pack(fill=tk.X, padx=8, pady=8)

        ttk.Label(file_frame, text="CSV File:").pack(side=tk.LEFT, padx=(0, 8))
        self.file_path_var = tk.StringVar()
        file_entry = ttk.Entry(file_frame, textvariable=self.file_path_var, state="readonly")
        file_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))
        ttk.Button(
            file_frame, text="Browse...", command=self._select_file
        ).pack(side=tk.LEFT)

        # Separator selection
        separator_frame = ttk.Frame(top_frame)
        separator_frame.pack(fill=tk.X, padx=8, pady=(0, 8))

        ttk.Label(separator_frame, text="Separator:").pack(side=tk.LEFT, padx=(0, 8))

        self.separator_var = tk.StringVar(value="comma")
        separator_combo = ttk.Combobox(
            separator_frame,
            textvariable=self.separator_var,
            values=["comma", "semicolon", "tab", "space", "pipe"],
            state="readonly",
            width=15,
        )
        separator_combo.pack(side=tk.LEFT, padx=(0, 8))
        separator_combo.bind("<<ComboboxSelected>>", self._on_separator_changed)

        # Custom separator entry
        ttk.Label(separator_frame, text="Custom:").pack(side=tk.LEFT, padx=(0, 4))
        self.custom_separator_var = tk.StringVar()
        custom_entry = ttk.Entry(separator_frame, textvariable=self.custom_separator_var, width=5)
        custom_entry.pack(side=tk.LEFT, padx=(0, 8))
        custom_entry.bind("<KeyRelease>", self._on_custom_separator_changed)

        # Number of rows selection
        ttk.Label(separator_frame, text="Rows:").pack(side=tk.LEFT, padx=(0, 4))
        num_rows_spinbox = ttk.Spinbox(
            separator_frame,
            from_=1,
            to=100,
            textvariable=self.num_rows_var,
            width=5,
        )
        num_rows_spinbox.pack(side=tk.LEFT, padx=(0, 8))

        # Column count display
        self.column_count_label = ttk.Label(separator_frame, text="Columns: -")
        self.column_count_label.pack(side=tk.LEFT, padx=(8, 0))

        # Middle section: Previews
        preview_frame = ttk.Frame(self)
        preview_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # CSV Preview
        self.csv_preview_frame = ttk.LabelFrame(preview_frame, text="CSV Preview")
        self.csv_preview_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))

        csv_scroll = ttk.Scrollbar(self.csv_preview_frame)
        csv_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        self.csv_text = tk.Text(
            self.csv_preview_frame,
            wrap=tk.NONE,
            yscrollcommand=csv_scroll.set,
            state=tk.DISABLED,
            font=("Courier", 9),
        )
        self.csv_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        csv_scroll.config(command=self.csv_text.yview)

        # Excel Preview
        self.excel_preview_frame = ttk.LabelFrame(preview_frame, text="Excel Preview")
        self.excel_preview_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(5, 0))

        excel_scroll = ttk.Scrollbar(self.excel_preview_frame)
        excel_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        self.excel_text = tk.Text(
            self.excel_preview_frame,
            wrap=tk.NONE,
            yscrollcommand=excel_scroll.set,
            state=tk.DISABLED,
            font=("Courier", 9),
        )
        self.excel_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        excel_scroll.config(command=self.excel_text.yview)

        # Bottom section: Export
        export_frame = ttk.LabelFrame(self, text="Export Options")
        export_frame.pack(fill=tk.X, padx=10, pady=10)

        # CSV to CSV conversion
        csv_export_frame = ttk.Frame(export_frame)
        csv_export_frame.pack(fill=tk.X, padx=8, pady=8)

        ttk.Label(csv_export_frame, text="Output CSV File:").pack(side=tk.LEFT, padx=(0, 8))
        self.csv_output_path_var = tk.StringVar()
        csv_output_entry = ttk.Entry(csv_export_frame, textvariable=self.csv_output_path_var)
        csv_output_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))

        ttk.Label(csv_export_frame, text="Output Separator:").pack(side=tk.LEFT, padx=(0, 8))
        self.output_separator_var = tk.StringVar(value="comma")
        output_separator_combo = ttk.Combobox(
            csv_export_frame,
            textvariable=self.output_separator_var,
            values=["comma", "semicolon", "tab", "space", "pipe"],
            state="readonly",
            width=12,
        )
        output_separator_combo.pack(side=tk.LEFT, padx=(0, 8))

        ttk.Label(csv_export_frame, text="Custom:").pack(side=tk.LEFT, padx=(0, 4))
        self.output_custom_separator_var = tk.StringVar()
        output_custom_entry = ttk.Entry(csv_export_frame, textvariable=self.output_custom_separator_var, width=5)
        output_custom_entry.pack(side=tk.LEFT, padx=(0, 8))

        ttk.Button(
            csv_export_frame, text="Choose CSV Output...", command=self._choose_csv_output
        ).pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(
            csv_export_frame, text="Convert to CSV", command=self._convert_to_csv
        ).pack(side=tk.LEFT)

        # CSV to Excel conversion
        excel_export_frame = ttk.Frame(export_frame)
        excel_export_frame.pack(fill=tk.X, padx=8, pady=(0, 8))

        ttk.Label(excel_export_frame, text="Output Excel File:").pack(side=tk.LEFT, padx=(0, 8))
        self.excel_output_path_var = tk.StringVar()
        excel_output_entry = ttk.Entry(excel_export_frame, textvariable=self.excel_output_path_var)
        excel_output_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))
        ttk.Button(
            excel_export_frame, text="Choose Excel Output...", command=self._choose_excel_output
        ).pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(
            excel_export_frame, text="Convert to Excel", command=self._convert_to_excel
        ).pack(side=tk.LEFT)

        # CSV to JSON conversion
        json_export_frame = ttk.Frame(export_frame)
        json_export_frame.pack(fill=tk.X, padx=8, pady=(0, 8))

        ttk.Label(json_export_frame, text="Output JSON File:").pack(side=tk.LEFT, padx=(0, 8))
        self.json_output_path_var = tk.StringVar()
        json_output_entry = ttk.Entry(json_export_frame, textvariable=self.json_output_path_var)
        json_output_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))

        ttk.Label(json_export_frame, text="JSON Format:").pack(side=tk.LEFT, padx=(0, 8))
        self.json_format_var = tk.StringVar(value="objects")
        json_format_combo = ttk.Combobox(
            json_export_frame,
            textvariable=self.json_format_var,
            values=["array", "objects"],
            state="readonly",
            width=12,
        )
        json_format_combo.pack(side=tk.LEFT, padx=(0, 8))

        self.first_row_header_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            json_export_frame,
            text="First row as header",
            variable=self.first_row_header_var,
        ).pack(side=tk.LEFT, padx=(0, 8))

        ttk.Button(
            json_export_frame, text="Choose JSON Output...", command=self._choose_json_output
        ).pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(
            json_export_frame, text="Convert to JSON", command=self._convert_to_json
        ).pack(side=tk.LEFT)

    def _select_file(self) -> None:
        """Handle file selection button click."""
        file_path = filedialog.askopenfilename(
            title="Select CSV File",
            filetypes=[("CSV files", "*.csv"), ("Text files", "*.txt"), ("All files", "*.*")],
        )
        if file_path:
            self.file_path_var.set(file_path)
            self.current_file_path = file_path
            # Auto-update preview if separator is already selected
            separator = self._get_current_separator()
            if separator:
                self._update_previews()

    def _on_separator_changed(self, event=None) -> None:
        """Handle separator combo box selection change."""
        self.custom_separator_var.set("")  # Clear custom separator
        if self.current_file_path:
            self._update_previews()

    def _on_custom_separator_changed(self, event=None) -> None:
        """Handle custom separator entry change."""
        if self.current_file_path:
            self._update_previews()

    def _on_num_rows_changed(self, event=None) -> None:
        """Handle number of rows change."""
        if self.current_file_path:
            self._update_previews()

    def _get_current_separator(self) -> str:
        """Get the current separator (from combo or custom entry)."""
        custom_sep = self.custom_separator_var.get().strip()
        if custom_sep:
            return custom_sep
        return self.separator_var.get()

    def _update_previews(self) -> None:
        """Update both CSV and Excel previews."""
        if not self.current_file_path:
            # Clear previews if no file selected
            self.csv_text.config(state=tk.NORMAL)
            self.csv_text.delete(1.0, tk.END)
            self.csv_text.config(state=tk.DISABLED)
            self.excel_text.config(state=tk.NORMAL)
            self.excel_text.delete(1.0, tk.END)
            self.excel_text.config(state=tk.DISABLED)
            self.column_count_label.config(text="Columns: -")
            self.csv_preview_frame.config(text="CSV Preview")
            self.excel_preview_frame.config(text="Excel Preview")
            return

        separator = self._get_current_separator()
        if not separator:
            # Clear previews if no separator
            self.csv_text.config(state=tk.NORMAL)
            self.csv_text.delete(1.0, tk.END)
            self.csv_text.config(state=tk.DISABLED)
            self.excel_text.config(state=tk.NORMAL)
            self.excel_text.delete(1.0, tk.END)
            self.excel_text.config(state=tk.DISABLED)
            self.column_count_label.config(text="Columns: -")
            self.csv_preview_frame.config(text="CSV Preview")
            self.excel_preview_frame.config(text="Excel Preview")
            return

        try:
            # Get number of rows from user input
            num_rows = self.num_rows_var.get()
            if num_rows < 1:
                num_rows = 10
                self.num_rows_var.set(10)

            # Get CSV preview
            csv_preview = self.controller.get_csv_preview(
                self.current_file_path, separator, max_rows=num_rows
            )

            # Get Excel preview
            excel_preview = self.controller.get_excel_preview(
                self.current_file_path, separator, max_rows=num_rows
            )

            # Update column count display
            self.column_count_label.config(text=f"Columns: {csv_preview.num_columns}")

            # Update preview frame labels
            self.csv_preview_frame.config(text=f"CSV Preview (First {len(csv_preview.rows)} rows)")
            self.excel_preview_frame.config(text=f"Excel Preview (First {len(excel_preview.rows)} rows)")

            # Update CSV preview text
            self.csv_text.config(state=tk.NORMAL)
            self.csv_text.delete(1.0, tk.END)
            self._format_preview_text(self.csv_text, csv_preview.rows)
            self.csv_text.config(state=tk.DISABLED)

            # Update Excel preview text
            self.excel_text.config(state=tk.NORMAL)
            self.excel_text.delete(1.0, tk.END)
            self._format_preview_text(self.excel_text, excel_preview.rows)
            self.excel_text.config(state=tk.DISABLED)

        except FileNotFoundError as e:
            messagebox.showerror("File Not Found", str(e))
        except ValueError as e:
            messagebox.showerror("Invalid CSV", str(e))
        except IOError as e:
            messagebox.showerror("IO Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred:\n{str(e)}")

    def _format_preview_text(self, text_widget: tk.Text, rows: list) -> None:
        """
        Format preview rows into the text widget.

        Args:
            text_widget: The text widget to update
            rows: List of rows to display
        """
        if not rows:
            text_widget.insert(tk.END, "No data to display.")
            return

        # Find max column width for each column
        max_widths = []
        for row in rows:
            for col_idx, cell in enumerate(row):
                if col_idx >= len(max_widths):
                    max_widths.append(0)
                max_widths[col_idx] = max(max_widths[col_idx], len(str(cell)))

        # Format and insert rows
        for row in rows:
            formatted_cells = []
            for col_idx, cell in enumerate(row):
                cell_str = str(cell) if cell else ""
                # Pad to align columns
                width = max_widths[col_idx] if col_idx < len(max_widths) else 0
                formatted_cells.append(cell_str.ljust(width))
            text_widget.insert(tk.END, " | ".join(formatted_cells) + "\n")

    def _get_output_separator(self) -> str:
        """Get the output separator (from combo or custom entry)."""
        custom_sep = self.output_custom_separator_var.get().strip()
        if custom_sep:
            return custom_sep
        return self.output_separator_var.get()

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

    def _convert_to_csv(self) -> None:
        """Handle Convert to CSV button click."""
        if not self.current_file_path:
            messagebox.showwarning(
                "No File Selected",
                "Please select a CSV file first.",
            )
            return

        input_separator = self._get_current_separator()
        if not input_separator:
            messagebox.showwarning(
                "No Input Separator",
                "Please select or enter an input separator.",
            )
            return

        output_separator = self._get_output_separator()
        if not output_separator:
            messagebox.showwarning(
                "No Output Separator",
                "Please select or enter an output separator.",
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
            self.controller.convert_csv_to_csv(
                self.current_file_path, input_separator, output_separator, output_path
            )
            messagebox.showinfo(
                "Success",
                f"CSV converted successfully!\nOutput saved to:\n{output_path}",
            )
        except FileNotFoundError as e:
            messagebox.showerror("File Not Found", str(e))
        except ValueError as e:
            messagebox.showerror("Invalid CSV", str(e))
        except IOError as e:
            messagebox.showerror("IO Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred:\n{str(e)}")

    def _convert_to_excel(self) -> None:
        """Handle Convert to Excel button click."""
        if not self.current_file_path:
            messagebox.showwarning(
                "No File Selected",
                "Please select a CSV file first.",
            )
            return

        separator = self._get_current_separator()
        if not separator:
            messagebox.showwarning(
                "No Separator",
                "Please select or enter a separator.",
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
            self.controller.convert_csv_to_excel(
                self.current_file_path, separator, output_path
            )
            messagebox.showinfo(
                "Success",
                f"CSV converted to Excel successfully!\nOutput saved to:\n{output_path}",
            )
        except FileNotFoundError as e:
            messagebox.showerror("File Not Found", str(e))
        except ValueError as e:
            messagebox.showerror("Invalid CSV", str(e))
        except ImportError as e:
            messagebox.showerror(
                "Missing Dependency",
                f"{str(e)}\n\nPlease install openpyxl: pip install openpyxl",
            )
        except IOError as e:
            messagebox.showerror("IO Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred:\n{str(e)}")

    def _choose_json_output(self) -> None:
        """Handle Choose JSON Output button click."""
        output_path = filedialog.asksaveasfilename(
            title="Choose Output JSON File",
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("Text files", "*.txt"), ("All files", "*.*")],
        )
        if output_path:
            self.json_output_path_var.set(output_path)

    def _convert_to_json(self) -> None:
        """Handle Convert to JSON button click."""
        if not self.current_file_path:
            messagebox.showwarning(
                "No File Selected",
                "Please select a CSV file first.",
            )
            return

        separator = self._get_current_separator()
        if not separator:
            messagebox.showwarning(
                "No Separator",
                "Please select or enter a separator.",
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
            self.controller.convert_csv_to_json(
                self.current_file_path, separator, output_path, json_format, first_row_header
            )
            messagebox.showinfo(
                "Success",
                f"CSV converted to JSON successfully!\nOutput saved to:\n{output_path}",
            )
        except FileNotFoundError as e:
            messagebox.showerror("File Not Found", str(e))
        except ValueError as e:
            messagebox.showerror("Invalid CSV", str(e))
        except IOError as e:
            messagebox.showerror("IO Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred:\n{str(e)}")

