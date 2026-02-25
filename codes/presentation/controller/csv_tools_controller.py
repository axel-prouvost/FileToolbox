"""CSV Tools Controller - Coordinates between view and business logic."""

from codes.logic.csv.model.csv_preview import CsvPreview, ExcelPreview
from codes.logic.csv.services.csv_reader import CsvReader
from codes.logic.csv.services.csv_to_excel_converter import CsvToExcelConverter
from codes.logic.csv.services.csv_preview_service import CsvPreviewService
from codes.logic.csv.services.csv_writer import CsvWriter
from codes.logic.csv.services.excel_to_csv_converter import ExcelToCsvConverter
from codes.logic.csv.services.json_converter import JsonConverter


class CsvToolsController:
    """
    Controller for CSV Tools operations.

    This controller coordinates between the view layer and the business logic layer.
    It does not contain business logic itself - that belongs in the logic/services layer.
    """

    def __init__(self) -> None:
        """Initialize the controller with required services."""
        self.csv_reader = CsvReader()
        self.csv_writer = CsvWriter()
        self.excel_converter = CsvToExcelConverter()
        self.excel_to_csv_converter = ExcelToCsvConverter(csv_writer=self.csv_writer)
        self.preview_service = CsvPreviewService()
        self.json_converter = JsonConverter(
            csv_writer=self.csv_writer, excel_converter=self.excel_converter
        )

    def get_csv_preview(
        self, file_path: str, separator: str, max_rows: int = 10
    ) -> CsvPreview:
        """
        Get a preview of the CSV file with the specified separator.

        Args:
            file_path: Path to the CSV file
            separator: Separator character or name (e.g., "comma", "tab", ";")
            max_rows: Maximum number of rows to include in preview

        Returns:
            CsvPreview object containing preview data

        Note:
            This method delegates to the CsvPreviewService in the logic layer.
        """
        return self.preview_service.get_csv_preview(file_path, separator, max_rows)

    def get_excel_preview(
        self, file_path: str, separator: str, max_rows: int = 10
    ) -> ExcelPreview:
        """
        Get a preview of how the CSV would look in Excel format.

        Args:
            file_path: Path to the CSV file
            separator: Separator character or name
            max_rows: Maximum number of rows to include in preview

        Returns:
            ExcelPreview object containing preview data

        Note:
            This method delegates to the CsvPreviewService in the logic layer.
        """
        # Read CSV rows
        csv_rows = self.csv_reader.read_csv(file_path, separator, max_rows=max_rows)
        # Get Excel preview
        return self.preview_service.get_excel_preview(csv_rows, max_rows)

    def convert_csv_to_excel(
        self, file_path: str, separator: str, output_path: str
    ) -> None:
        """
        Convert a CSV file to Excel format with the specified separator.

        Args:
            file_path: Path to the CSV file
            separator: Separator character or name
            output_path: Path where the Excel file should be saved

        Note:
            This method delegates to the CsvReader and CsvToExcelConverter services.
        """
        # Read all CSV rows
        csv_rows = self.csv_reader.read_csv(file_path, separator)
        # Convert to Excel
        self.excel_converter.convert_to_excel(csv_rows, output_path)

    def convert_csv_to_csv(
        self, file_path: str, input_separator: str, output_separator: str, output_path: str
    ) -> None:
        """
        Convert a CSV file to another CSV file with a different separator.

        Args:
            file_path: Path to the input CSV file
            input_separator: Separator character or name used in the input file
            output_separator: Separator character or name to use in the output file
            output_path: Path where the output CSV file should be saved

        Note:
            This method delegates to the CsvReader and CsvWriter services.
        """
        # Read all CSV rows with input separator
        csv_rows = self.csv_reader.read_csv(file_path, input_separator)
        # Get actual separator character for output
        actual_output_separator = self.csv_reader.get_separator(output_separator)
        # Write to CSV with output separator
        self.csv_writer.write_csv(csv_rows, output_path, actual_output_separator)

    def convert_excel_to_csv(
        self, file_path: str, separator: str, output_path: str
    ) -> None:
        """
        Convert an Excel file to CSV format with the specified separator.

        Args:
            file_path: Path to the Excel file
            separator: Separator character or name to use in the output CSV
            output_path: Path where the CSV file should be saved

        Note:
            This method delegates to the ExcelToCsvConverter service.
        """
        # Get actual separator character
        actual_separator = self.csv_reader.get_separator(separator)
        # Convert to CSV
        self.excel_to_csv_converter.convert_to_csv(file_path, output_path, actual_separator)

    def convert_csv_to_json(
        self,
        file_path: str,
        separator: str,
        output_path: str,
        format_type: str = "array",
        first_row_as_header: bool = True,
    ) -> None:
        """
        Convert a CSV file to JSON format.

        Args:
            file_path: Path to the CSV file
            separator: Separator character or name used in the CSV file
            output_path: Path where the JSON file should be saved
            format_type: JSON format type - "array" or "objects"
            first_row_as_header: If True and format_type is "objects", use first row as keys

        Note:
            This method delegates to the CsvReader and JsonConverter services.
        """
        # Read all CSV rows
        csv_rows = self.csv_reader.read_csv(file_path, separator)
        # Convert to JSON
        self.json_converter.convert_to_json(
            csv_rows, output_path, format_type, first_row_as_header
        )

    def convert_excel_to_json(
        self,
        file_path: str,
        output_path: str,
        format_type: str = "array",
        first_row_as_header: bool = True,
    ) -> None:
        """
        Convert an Excel file to JSON format.

        Args:
            file_path: Path to the Excel file
            output_path: Path where the JSON file should be saved
            format_type: JSON format type - "array" or "objects"
            first_row_as_header: If True and format_type is "objects", use first row as keys

        Note:
            This method delegates to the ExcelToCsvConverter and JsonConverter services.
        """
        # Read Excel rows directly
        csv_rows = self.excel_to_csv_converter.read_excel_rows(file_path)
        # Convert to JSON
        self.json_converter.convert_to_json(
            csv_rows, output_path, format_type, first_row_as_header
        )

    def convert_json_to_csv(
        self, json_file_path: str, separator: str, output_path: str
    ) -> None:
        """
        Convert a JSON file to CSV format.

        Args:
            json_file_path: Path to the JSON file
            separator: Separator character or name to use in the output CSV
            output_path: Path where the CSV file should be saved

        Note:
            This method delegates to the JsonConverter service.
        """
        # Get actual separator character
        actual_separator = self.csv_reader.get_separator(separator)
        # Convert from JSON to CSV
        self.json_converter.convert_from_json(
            json_file_path, output_path, actual_separator, "csv"
        )

    def convert_json_to_excel(
        self, json_file_path: str, output_path: str, separator: str = ","
    ) -> None:
        """
        Convert a JSON file to Excel format.

        Args:
            json_file_path: Path to the JSON file
            output_path: Path where the Excel file should be saved
            separator: Separator character (ignored for Excel output, but kept for API consistency)

        Note:
            This method delegates to the JsonConverter service.
        """
        # Get actual separator character (though it's ignored for Excel output)
        actual_separator = self.csv_reader.get_separator(separator)
        # Convert from JSON to Excel
        self.json_converter.convert_from_json(
            json_file_path, output_path, actual_separator, "excel"
        )

