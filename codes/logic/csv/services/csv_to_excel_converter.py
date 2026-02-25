"""CSV to Excel Converter Service - Business logic for converting CSV to Excel format."""

from typing import List
from pathlib import Path


class CsvToExcelConverter:
    """Service for converting CSV data to Excel format."""

    def convert_to_excel(
        self, csv_rows: List[List[str]], output_path: str
    ) -> None:
        """
        Convert CSV rows to an Excel file.

        Args:
            csv_rows: List of rows, where each row is a list of strings
            output_path: Path where the Excel file should be saved

        Raises:
            ValueError: If csv_rows is empty
            IOError: If the Excel file cannot be written
        """
        if not csv_rows:
            raise ValueError("No data to convert to Excel.")

        try:
            # Import openpyxl here to avoid dependency issues if not installed
            from openpyxl import Workbook
            from openpyxl.styles import Font

            # Create a new workbook
            wb = Workbook()
            ws = wb.active
            ws.title = "Sheet1"

            # Write data to worksheet
            for row_idx, row in enumerate(csv_rows, start=1):
                for col_idx, cell_value in enumerate(row, start=1):
                    # Convert to string and strip whitespace
                    cell_str = str(cell_value).strip() if cell_value else ""
                    ws.cell(row=row_idx, column=col_idx, value=cell_str)

            # Make header row bold (if there's at least one row)
            if csv_rows:
                header_font = Font(bold=True)
                for col_idx in range(1, len(csv_rows[0]) + 1):
                    ws.cell(row=1, column=col_idx).font = header_font

            # Save the workbook
            output_path_obj = Path(output_path)
            output_path_obj.parent.mkdir(parents=True, exist_ok=True)

            wb.save(output_path)

        except ImportError:
            raise ImportError(
                "openpyxl is required for Excel conversion. "
                "Install it with: pip install openpyxl"
            )
        except Exception as exc:
            raise IOError(f"Failed to write Excel file: {output_path}") from exc

