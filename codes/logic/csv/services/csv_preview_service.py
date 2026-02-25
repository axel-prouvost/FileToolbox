"""CSV Preview Service - Business logic for generating CSV and Excel previews."""

from typing import List

from codes.logic.csv.model.csv_preview import CsvPreview, ExcelPreview
from codes.logic.csv.services.csv_reader import CsvReader
from codes.logic.csv.services.csv_to_excel_converter import CsvToExcelConverter


class CsvPreviewService:
    """Service for generating previews of CSV and Excel data."""

    def __init__(self) -> None:
        """Initialize the preview service with required services."""
        self.csv_reader = CsvReader()
        self.excel_converter = CsvToExcelConverter()

    def get_csv_preview(
        self, file_path: str, separator: str, max_rows: int = 10
    ) -> CsvPreview:
        """
        Get a preview of the CSV file.

        Args:
            file_path: Path to the CSV file
            separator: Separator character or name
            max_rows: Maximum number of rows to include in preview

        Returns:
            CsvPreview object containing preview data

        Raises:
            FileNotFoundError: If the file doesn't exist
            ValueError: If the file cannot be read
            IOError: If there's an error reading the file
        """
        rows = self.csv_reader.read_csv(file_path, separator, max_rows=max_rows)

        if not rows:
            num_columns = 0
        else:
            num_columns = max(len(row) for row in rows)

        # Convert separator name to actual character for Pydantic validation
        actual_separator = self.csv_reader.get_separator(separator)

        return CsvPreview(
            rows=rows,
            num_rows=len(rows),
            num_columns=num_columns,
            separator=actual_separator,
        )

    def get_excel_preview(
        self, csv_rows: List[List[str]], max_rows: int = 10
    ) -> ExcelPreview:
        """
        Get a preview of how the CSV data would look in Excel format.

        Args:
            csv_rows: List of CSV rows to preview
            max_rows: Maximum number of rows to include in preview

        Returns:
            ExcelPreview object containing preview data
        """
        # Limit rows for preview
        preview_rows = csv_rows[:max_rows] if csv_rows else []

        if not preview_rows:
            num_columns = 0
        else:
            num_columns = max(len(row) for row in preview_rows)

        return ExcelPreview(
            rows=preview_rows,
            num_rows=len(preview_rows),
            num_columns=num_columns,
        )

