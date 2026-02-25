"""CSV Writer Service - Business logic for writing CSV files with different separators."""

import csv
from typing import List
from pathlib import Path


class CsvWriter:
    """Service for writing CSV files with configurable separators."""

    def write_csv(
        self, csv_rows: List[List[str]], output_path: str, separator: str, encoding: str = "utf-8"
    ) -> None:
        """
        Write CSV rows to a file with the specified separator.

        Args:
            csv_rows: List of rows, where each row is a list of strings
            output_path: Path where the CSV file should be saved
            separator: Separator character to use (e.g., ",", ";", "\t")
            encoding: File encoding to use (default: utf-8)

        Raises:
            ValueError: If csv_rows is empty or separator is invalid
            IOError: If the CSV file cannot be written
        """
        if not csv_rows:
            raise ValueError("No data to write to CSV.")

        # Validate separator
        if not separator or separator in ["\n", "\r"]:
            raise ValueError("Separator cannot be empty or a newline character.")

        try:
            output_path_obj = Path(output_path)
            output_path_obj.parent.mkdir(parents=True, exist_ok=True)

            with output_path_obj.open("w", encoding=encoding, newline="") as file:
                writer = csv.writer(file, delimiter=separator, quoting=csv.QUOTE_MINIMAL)
                for row in csv_rows:
                    # Convert all cells to strings and handle None values
                    row_str = [str(cell) if cell is not None else "" for cell in row]
                    writer.writerow(row_str)

        except (OSError, PermissionError) as exc:
            raise IOError(f"Failed to write CSV file: {output_path}") from exc
        except Exception as exc:
            raise IOError(f"Failed to write CSV file: {output_path}") from exc

