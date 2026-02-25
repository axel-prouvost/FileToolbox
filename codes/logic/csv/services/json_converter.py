"""JSON Converter Service - Business logic for converting CSV/Excel to/from JSON format."""

import json
from typing import List, Optional
from pathlib import Path

from codes.logic.csv.services.csv_writer import CsvWriter
from codes.logic.csv.services.csv_to_excel_converter import CsvToExcelConverter


class JsonConverter:
    """Service for converting CSV/Excel data to/from JSON format."""

    def __init__(
        self,
        csv_writer: Optional[CsvWriter] = None,
        excel_converter: Optional[CsvToExcelConverter] = None,
    ) -> None:
        """
        Initialize the JSON converter.

        Args:
            csv_writer: Optional CsvWriter instance (creates new if not provided)
            excel_converter: Optional CsvToExcelConverter instance (creates new if not provided)
        """
        self.csv_writer = csv_writer or CsvWriter()
        self.excel_converter = excel_converter or CsvToExcelConverter()

    def convert_to_json(
        self,
        csv_rows: List[List[str]],
        output_path: str,
        format_type: str = "array",
        first_row_as_header: bool = True,
    ) -> None:
        """
        Convert CSV/Excel rows to JSON format.

        Args:
            csv_rows: List of rows, where each row is a list of strings
            output_path: Path where the JSON file should be saved
            format_type: JSON format type - "array" (array of arrays) or "objects" (array of objects)
            first_row_as_header: If True and format_type is "objects", use first row as keys

        Raises:
            ValueError: If csv_rows is empty or format_type is invalid
            IOError: If the JSON file cannot be written
        """
        if not csv_rows:
            raise ValueError("No data to convert to JSON.")

        if format_type not in ["array", "objects"]:
            raise ValueError(f"Invalid format_type: {format_type}. Must be 'array' or 'objects'.")

        try:
            output_path_obj = Path(output_path)
            output_path_obj.parent.mkdir(parents=True, exist_ok=True)

            if format_type == "array":
                # Simple array of arrays format
                json_data = csv_rows
            else:  # format_type == "objects"
                # Array of objects format
                if first_row_as_header and csv_rows:
                    headers = [str(cell).strip() for cell in csv_rows[0]]
                    json_data = []
                    for row in csv_rows[1:]:
                        obj = {}
                        for idx, header in enumerate(headers):
                            obj[header] = str(row[idx]) if idx < len(row) else ""
                        json_data.append(obj)
                else:
                    # Use column indices as keys
                    json_data = []
                    for row in csv_rows:
                        obj = {f"column_{i}": str(cell) for i, cell in enumerate(row)}
                        json_data.append(obj)

            with output_path_obj.open("w", encoding="utf-8") as file:
                json.dump(json_data, file, indent=2, ensure_ascii=False)

        except Exception as exc:
            raise IOError(f"Failed to write JSON file: {output_path}") from exc

    def convert_from_json(
        self,
        json_file_path: str,
        output_path: str,
        separator: str,
        output_format: str = "csv",
    ) -> None:
        """
        Convert JSON file to CSV or Excel format.

        Args:
            json_file_path: Path to the JSON file
            output_path: Path where the output file should be saved
            separator: Separator character for CSV (ignored if output_format is "excel")
            output_format: Output format - "csv" or "excel"

        Raises:
            FileNotFoundError: If the JSON file doesn't exist
            ValueError: If the JSON file is invalid or empty
            IOError: If the output file cannot be written
        """
        json_path = Path(json_file_path)
        if not json_path.exists():
            raise FileNotFoundError(f"JSON file not found: {json_file_path}")

        try:
            with json_path.open("r", encoding="utf-8") as file:
                json_data = json.load(file)

            if not json_data:
                raise ValueError(f"JSON file is empty: {json_file_path}")

            # Convert JSON to CSV rows
            csv_rows: List[List[str]] = []

            if isinstance(json_data, list):
                if len(json_data) == 0:
                    raise ValueError("JSON array is empty")

                # Check if it's an array of objects or array of arrays
                if isinstance(json_data[0], dict):
                    # Array of objects - extract headers from first object
                    headers = list(json_data[0].keys())
                    csv_rows.append(headers)

                    # Extract values for each object
                    for obj in json_data:
                        row = [str(obj.get(header, "")) for header in headers]
                        csv_rows.append(row)
                elif isinstance(json_data[0], list):
                    # Array of arrays
                    csv_rows = [[str(cell) for cell in row] for row in json_data]
                else:
                    raise ValueError("Unsupported JSON structure: array contains non-object/non-array elements")
            elif isinstance(json_data, dict):
                # Single object - convert to CSV with keys as header
                headers = list(json_data.keys())
                csv_rows.append(headers)
                row = [str(json_data[header]) for header in headers]
                csv_rows.append(row)
            else:
                raise ValueError("Unsupported JSON structure: root must be an array or object")

            # Write to CSV or Excel
            if output_format == "csv":
                self.csv_writer.write_csv(csv_rows, output_path, separator)
            else:  # output_format == "excel"
                self.excel_converter.convert_to_excel(csv_rows, output_path)

        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSON file: {json_file_path}") from exc
        except Exception as exc:
            if isinstance(exc, (FileNotFoundError, ValueError)):
                raise
            raise IOError(f"Failed to convert JSON file: {json_file_path}") from exc

