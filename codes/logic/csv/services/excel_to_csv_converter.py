"""Excel to CSV Converter Service - Business logic for converting Excel to CSV format."""

from typing import List, Optional
from pathlib import Path

from codes.logic.csv.services.csv_writer import CsvWriter


class ExcelToCsvConverter:
    """Service for converting Excel files to CSV format."""

    def __init__(self, csv_writer: Optional[CsvWriter] = None) -> None:
        """
        Initialize the Excel to CSV converter.

        Args:
            csv_writer: Optional CsvWriter instance (creates new if not provided)
        """
        self.csv_writer = csv_writer or CsvWriter()

    def read_excel_rows(self, excel_file_path: str) -> List[List[str]]:
        """
        Read rows from an Excel file.

        Args:
            excel_file_path: Path to the Excel file (.xlsx, .xls)

        Returns:
            List of rows, where each row is a list of strings

        Raises:
            FileNotFoundError: If the Excel file doesn't exist
            ValueError: If the Excel file is empty or invalid
            IOError: If the Excel file cannot be read
        """
        excel_path = Path(excel_file_path)
        if not excel_path.exists():
            raise FileNotFoundError(f"Excel file not found: {excel_file_path}")

        try:
            # Import openpyxl here to avoid dependency issues if not installed
            from openpyxl import load_workbook

            # Load the workbook
            wb = load_workbook(excel_file_path, data_only=True)
            ws = wb.active

            # Read all rows from the active sheet
            csv_rows: List[List[str]] = []
            for row in ws.iter_rows(values_only=True):
                # Convert row to list of strings, handling None values
                row_str = [str(cell) if cell is not None else "" for cell in row]
                csv_rows.append(row_str)

            if not csv_rows:
                raise ValueError(f"Excel file is empty: {excel_file_path}")

            return csv_rows

        except ImportError:
            raise ImportError(
                "openpyxl is required for Excel conversion. "
                "Install it with: pip install openpyxl"
            )
        except Exception as exc:
            if isinstance(exc, (FileNotFoundError, ValueError, ImportError)):
                raise
            raise IOError(f"Failed to read Excel file: {excel_file_path}") from exc

    def convert_to_csv(
        self, excel_file_path: str, output_path: str, separator: str
    ) -> None:
        """
        Convert an Excel file to CSV format with the specified separator.

        Args:
            excel_file_path: Path to the Excel file (.xlsx, .xls)
            output_path: Path where the CSV file should be saved
            separator: Separator character to use (e.g., ",", ";", "\t")

        Raises:
            FileNotFoundError: If the Excel file doesn't exist
            ValueError: If the Excel file is empty or invalid
            IOError: If the CSV file cannot be written
        """
        excel_path = Path(excel_file_path)
        if not excel_path.exists():
            raise FileNotFoundError(f"Excel file not found: {excel_file_path}")

        # Read Excel rows
        csv_rows = self.read_excel_rows(excel_file_path)

        # Write to CSV using the CSV writer
        self.csv_writer.write_csv(csv_rows, output_path, separator)

